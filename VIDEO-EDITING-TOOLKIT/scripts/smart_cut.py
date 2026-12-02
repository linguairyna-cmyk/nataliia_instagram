"""Smart Cut & Best Take Engine — pure decision logic for Video Editing Toolkit V1.

This module never touches media files. It turns a word-timestamped transcript
plus optional detected-silence intervals into an editable, non-destructive
decision file: repeated-take groups with technical pre-scores, failed-take /
restart chatter, and pause-shortening proposals. A human (via Claude in chat)
reviews the decisions; only then are they converted into edit-plan cuts.

Everything here is a heuristic proposal. Delivery, facial expression, gestures
and energy cannot be measured from text, so the final 1–10 take score is
assigned by Claude after reviewing the extracted frames and listening context,
and every uncertain decision stays NEEDS REVIEW until the user resolves it.
"""
from __future__ import annotations

import re
from difflib import SequenceMatcher
from statistics import median
from typing import Any

AUTO = "AUTO-APPROVED"
REVIEW = "NEEDS REVIEW"
REJECTED = "REJECTED"
USER = "USER-APPROVED"
STATUSES = {AUTO, REVIEW, REJECTED, USER}

DEFAULT_PARAMS: dict[str, Any] = {
    "noise_db": -38.0,            # silencedetect threshold (dBFS); may be replaced by auto estimate
    "min_silence": 0.6,           # pauses shorter than this are never shortened
    "phrase_gap": 0.3,            # word gap that splits phrases for take detection
    "room_tone": 0.15,            # minimum audio kept after a word end / before a word start
    "target_pause_mid": 0.30,     # remaining pause inside a sentence after shortening
    "target_pause_sentence": 0.45,  # remaining pause after sentence-ending punctuation
    "lead_in": 0.25,              # silence kept before the first kept word
    "tail": 0.50,                 # silence kept after the last kept word
    "min_cut": 0.15,              # cuts shorter than this are not worth making
    "take_window": 45.0,          # max seconds between attempts of the same take
    "take_lookahead": 8,          # max phrases to look ahead for a restart
    "tie_margin": 0.7,            # prescore difference below which a choice NEEDS REVIEW
}

FILLERS = {
    "uh", "um", "umm", "uhm", "er", "erm", "hmm", "mm", "mmm", "eh",
    "е", "ее", "еее", "ем", "емм", "м", "мм", "ммм", "е-е", "е-м", "э", "эм", "ээ",
    "yyy", "eee", "eem",
}

RESTART_MARKERS = [
    # English
    "let me start again", "let me start over", "start again", "start over", "one more time",
    "let me try again", "try again", "wait no", "no wait", "hold on", "sorry", "take two",
    "from the top", "scratch that", "let me rephrase",
    # Ukrainian
    "ще раз", "спочатку", "почну спочатку", "почну ще раз", "давай ще раз", "стоп", "ні не так",
    "не так", "вибачте", "перепрошую", "зараз ще раз", "так ще раз", "переписую", "дубль",
    # Russian (spoken in some recordings)
    "еще раз", "ещё раз", "заново", "сначала", "не так", "извините", "стоп",
    # Polish
    "jeszcze raz", "od nowa", "od początku", "przepraszam", "nie czekaj", "czekaj",
]

SENTENCE_END = re.compile(r"[.!?…]+[\"'»”)]*\s*$")
TOKEN = re.compile(r"[\w']+", re.UNICODE)


class SmartCutError(ValueError):
    pass


def tokens(text: str) -> list[str]:
    return [t.strip("'").lower() for t in TOKEN.findall(text or "") if t.strip("'")]


def _contains_seq(haystack: list[str], needle: list[str]) -> bool:
    n = len(needle)
    return n > 0 and any(haystack[i:i + n] == needle for i in range(len(haystack) - n + 1))


def restart_marker(text_tokens: list[str]) -> str | None:
    for marker in RESTART_MARKERS:
        if _contains_seq(text_tokens, tokens(marker)):
            return marker
    return None


def similarity(a: list[str], b: list[str]) -> float:
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a, b, autojunk=False).ratio()


# ---------------------------------------------------------------------------
# Transcript → words → phrases


def extract_words(transcript: dict[str, Any]) -> list[dict[str, Any]]:
    """Flatten a faster-whisper style transcript into ordered word items."""
    words: list[dict[str, Any]] = []
    for seg_index, segment in enumerate(transcript.get("segments", [])):
        seg_words = segment.get("words") or []
        if not seg_words:
            # No word timestamps: treat the segment as a single coarse item.
            seg_words = [{"start": segment["start"], "end": segment["end"], "text": segment.get("text", ""),
                          "probability": None}]
        for word in seg_words:
            if word.get("start") is None or word.get("end") is None:
                continue
            text = str(word.get("text", ""))
            toks = tokens(text)
            if not toks:
                continue
            words.append({
                "index": len(words),
                "start": float(word["start"]),
                "end": max(float(word["end"]), float(word["start"])),
                "text": text.strip(),
                "tokens": toks,
                "probability": word.get("probability"),
                "segment": seg_index,
                "sentence_end": bool(SENTENCE_END.search(text.strip())),
            })
    words.sort(key=lambda w: (w["start"], w["end"]))
    for index, word in enumerate(words):
        word["index"] = index
    return words


def build_phrases(words: list[dict[str, Any]], phrase_gap: float) -> list[dict[str, Any]]:
    phrases: list[dict[str, Any]] = []
    current: list[dict[str, Any]] = []

    def flush() -> None:
        if not current:
            return
        toks = [t for w in current for t in w["tokens"]]
        probs = [w["probability"] for w in current if isinstance(w.get("probability"), (int, float))]
        phrases.append({
            "id": len(phrases),
            "start": current[0]["start"],
            "end": current[-1]["end"],
            "first_word": current[0]["index"],
            "last_word": current[-1]["index"],
            "text": " ".join(w["text"] for w in current).strip(),
            "tokens": toks,
            "mean_probability": round(sum(probs) / len(probs), 4) if probs else None,
            "sentence_end": current[-1]["sentence_end"],
        })
        current.clear()

    for word in words:
        if current and (
            word["start"] - current[-1]["end"] >= phrase_gap
            or word["segment"] != current[-1]["segment"]
            or current[-1]["sentence_end"]
        ):
            flush()
        current.append(word)
    flush()
    return phrases


def is_chatter(phrase: dict[str, Any]) -> str | None:
    """Return a reason if the phrase is restart chatter or filler-only."""
    toks = phrase["tokens"]
    if toks and all(t in FILLERS for t in toks):
        return "filler-only sound"
    marker = restart_marker(toks)
    if marker and len(toks) <= max(6, len(tokens(marker)) + 3):
        return f'restart marker "{marker}"'
    return None


# ---------------------------------------------------------------------------
# Take detection


def _range_tokens(phrases: list[dict[str, Any]], first: int, last: int) -> list[str]:
    return [t for p in phrases[first:last + 1] for t in p["tokens"]]


def _content_range(phrases: list[dict[str, Any]], first: int, last: int) -> tuple[int, int, list[int]]:
    """Strip trailing/leading chatter phrases from an attempt range."""
    chatter = []
    while last > first and is_chatter(phrases[last]):
        chatter.append(last)
        last -= 1
    while first < last and is_chatter(phrases[first]):
        chatter.append(first)
        first += 1
    return first, last, sorted(chatter)


def _starts_match(a: list[str], b: list[str]) -> bool:
    n = min(len(a), 4)
    if n < 2 or len(b) < 2:
        return False
    return similarity(a[:n], b[:n]) >= 0.75


def _following_tokens(phrases: list[dict[str, Any]], start: int, count: int) -> list[str]:
    out: list[str] = []
    index = start
    while index < len(phrases) and len(out) < count:
        out.extend(phrases[index]["tokens"])
        index += 1
    return out[:count]


def _find_restart(phrases: list[dict[str, Any]], cur: int, params: dict[str, Any]) -> int | None:
    base = phrases[cur]
    for j in range(cur + 1, min(len(phrases), cur + 1 + int(params["take_lookahead"]))):
        if phrases[j]["start"] - base["start"] > float(params["take_window"]):
            break
        if is_chatter(phrases[j]):
            continue
        if not _starts_match(base["tokens"], phrases[j]["tokens"]):
            continue
        first, last, _ = _content_range(phrases, cur, j - 1)
        block = _range_tokens(phrases, first, last)
        following = _following_tokens(phrases, j, len(block))
        # Either the block is a failed start (prefix of the retry) or a full
        # earlier attempt of the same wording. A distant callback fails this.
        if similarity(block, following) >= 0.6:
            return j
    return None


def _extend_final(phrases: list[dict[str, Any]], start: int, reference: list[str]) -> int:
    best_end, best_ratio = start, -1.0
    collected: list[str] = []
    for end in range(start, len(phrases)):
        if end > start and is_chatter(phrases[end]):
            break
        collected = collected + phrases[end]["tokens"]
        ratio = similarity(reference, collected)
        if ratio > best_ratio + 1e-9:
            best_end, best_ratio = end, ratio
        if len(collected) > len(reference) * 1.5 + 2:
            break
    return best_end


def detect_take_groups(phrases: list[dict[str, Any]], params: dict[str, Any]) -> list[dict[str, Any]]:
    groups: list[dict[str, Any]] = []
    i = 0
    while i < len(phrases):
        if is_chatter(phrases[i]):
            i += 1
            continue
        ranges: list[tuple[int, int]] = []
        cur = i
        while True:
            j = _find_restart(phrases, cur, params)
            if j is None or len(ranges) >= 4:
                break
            ranges.append((cur, j - 1))
            cur = j
        if not ranges:
            i += 1
            continue
        contents = [_content_range(phrases, a, b) for a, b in ranges]
        reference = max((_range_tokens(phrases, a, b) for a, b, _ in contents), key=len)
        final_end = _extend_final(phrases, cur, reference)
        attempts = []
        for take_no, (a, b, chatter) in enumerate(contents + [(cur, final_end, [])], start=1):
            attempts.append({
                "take": take_no,
                "phrase_ids": list(range(a, b + 1)),
                "chatter_phrase_ids": chatter,
                "start": phrases[a]["start"],
                "end": phrases[b]["end"],
                "text": " ".join(phrases[k]["text"] for k in range(a, b + 1)),
            })
        groups.append({"id": f"take-group-{len(groups) + 1}", "attempts": attempts})
        i = final_end + 1
    return groups


# ---------------------------------------------------------------------------
# Scoring


def attempt_metrics(attempt: dict[str, Any], phrases: list[dict[str, Any]], words: list[dict[str, Any]],
                    reference_len: int, audio_rms_db: float | None = None) -> dict[str, Any]:
    first = phrases[attempt["phrase_ids"][0]]["first_word"]
    last = phrases[attempt["phrase_ids"][-1]]["last_word"]
    items = words[first:last + 1]
    toks = [t for w in items for t in w["tokens"]]
    duration = max(0.01, attempt["end"] - attempt["start"])
    probs = [w["probability"] for w in items if isinstance(w.get("probability"), (int, float))]
    fillers = sum(1 for t in toks if t in FILLERS)
    long_pauses = sum(1 for a, b in zip(items, items[1:]) if b["start"] - a["end"] > 0.6)
    content_tokens = [t for t in toks if t not in FILLERS]
    wps = len(content_tokens) / duration
    completeness = min(1.0, len(content_tokens) / max(1, reference_len))
    ends_sentence = bool(items and items[-1]["sentence_end"])
    return {
        "duration": round(duration, 3),
        "words": len(content_tokens),
        "words_per_second": round(wps, 2),
        "mean_asr_confidence": round(sum(probs) / len(probs), 3) if probs else None,
        "fillers": fillers,
        "internal_long_pauses": long_pauses,
        "completeness": round(completeness, 3),
        "ends_sentence": ends_sentence,
        "audio_rms_db": audio_rms_db,
    }


def technical_prescore(metrics: dict[str, Any], group_median_rms: float | None) -> float:
    # Squared so that an unfinished attempt cannot outrank a complete one on fluency alone.
    completeness = (metrics["completeness"] * (1.0 if metrics["ends_sentence"] else 0.92)) ** 2
    confidence = metrics["mean_asr_confidence"] if metrics["mean_asr_confidence"] is not None else 0.8
    fluency = max(0.0, 1.0 - 0.2 * (metrics["fillers"] + metrics["internal_long_pauses"]))
    wps = metrics["words_per_second"]
    if 1.8 <= wps <= 4.0:
        pace = 1.0
    elif wps < 1.8:
        pace = max(0.0, wps / 1.8)
    else:
        pace = max(0.0, 1.0 - (wps - 4.0) / 3.0)
    score = 1.0 + 9.0 * (0.50 * completeness + 0.20 * fluency + 0.15 * confidence + 0.15 * pace)
    rms = metrics.get("audio_rms_db")
    if isinstance(rms, (int, float)) and isinstance(group_median_rms, (int, float)):
        score -= min(1.5, max(0.0, abs(rms - group_median_rms) - 4.0) * 0.3)
    return round(max(1.0, min(10.0, score)), 1)


def score_groups(groups: list[dict[str, Any]], phrases: list[dict[str, Any]], words: list[dict[str, Any]],
                 params: dict[str, Any], rms_lookup: dict[tuple[float, float], float] | None = None) -> None:
    for group in groups:
        attempts = group["attempts"]
        reference_len = max(
            sum(1 for p in a["phrase_ids"] for t in phrases[p]["tokens"] if t not in FILLERS) for a in attempts
        )
        for attempt in attempts:
            rms = (rms_lookup or {}).get((attempt["start"], attempt["end"]))
            attempt["metrics"] = attempt_metrics(attempt, phrases, words, reference_len, rms)
        rms_values = [a["metrics"]["audio_rms_db"] for a in attempts
                      if isinstance(a["metrics"]["audio_rms_db"], (int, float))]
        group_rms = median(rms_values) if rms_values else None
        for attempt in attempts:
            attempt["prescore"] = technical_prescore(attempt["metrics"], group_rms)
            attempt.setdefault("score", None)  # final 1–10 score set by Claude after visual/delivery review
            attempt.setdefault("notes", "")

        ranked = sorted(attempts, key=lambda a: (-a["prescore"], -a["metrics"]["completeness"]))
        best = ranked[0]
        reasons = []
        if len(ranked) > 1 and best["prescore"] - ranked[1]["prescore"] < float(params["tie_margin"]):
            reasons.append(f"Take {best['take']} and Take {ranked[1]['take']} have similar technical scores")
        if len(ranked) > 1:
            best_tokens = [t for p in best["phrase_ids"] for t in phrases[p]["tokens"]]
            other_tokens = [t for p in ranked[1]["phrase_ids"] for t in phrases[p]["tokens"]]
            if similarity(best_tokens, other_tokens) < 0.85 and ranked[1]["metrics"]["completeness"] >= 0.85:
                reasons.append("wording differs between complete attempts")
        if best["metrics"]["completeness"] < 0.85:
            reasons.append("no attempt is clearly complete")
        if best["metrics"]["mean_asr_confidence"] is not None and best["metrics"]["mean_asr_confidence"] < 0.6:
            reasons.append("speech recognition is uncertain in the best attempt")

        group["selected_take"] = best["take"]
        group["status"] = REVIEW if reasons else AUTO
        group["review_reason"] = "; ".join(reasons)
        for attempt in attempts:
            if attempt is best:
                attempt["status"] = group["status"]
                attempt["decision"] = "SELECT"
            else:
                attempt["status"] = REVIEW if reasons else REJECTED
                attempt["decision"] = "REMOVE"
            attempt["reason"] = _attempt_reason(attempt, best)


def _attempt_reason(attempt: dict[str, Any], best: dict[str, Any]) -> str:
    m = attempt["metrics"]
    if attempt is best:
        bits = ["strongest technical delivery"]
    else:
        bits = []
        if m["completeness"] < 0.85:
            bits.append("unfinished / failed start")
        if m["fillers"] or m["internal_long_pauses"]:
            bits.append("hesitation")
        if attempt["chatter_phrase_ids"]:
            bits.append("followed by restart chatter")
        if not bits:
            bits.append("weaker than selected take")
    return ", ".join(bits)


# ---------------------------------------------------------------------------
# Cut planning


def _overlap(a0: float, a1: float, b0: float, b1: float) -> float:
    return max(0.0, min(a1, b1) - max(a0, b0))


def _silence_within(start: float, end: float, silences: list[dict[str, float]]) -> tuple[float, float] | None:
    """Largest detected-silence intersection with [start, end]."""
    best = None
    for s in silences:
        lo, hi = max(start, s["start"]), min(end, s["end"])
        if hi > lo and (best is None or hi - lo > best[1] - best[0]):
            best = (lo, hi)
    return best


def removed_phrase_ids(analysis: dict[str, Any]) -> dict[int, dict[str, Any]]:
    """Map phrase id → the decision that removes it (given current editable decisions)."""
    removed: dict[int, dict[str, Any]] = {}
    for group in analysis.get("take_groups", []):
        selected = group.get("selected_take")
        for attempt in group["attempts"]:
            for pid in attempt.get("chatter_phrase_ids", []):
                removed[pid] = {"kind": "chatter", "source": group["id"], "status": group["status"],
                                "reason": f"restart chatter around {group['id']}"}
            if attempt["take"] != selected:
                for pid in attempt["phrase_ids"]:
                    removed[pid] = {"kind": "failed_take", "source": group["id"], "status": group["status"],
                                    "reason": f"{group['id']} Take {attempt['take']} not selected ({attempt.get('reason', '')})"}
    for item in analysis.get("chatter", []):
        if item.get("decision", "REMOVE") == "REMOVE":
            removed[item["phrase_id"]] = {"kind": "chatter", "source": item["id"], "status": item["status"],
                                          "reason": item["reason"]}
    return removed


def plan_cuts(analysis: dict[str, Any]) -> list[dict[str, Any]]:
    params = {**DEFAULT_PARAMS, **analysis.get("params", {})}
    words = analysis["words"]
    phrases = analysis["phrases"]
    duration = float(analysis["duration_seconds"])
    silences = analysis.get("silences") or []
    has_silence_data = analysis.get("silence_detection", {}).get("ran", False)
    overrides = analysis.get("overrides", {})
    room = float(params["room_tone"])
    min_cut = float(params["min_cut"])

    removed = removed_phrase_ids(analysis)
    removed_words: dict[int, dict[str, Any]] = {}
    for pid, info in removed.items():
        p = phrases[pid]
        for wi in range(p["first_word"], p["last_word"] + 1):
            removed_words[wi] = info
    kept = [w for w in words if w["index"] not in removed_words]
    if not kept:
        raise SmartCutError("The current decisions remove every spoken word. Select at least one take.")

    cuts: list[dict[str, Any]] = []
    boundaries = [None] + kept + [None]
    for prev, nxt in zip(boundaries, boundaries[1:]):
        gap_start = prev["end"] if prev else 0.0
        gap_end = nxt["start"] if nxt else duration
        if gap_end - gap_start <= 0:
            continue
        cut_id = f"gap-{prev['index'] if prev else 'start'}-{nxt['index'] if nxt else 'end'}"
        inside = [removed_words[w["index"]] for w in words
                  if w["index"] in removed_words and w["start"] >= gap_start - 1e-6 and w["end"] <= gap_end + 1e-6]

        keep_after = room if prev else 0.0
        keep_before = room if nxt else 0.0
        if inside:
            statuses = {i["status"] for i in inside}
            status = REVIEW if REVIEW in statuses else (USER if USER in statuses else AUTO)
            kind = "failed_take" if any(i["kind"] == "failed_take" for i in inside) else "chatter"
            reason = "; ".join(dict.fromkeys(i["reason"] for i in inside))
            if not prev:
                keep_before = max(room, float(params["lead_in"]))
            if not nxt:
                keep_after = max(room, float(params["tail"]))
            start, end = gap_start + keep_after, gap_end - keep_before
            action = "REMOVE"
        else:
            length = gap_end - gap_start
            if not prev:
                target, kind, reason = float(params["lead_in"]), "lead_in", "extended silence before speaking"
            elif not nxt:
                target, kind, reason = float(params["tail"]), "tail", "extended silence after the last sentence"
            else:
                if length < float(params["min_silence"]):
                    continue
                sentence = prev["sentence_end"]
                target = float(params["target_pause_sentence" if sentence else "target_pause_mid"])
                kind = "silence"
                reason = "long pause between sentences" if sentence else "long hesitation pause inside a sentence"
            if length <= target + min_cut:
                continue
            if prev and nxt:
                keep_after = max(room, target / 2)
                keep_before = max(room, target - keep_after)
            elif prev:
                keep_after = max(room, target)
            else:
                keep_before = max(room, target)
            start, end = gap_start + keep_after, gap_end - keep_before
            action = "SHORTEN"
            status = AUTO
            if has_silence_data:
                inter = _silence_within(start, end, silences)
                if inter is None or inter[1] - inter[0] < min_cut:
                    continue  # audio is not silent there: keep the original
                if inter[1] - inter[0] < (end - start) * 0.9:
                    status = REVIEW
                    reason += "; part of the gap is above the silence threshold (breath/laugh/noise?)"
                start, end = inter
            else:
                status = REVIEW
                reason += "; silence not verified by audio analysis"
        if end - start < min_cut:
            continue
        override = overrides.get(cut_id)
        if override == "KEEP":
            continue
        if override == "APPROVE":
            status = USER
        cuts.append({
            "id": cut_id,
            "start": round(start, 3),
            "end": round(end, 3),
            "action": action,
            "kind": kind,
            "reason": reason,
            "status": status,
        })

    for manual in analysis.get("manual_cuts", []):
        cuts.append({
            "id": manual.get("id", f"manual-{len(cuts) + 1}"),
            "start": round(float(manual["start"]), 3),
            "end": round(float(manual["end"]), 3),
            "action": manual.get("action", "REMOVE"),
            "kind": manual.get("kind", "manual"),
            "reason": manual.get("reason", "manual editorial decision"),
            "status": manual.get("status", REVIEW),
        })
    cuts.sort(key=lambda c: c["start"])
    for a, b in zip(cuts, cuts[1:]):
        if b["start"] < a["end"]:
            raise SmartCutError(f"Cuts {a['id']} and {b['id']} overlap. Adjust manual_cuts or overrides.")
    for cut in cuts:
        if cut["start"] < 0 or cut["end"] > duration + 1e-6 or cut["end"] <= cut["start"]:
            raise SmartCutError(f"Cut {cut['id']} has invalid times")
        for w in kept:
            if _overlap(cut["start"], cut["end"], w["start"], w["end"]) > 0:
                raise SmartCutError(f"Cut {cut['id']} would remove part of the kept word \"{w['text']}\"")
    return cuts


def kept_phrases(analysis: dict[str, Any]) -> list[dict[str, Any]]:
    removed = removed_phrase_ids(analysis)
    return [{"start": p["start"], "end": p["end"], "text": p["text"]}
            for p in analysis["phrases"] if p["id"] not in removed]


def unresolved_items(analysis: dict[str, Any], cuts: list[dict[str, Any]]) -> list[str]:
    problems = []
    for group in analysis.get("take_groups", []):
        if group.get("status") == REVIEW:
            problems.append(f"{group['id']}: {group.get('review_reason') or 'needs review'}")
        if group.get("selected_take") not in {a["take"] for a in group["attempts"]}:
            problems.append(f"{group['id']}: selected_take must be one of the recorded takes")
    for item in analysis.get("chatter", []):
        if item.get("status") == REVIEW:
            problems.append(f"{item['id']}: {item['reason']}")
    for cut in cuts:
        if cut["status"] == REVIEW:
            problems.append(f"{cut['id']} ({cut['start']:.2f}–{cut['end']:.2f}s): {cut['reason']}")
    return problems


def statistics(analysis: dict[str, Any], cuts: list[dict[str, Any]]) -> dict[str, Any]:
    duration = float(analysis["duration_seconds"])
    removed_total = sum(c["end"] - c["start"] for c in cuts)
    failed = sum(c["end"] - c["start"] for c in cuts if c["kind"] in {"failed_take", "chatter", "manual"})
    groups = analysis.get("take_groups", [])
    review = [g for g in groups if g.get("status") == REVIEW]
    review += [c for c in analysis.get("chatter", []) if c.get("status") == REVIEW]
    review += [c for c in cuts if c["status"] == REVIEW]
    return {
        "original_duration": round(duration, 2),
        "final_duration": round(duration - removed_total, 2),
        "silence_removed": round(removed_total - failed, 2),
        "failed_footage_removed": round(failed, 2),
        "number_of_cuts": len(cuts),
        "take_groups": len(groups),
        "selected_takes": len(groups),
        "segments_requiring_review": len(review),
    }


# ---------------------------------------------------------------------------
# Analysis assembly and reporting


def build_analysis(transcript: dict[str, Any], duration: float, silences: list[dict[str, float]] | None,
                   params: dict[str, Any] | None = None, *, silence_ran: bool = False,
                   rms_lookup: dict[tuple[float, float], float] | None = None,
                   source_file: str = "", source_sha256: str = "") -> dict[str, Any]:
    params = {**DEFAULT_PARAMS, **(params or {})}
    words = extract_words(transcript)
    if not words:
        raise SmartCutError("The transcript has no timed words. Run the transcribe command first.")
    phrases = build_phrases(words, float(params["phrase_gap"]))
    groups = detect_take_groups(phrases, params)
    score_groups(groups, phrases, words, params, rms_lookup)

    in_groups = {pid for g in groups for a in g["attempts"] for pid in a["phrase_ids"] + a["chatter_phrase_ids"]}
    chatter = []
    for p in phrases:
        if p["id"] in in_groups:
            continue
        reason = is_chatter(p)
        if reason:
            filler_only = reason == "filler-only sound"
            chatter.append({
                "id": f"chatter-{len(chatter) + 1}",
                "phrase_id": p["id"],
                "start": p["start"],
                "end": p["end"],
                "text": p["text"],
                "reason": reason,
                "decision": "REMOVE",
                # A standalone filler is safe to drop; a lone restart phrase may be real content.
                "status": AUTO if filler_only else REVIEW,
            })

    analysis = {
        "version": 1,
        "engine": "smart-cut-best-take",
        "source_file": source_file,
        "source_sha256": source_sha256,
        "duration_seconds": round(float(duration), 3),
        "params": params,
        "silence_detection": {"ran": silence_ran, "noise_db": params["noise_db"],
                              "min_silence": params["min_silence"]},
        "silences": silences or [],
        "words": words,
        "phrases": phrases,
        "take_groups": groups,
        "chatter": chatter,
        "overrides": {},
        "manual_cuts": [],
        "note": ("Editable, non-destructive decision log. Technical prescores ignore face, gestures and energy; "
                 "set each attempt's final 'score' after visual review. Resolve every NEEDS REVIEW item with the user "
                 "(change selected_take/status to USER-APPROVED, or overrides {cut_id: KEEP|APPROVE}) before apply-cuts."),
    }
    analysis["proposed_cuts"] = plan_cuts(analysis)
    return analysis


def _ts(seconds: float) -> str:
    seconds = max(0.0, seconds)
    minutes, secs = divmod(seconds, 60)
    return f"{int(minutes):02d}:{secs:05.2f}"


def _md(text: str) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def render_report(analysis: dict[str, Any], cuts: list[dict[str, Any]], *, final: bool = False) -> str:
    stats = statistics(analysis, cuts)
    duration = float(analysis["duration_seconds"])
    title = "Smart Cut — final decision report" if final else "Smart Cut — draft for review"
    lines = [f"# {title}", "",
             f"Source: `{analysis.get('source_file', '')}` · duration {_ts(duration)}", ""]
    if not analysis.get("silence_detection", {}).get("ran"):
        lines += ["> Audio silence detection did not run: pause cuts are unverified and marked NEEDS REVIEW.", ""]

    lines += ["## B. Editing Decision Log", "", "| Original timestamp | Action | Reason | Status |", "|---|---|---|---|"]
    cursor = 0.0
    for cut in cuts:
        if cut["start"] > cursor:
            lines.append(f"| {_ts(cursor)}–{_ts(cut['start'])} | KEEP | selected speech / natural rhythm | — |")
        lines.append(f"| {_ts(cut['start'])}–{_ts(cut['end'])} | {cut['action']} | {_md(cut['reason'])} | {cut['status']} |")
        cursor = cut["end"]
    if cursor < duration:
        lines.append(f"| {_ts(cursor)}–{_ts(duration)} | KEEP | selected speech / natural rhythm | — |")

    lines += ["", "## C. Take Comparison Report", ""]
    if not analysis.get("take_groups"):
        lines += ["No repeated attempts were detected in the transcript.", ""]
    for group in analysis.get("take_groups", []):
        lines += [f"### {group['id']} — {group['status']}", ""]
        if group.get("review_reason"):
            lines += [f"Review reason: {group['review_reason']}", ""]
        lines += ["| Take | Time | Text | Tech prescore | Final score | Decision | Reason |",
                  "|---|---|---|---:|---:|---|---|"]
        for a in group["attempts"]:
            final_score = f"{a['score']}/10" if a.get("score") is not None else "—"
            decision = "Select" if a["take"] == group.get("selected_take") else "Remove"
            lines.append(f"| Take {a['take']} | {_ts(a['start'])}–{_ts(a['end'])} | {_md(a['text'])} | "
                         f"{a['prescore']}/10 | {final_score} | {decision} | {_md(a.get('reason', ''))} |")
        lines.append("")

    review_rows = []
    for group in analysis.get("take_groups", []):
        if group.get("status") == REVIEW:
            ranked = sorted(group["attempts"], key=lambda a: -a["prescore"])
            other = ranked[1]["take"] if len(ranked) > 1 else "—"
            review_rows.append(f"| {_ts(group['attempts'][0]['start'])}–{_ts(group['attempts'][-1]['end'])} | "
                               f"Take {group['selected_take']} | Take {other} | Take {group['selected_take']} | "
                               f"{_md(group['review_reason'])} |")
    for item in analysis.get("chatter", []):
        if item.get("status") == REVIEW:
            review_rows.append(f"| {_ts(item['start'])}–{_ts(item['end'])} | Remove \"{_md(item['text'])}\" | Keep | Remove | "
                               f"{_md(item['reason'])} |")
    for cut in cuts:
        if cut["status"] == REVIEW and cut["kind"] not in {"failed_take", "chatter"}:
            review_rows.append(f"| {_ts(cut['start'])}–{_ts(cut['end'])} | {cut['action']} (`{cut['id']}`) | Keep pause | "
                               f"{cut['action']} | {_md(cut['reason'])} |")
    lines += ["## D. Human Review List", ""]
    if review_rows:
        lines += ["| Timestamp | Option A | Option B | Recommendation | Reason |", "|---|---|---|---|---|", *review_rows]
    else:
        lines.append("No segments currently require manual approval.")

    lines += ["", "## E. Final Statistics" if final else "## E. Statistics (projected)", "",
              f"- Original duration: {stats['original_duration']:.2f}s",
              f"- Final duration: {stats['final_duration']:.2f}s",
              f"- Total silence removed: {stats['silence_removed']:.2f}s",
              f"- Total failed footage removed: {stats['failed_footage_removed']:.2f}s",
              f"- Number of cuts: {stats['number_of_cuts']}",
              f"- Number of selected takes: {stats['selected_takes']}",
              f"- Segments requiring review: {stats['segments_requiring_review']}", ""]
    lines += ["Technical prescores measure completeness, fluency, ASR confidence, pace and audio level only. "
              "Delivery, facial expression and gestures must be reviewed on frames before the final score.", ""]
    return "\n".join(lines)
