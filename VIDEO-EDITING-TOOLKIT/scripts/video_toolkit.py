#!/usr/bin/env python3
"""Small FFmpeg-based editing toolkit for Claude Code cloud sessions."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CONFIG = ROOT / "config" / "default-style.json"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import smart_cut  # noqa: E402  (local module next to this script)


class ToolkitError(RuntimeError):
    pass


def load_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ToolkitError(f"File not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ToolkitError(f"Invalid JSON in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ToolkitError(f"Expected a JSON object in {path}")
    return data


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require_tool(name: str) -> str:
    resolved = shutil.which(name)
    if not resolved:
        raise ToolkitError(f"Required tool '{name}' is not installed. Run scripts/setup_cloud_environment.sh first.")
    return resolved


def run(command: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            command,
            check=True,
            text=True,
            stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.PIPE if capture else None,
        )
    except subprocess.CalledProcessError as exc:
        details = (exc.stderr or exc.stdout or "").strip()
        raise ToolkitError(f"Command failed ({exc.returncode}): {' '.join(command)}\n{details[-4000:]}") from exc


def probe_video(path: Path) -> dict[str, Any]:
    require_tool("ffprobe")
    if not path.is_file():
        raise ToolkitError(f"Input video does not exist: {path}")
    result = run([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,format_name,size:stream=index,codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,sample_rate,channels",
        "-of", "json", str(path)
    ], capture=True)
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise ToolkitError("ffprobe returned invalid JSON") from exc
    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    if not video:
        raise ToolkitError("The input file does not contain a video stream")
    duration = float(data.get("format", {}).get("duration") or 0)
    if duration <= 0:
        raise ToolkitError("Could not determine a valid video duration")
    return {
        "file": str(path),
        "duration_seconds": round(duration, 3),
        "size_bytes": int(data.get("format", {}).get("size") or path.stat().st_size),
        "container": data.get("format", {}).get("format_name"),
        "video": video,
        "audio": audio,
        "has_audio": audio is not None,
    }


def command_inspect(args: argparse.Namespace) -> None:
    info = probe_video(Path(args.input).expanduser().resolve())
    if args.output:
        write_json(Path(args.output), info)
    print(json.dumps(info, ensure_ascii=False, indent=2))


def command_transcribe(args: argparse.Namespace) -> None:
    source = Path(args.input).expanduser().resolve()
    info = probe_video(source)
    if not info["has_audio"]:
        raise ToolkitError("The input video has no audio stream to transcribe")
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise ToolkitError("faster-whisper is not installed. Run scripts/setup_cloud_environment.sh") from exc

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, language_info = model.transcribe(
        str(source),
        language=args.language or None,
        word_timestamps=True,
        vad_filter=True,
        beam_size=5,
    )
    output_segments = []
    for segment in segments:
        words = []
        for word in (segment.words or []):
            if word.start is None or word.end is None:
                continue
            words.append({
                "start": round(float(word.start), 3),
                "end": round(float(word.end), 3),
                "text": word.word,
                "probability": round(float(word.probability), 4) if word.probability is not None else None,
            })
        output_segments.append({
            "start": round(float(segment.start), 3),
            "end": round(float(segment.end), 3),
            "text": segment.text.strip(),
            "words": words,
        })
    result = {
        "source_file": source.name,
        "source_sha256": sha256(source),
        "duration_seconds": info["duration_seconds"],
        "language": language_info.language,
        "language_probability": round(float(language_info.language_probability), 4),
        "model": args.model,
        "segments": output_segments,
        "note": "Machine transcript only. Review and approve the full subtitle text before rendering.",
    }
    write_json(Path(args.output), result)
    print(f"Transcript saved: {args.output}")
    print(f"Detected language: {result['language']} ({result['language_probability']:.0%})")
    print(f"Segments: {len(output_segments)}")


def validate_subtitle_data(data: dict[str, Any]) -> None:
    if data.get("version") != 1:
        raise ToolkitError("approved_subtitles.json must have version: 1")
    segments = data.get("segments")
    if not isinstance(segments, list):
        raise ToolkitError("approved_subtitles.json must contain a 'segments' array")
    previous_start = -1.0
    for index, segment in enumerate(segments, start=1):
        if not isinstance(segment, dict):
            raise ToolkitError(f"Subtitle segment {index} must be an object")
        start, end = segment.get("start"), segment.get("end")
        if not isinstance(start, (int, float)) or not isinstance(end, (int, float)) or start < 0 or end <= start:
            raise ToolkitError(f"Subtitle segment {index} has invalid start/end times")
        if start < previous_start:
            raise ToolkitError("Subtitle segments must be ordered by start time")
        previous_start = float(start)
        parts = segment.get("parts")
        if parts is None:
            if not isinstance(segment.get("text"), str) or not segment["text"].strip():
                raise ToolkitError(f"Subtitle segment {index} needs text or parts")
        else:
            if "text" in segment:
                raise ToolkitError(f"Subtitle segment {index} must use either text or parts, not both")
            if not isinstance(parts, list) or not parts:
                raise ToolkitError(f"Subtitle segment {index} parts must be a non-empty array")
            for part in parts:
                if not isinstance(part, dict) or not isinstance(part.get("text"), str):
                    raise ToolkitError(f"Subtitle segment {index} contains an invalid part")
                if part.get("style", "normal") not in {"normal", "gold", "script", "gold_script"}:
                    raise ToolkitError(f"Subtitle segment {index} has an unsupported part style")


def command_approve(args: argparse.Namespace) -> None:
    if not args.confirm_user_approval:
        raise ToolkitError("Refusing to save approval without --confirm-user-approval after explicit user approval in chat")
    source = Path(args.source).expanduser().resolve()
    source_info = probe_video(source)
    record: dict[str, Any] = {
        "version": 1,
        "source_file": source.name,
        "source_sha256": sha256(source),
        "approved_at": datetime.now(timezone.utc).isoformat(),
        "approval_basis": "explicit_user_decision_in_current_Claude_Code_chat",
    }
    if args.no_subtitles:
        record["status"] = "NO_SUBTITLES_APPROVED"
        record["subtitle_sha256"] = None
    else:
        if not args.subtitles:
            raise ToolkitError("Provide --subtitles or explicitly use --no-subtitles")
        subtitles_path = Path(args.subtitles).expanduser().resolve()
        subtitles = load_json(subtitles_path)
        validate_subtitle_data(subtitles)
        for index, segment in enumerate(subtitles.get("segments", []), start=1):
            if float(segment["end"]) > float(source_info["duration_seconds"]) + 0.05:
                raise ToolkitError(f"Subtitle segment {index} extends beyond the source video duration")
        record["status"] = "SUBTITLES_APPROVED"
        record["subtitle_file"] = str(subtitles_path)
        record["subtitle_sha256"] = sha256(subtitles_path)
    approval_path = Path(args.approval).expanduser().resolve()
    write_json(approval_path, record)
    print(f"Approval saved: {approval_path}")
    print(f"Status: {record['status']}")


def ass_time(seconds: float) -> str:
    total_cs = max(0, int(round(seconds * 100)))
    hours, remainder = divmod(total_cs, 360000)
    minutes, remainder = divmod(remainder, 6000)
    secs, centis = divmod(remainder, 100)
    return f"{hours}:{minutes:02d}:{secs:02d}.{centis:02d}"


def ass_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", "\\N")


def remove_intervals(duration: float, cuts: list[dict[str, Any]]) -> list[tuple[float, float]]:
    clean: list[tuple[float, float]] = []
    cursor = 0.0
    for cut in sorted(cuts, key=lambda x: float(x["start"])):
        start, end = float(cut["start"]), float(cut["end"])
        if start < cursor or end <= start or end > duration:
            raise ToolkitError(f"Invalid or overlapping cut interval: {start}–{end}")
        if start > cursor:
            clean.append((cursor, start))
        cursor = end
    if cursor < duration:
        clean.append((cursor, duration))
    if not clean:
        raise ToolkitError("The edit plan removes the entire video")
    return clean


def map_time_to_output(value: float, cuts: list[dict[str, Any]]) -> float:
    removed = 0.0
    for cut in sorted(cuts, key=lambda x: float(x["start"])):
        start, end = float(cut["start"]), float(cut["end"])
        if start < value < end:
            raise ToolkitError(
                f"A cut ({start:.2f}–{end:.2f}s) intersects a subtitle segment. "
                "Move the cut into silence or adjust the subtitle segmentation before approval."
            )
        if end <= value:
            removed += end - start
    return max(0.0, value - removed)


def map_subtitles(data: dict[str, Any], cuts: list[dict[str, Any]]) -> list[dict[str, Any]]:
    mapped = []
    for segment in data.get("segments", []):
        original_start, original_end = float(segment["start"]), float(segment["end"])
        for cut in cuts:
            cut_start, cut_end = float(cut["start"]), float(cut["end"])
            if original_start < cut_end and original_end > cut_start:
                raise ToolkitError(
                    f"A cut ({cut_start:.2f}–{cut_end:.2f}s) intersects subtitle text "
                    f"({original_start:.2f}–{original_end:.2f}s). Move the cut fully into silence."
                )
        item = dict(segment)
        item["start"] = map_time_to_output(original_start, cuts)
        item["end"] = map_time_to_output(original_end, cuts)
        if item["end"] > item["start"]:
            mapped.append(item)
    return mapped


def subtitle_ass(data: dict[str, Any], config: dict[str, Any], cuts: list[dict[str, Any]]) -> str:
    style = config["subtitles"]
    margin_v = int(style.get("margin_v", 500))
    font_size = int(style.get("font_size", 58))
    gold_size = int(style.get("gold_font_size", font_size))
    script_size = int(style.get("script_font_size", 72))
    gold = "&H005CC9FF"  # #FFC95C in ASS BGR order
    outline = "&H00151515"
    lines = [
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]", "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Default,{style.get('font_name','DejaVu Sans')},{font_size},&H00FFFFFF,&H000000FF,{outline},&H64000000,0,0,1,3,1,2,90,90,{margin_v},1",
        f"Style: Gold,{style.get('font_name','DejaVu Sans')},{gold_size},{gold},&H000000FF,{outline},&H64000000,1,0,1,3,1,2,90,90,{margin_v},1",
        f"Style: Script,{style.get('script_font_name','Great Vibes')},{script_size},&H00FFFFFF,&H000000FF,{outline},&H64000000,0,0,1,2,1,2,90,90,{margin_v},1",
        f"Style: GoldScript,{style.get('script_font_name','Great Vibes')},{script_size},{gold},&H000000FF,{outline},&H64000000,1,0,1,2,1,2,90,90,{margin_v},1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    for segment in map_subtitles(data, cuts):
        start, end = ass_time(float(segment["start"])), ass_time(float(segment["end"]))
        content = []
        parts = segment.get("parts")
        if parts is None:
            content.append(ass_escape(segment["text"]))
        else:
            for part in parts:
                style_name = {"normal": "Default", "gold": "Gold", "script": "Script", "gold_script": "GoldScript"}[part.get("style", "normal")]
                content.append("{" + f"\\r{style_name}" + "}" + ass_escape(part["text"]))
            content.append("{\\rDefault}")
        text = "".join(content)
        if not text.strip():
            continue
        text = "{\\fad(90,110)}" + text
        lines.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{text}")
    return "\n".join(lines) + "\n"


def make_timeline(duration: float, cuts: list[dict[str, Any]], zoom_events: list[dict[str, Any]]) -> list[dict[str, float]]:
    kept = remove_intervals(duration, cuts)
    events = sorted(zoom_events, key=lambda x: float(x["start"]))
    for event in events:
        event_start, event_end = float(event["start"]), float(event["end"])
        if event_start < 0 or event_end <= event_start or event_end > duration:
            raise ToolkitError(f"Invalid zoom event interval: {event_start}–{event_end}")
    result: list[dict[str, float]] = []
    for kept_start, kept_end in kept:
        boundaries = {kept_start, kept_end}
        for event in events:
            start, end = float(event["start"]), float(event["end"])
            if not 1.0 <= float(event.get("zoom", 1.0)) <= 1.25:
                raise ToolkitError("Zoom must be between 1.00 and 1.25 in V1")
            if kept_start < start < kept_end:
                boundaries.add(start)
            if kept_start < end < kept_end:
                boundaries.add(end)
        points = sorted(boundaries)
        for start, end in zip(points, points[1:]):
            midpoint = (start + end) / 2
            zoom = 1.0
            for event in events:
                if float(event["start"]) <= midpoint < float(event["end"]):
                    zoom = float(event.get("zoom", 1.0))
            result.append({"start": start, "end": end, "zoom": zoom})
    return result


def ffmpeg_escape_path(path: Path) -> str:
    return str(path.resolve()).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def command_render(args: argparse.Namespace) -> None:
    require_tool("ffmpeg")
    source = Path(args.input).expanduser().resolve()
    source_info = probe_video(source)
    if not source_info["has_audio"]:
        raise ToolkitError("V1 requires an original audio stream so that speech is preserved")
    plan_path = Path(args.plan).expanduser().resolve()
    plan = load_json(plan_path)
    if plan.get("version") != 1:
        raise ToolkitError("edit_plan.json must have version: 1")
    approval_path = Path(args.approval).expanduser().resolve()
    approval = load_json(approval_path)
    if approval.get("source_sha256") != sha256(source):
        raise ToolkitError("Subtitle approval is for a different source video. Reconfirm before rendering.")

    subtitle_path = Path(args.subtitles).expanduser().resolve() if args.subtitles else None
    status = approval.get("status")
    if status == "SUBTITLES_APPROVED":
        if not subtitle_path or not subtitle_path.is_file():
            raise ToolkitError("Approved subtitles are missing")
        if approval.get("subtitle_sha256") != sha256(subtitle_path):
            raise ToolkitError("Approved subtitles have changed. Re-approve the exact current version before rendering.")
        subtitles = load_json(subtitle_path)
        validate_subtitle_data(subtitles)
    elif status == "NO_SUBTITLES_APPROVED":
        if subtitle_path:
            raise ToolkitError("Approval says NO_SUBTITLES_APPROVED; do not pass a subtitle file")
        subtitles = None
    else:
        raise ToolkitError("Hard Render Lock: rendering requires SUBTITLES_APPROVED or NO_SUBTITLES_APPROVED")

    smart = plan.get("smart_cut")
    if smart:
        decisions_path = Path(smart.get("decisions_file", "")).expanduser().resolve()
        if not decisions_path.is_file():
            raise ToolkitError("The edit plan references Smart Cut decisions that are missing. Re-run apply-cuts.")
        if sha256(decisions_path) != smart.get("decisions_sha256"):
            raise ToolkitError("Smart Cut decisions changed after approval. Review them with the user and re-run apply-cuts.")
        if smart.get("source_sha256") and smart.get("source_sha256") != approval.get("source_sha256"):
            raise ToolkitError("Smart Cut decisions were approved for a different source video.")

    cuts = plan.get("cuts", [])
    zoom_events = plan.get("zoom_events", [])
    timeline = make_timeline(float(source_info["duration_seconds"]), cuts, zoom_events)
    output_duration = sum(segment["end"] - segment["start"] for segment in timeline)
    for index, title in enumerate(plan.get("titles", []), start=1):
        start, end = float(title.get("start", -1)), float(title.get("end", -1))
        if start < 0 or end <= start or end > output_duration:
            raise ToolkitError(f"Title event {index} has invalid output-timeline times")
        if title.get("position", "top") not in {"top", "center", "bottom"}:
            raise ToolkitError(f"Title event {index} has an unsupported position")
    for index, event in enumerate(plan.get("sfx", []), start=1):
        at = float(event.get("at", -1))
        volume = float(event.get("volume", 0.18))
        if at < 0 or at >= output_duration or not 0 <= volume <= 1:
            raise ToolkitError(f"SFX event {index} has invalid output-timeline time or volume")
    fps = int(plan.get("fps", 30))
    config = load_json(Path(args.config).expanduser().resolve()) if args.config else load_json(DEFAULT_CONFIG)
    width, height = config.get("canvas", {}).get("width", 1080), config.get("canvas", {}).get("height", 1920)
    if (width, height) != (1080, 1920):
        raise ToolkitError("V1 currently supports the approved 1080x1920 vertical 9:16 canvas")

    output = Path(args.output).expanduser().resolve()
    if output == source:
        raise ToolkitError("Output path must not overwrite the source video")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="video-toolkit-") as temp_name:
        temp = Path(temp_name)
        filter_parts = []
        concat_labels = []
        fade = max(0.0, min(0.05, float(plan.get("audio_edge_fade_ms", 10)) / 1000.0))
        cut_starts = {round(float(c["start"]), 3) for c in cuts}
        cut_ends = {round(float(c["end"]), 3) for c in cuts}
        for index, segment in enumerate(timeline):
            start, end, zoom = segment["start"], segment["end"], segment["zoom"]
            # Micro fades only where audio is actually spliced (not at zoom splits) to avoid clicks.
            audio_fx = ""
            seg_len = end - start
            if fade > 0 and seg_len > 4 * fade:
                if round(start, 3) in cut_ends:
                    audio_fx += f",afade=t=in:st=0:d={fade:.3f}"
                if round(end, 3) in cut_starts:
                    audio_fx += f",afade=t=out:st={seg_len - fade:.3f}:d={fade:.3f}"
            filter_parts.append(
                f"[0:v]trim=start={start:.3f}:end={end:.3f},setpts=PTS-STARTPTS,"
                f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},"
                f"scale=ceil(iw*{zoom:.4f}/2)*2:ceil(ih*{zoom:.4f}/2)*2,crop={width}:{height},"
                f"fps={fps},setsar=1[v{index}]"
            )
            filter_parts.append(
                f"[0:a]atrim=start={start:.3f}:end={end:.3f},asetpts=PTS-STARTPTS{audio_fx}[a{index}]"
            )
            concat_labels.extend([f"[v{index}]", f"[a{index}]"])
        filter_parts.append("".join(concat_labels) + f"concat=n={len(timeline)}:v=1:a=1[vcat][acat]")

        video_label = "vcat"
        title_events = plan.get("titles", [])
        title_font = config.get("graphics", {}).get("font_file", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
        for index, title in enumerate(title_events):
            text_path = temp / f"title-{index}.txt"
            text_path.write_text(str(title.get("text", "")), encoding="utf-8")
            if not text_path.read_text(encoding="utf-8").strip():
                continue
            position = title.get("position", "top")
            y_expr = {"top": "220", "center": "(h-text_h)/2", "bottom": "h-text_h-560"}.get(position)
            if y_expr is None:
                raise ToolkitError(f"Unsupported title position: {position}")
            title_color = str(title.get("color", "white"))
            if not all(ch.isalnum() or ch in "#@" for ch in title_color):
                raise ToolkitError(f"Unsafe title color value: {title_color}")
            font_path = Path(title_font)
            if not font_path.is_file():
                raise ToolkitError(f"Title font file is missing: {font_path}")
            next_label = f"vtitle{index}"
            filter_parts.append(
                f"[{video_label}]drawtext=textfile='{ffmpeg_escape_path(text_path)}':"
                f"fontfile='{ffmpeg_escape_path(font_path)}':fontsize={int(title.get('font_size', 70))}:"
                f"fontcolor={title_color}:borderw=4:bordercolor=black@0.75:"
                f"x=(w-text_w)/2:y={y_expr}:enable='between(t,{float(title['start']):.3f},{float(title['end']):.3f})'[{next_label}]"
            )
            video_label = next_label

        if subtitles is not None:
            ass_path = temp / "captions.ass"
            ass_path.write_text(subtitle_ass(subtitles, config, cuts), encoding="utf-8")
            next_label = "vsubtitles"
            filter_parts.append(f"[{video_label}]ass='{ffmpeg_escape_path(ass_path)}'[{next_label}]")
            video_label = next_label

        sfx_events = plan.get("sfx", [])
        inputs = ["-i", str(source)]
        for event in sfx_events:
            sfx_path = Path(event["path"]).expanduser().resolve()
            if not sfx_path.is_file():
                raise ToolkitError(f"SFX file not found: {sfx_path}")
            inputs.extend(["-i", str(sfx_path)])
        if sfx_events:
            mix_labels = ["[abase]"]
            filter_parts.append("[acat]aresample=48000[abase]")
            for index, event in enumerate(sfx_events, start=1):
                delay = max(0, int(round(float(event["at"]) * 1000)))
                volume = min(1.0, max(0.0, float(event.get("volume", 0.18))))
                label = f"sfx{index}"
                filter_parts.append(
                    f"[{index}:a]aresample=48000,asetpts=PTS-STARTPTS,volume={volume:.3f},adelay={delay}|{delay}[{label}]"
                )
                mix_labels.append(f"[{label}]")
            filter_parts.append("".join(mix_labels) + f"amix=inputs={len(mix_labels)}:duration=first:dropout_transition=0,alimiter=limit=0.95[aout]")
        else:
            filter_parts.append("[acat]aresample=48000[aout]")

        filter_complex = ";".join(filter_parts)
        command = ["ffmpeg", "-hide_banner", "-y", *inputs,
                   "-filter_complex", filter_complex,
                   "-map", f"[{video_label}]", "-map", "[aout]",
                   "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(output)]
        run(command)

    print(f"Rendered: {output}")
    print(f"Duration after cuts: {sum(s['end'] - s['start'] for s in timeline):.2f}s")
    print("Next: run the validate command, then send the MP4 as an attachment in this same Claude Code chat.")


def command_validate(args: argparse.Namespace) -> None:
    path = Path(args.input).expanduser().resolve()
    info = probe_video(path)
    video = info["video"]
    audio = info["audio"]
    checks = {
        "video_stream_present": True,
        "audio_stream_present": audio is not None,
        "vertical_9_16": int(video.get("width", 0)) == 1080 and int(video.get("height", 0)) == 1920,
        "h264_video": video.get("codec_name") == "h264",
        "aac_audio": audio is not None and audio.get("codec_name") == "aac",
        "positive_duration": info["duration_seconds"] > 0,
        "file_nonempty": path.stat().st_size > 0,
    }
    report = {"file": str(path), "duration_seconds": info["duration_seconds"], "checks": checks,
              "status": "PASS" if all(checks.values()) else "FAIL"}
    if args.output:
        write_json(Path(args.output), report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not all(checks.values()):
        raise ToolkitError("Final MP4 validation failed. Do not deliver it as finished.")


# ---------------------------------------------------------------------------
# Smart Cut & Best Take Engine (see 08-VIDEO-STUDIO/SMART-CUT-BEST-TAKE-ENGINE.md)


def detect_silences(path: Path, noise_db: float, min_duration: float, duration: float) -> list[dict[str, float]]:
    require_tool("ffmpeg")
    result = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0",
                  "-af", f"silencedetect=noise={noise_db:.1f}dB:d={min_duration:.3f}", "-f", "null", "-"],
                 capture=True)
    silences: list[dict[str, float]] = []
    start: float | None = None
    for line in (result.stderr or "").splitlines():
        if "silence_start:" in line:
            start = max(0.0, float(line.split("silence_start:")[1].split()[0]))
        elif "silence_end:" in line and start is not None:
            end = float(line.split("silence_end:")[1].split()[0].rstrip("|"))
            silences.append({"start": round(start, 3), "end": round(min(end, duration), 3)})
            start = None
    if start is not None and duration - start > 0:
        silences.append({"start": round(start, 3), "end": round(duration, 3)})
    return silences


def estimate_noise_threshold(path: Path) -> dict[str, float]:
    """Estimate a silencedetect threshold from the recording's own noise floor."""
    require_tool("ffmpeg")
    result = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0", "-af",
                  "aresample=16000,asetnsamples=n=1600:p=0,astats=metadata=1:reset=1,"
                  "ametadata=mode=print:key=lavfi.astats.Overall.RMS_level:file=-",
                  "-f", "null", "-"], capture=True)
    levels = []
    for line in (result.stdout or "").splitlines():
        if "RMS_level=" in line:
            raw = line.split("=", 1)[1].strip()
            levels.append(-120.0 if raw in {"-inf", "inf", "nan"} else float(raw))
    if len(levels) < 5:
        raise ToolkitError("Could not measure the audio level to estimate a silence threshold. Use --noise-db -38.")
    levels.sort()
    floor = levels[int(len(levels) * 0.10)]
    speech = levels[int(len(levels) * 0.90)]
    threshold = min(-25.0, max(-55.0, floor + max(6.0, (speech - floor) * 0.3)))
    return {"noise_floor_db": round(floor, 1), "speech_level_db": round(speech, 1), "threshold_db": round(threshold, 1)}


def window_rms(path: Path, start: float, end: float) -> float | None:
    if end - start <= 0.01:
        return None
    result = run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{max(0.0, start):.3f}", "-t", f"{end - start:.3f}",
                  "-i", str(path), "-map", "0:a:0", "-af", "astats=metadata=0", "-f", "null", "-"], capture=True)
    value = None
    for line in (result.stderr or "").splitlines():
        if "RMS level dB:" in line:
            raw = line.split("RMS level dB:")[1].strip()
            value = -120.0 if raw in {"-inf", "inf", "nan"} else float(raw)
    return round(value, 1) if value is not None else None


def _smart_params(args: argparse.Namespace) -> dict[str, Any]:
    params: dict[str, Any] = {}
    for key in ("min_silence", "room_tone", "phrase_gap", "lead_in", "tail"):
        value = getattr(args, key, None)
        if value is not None:
            params[key] = float(value)
    return params


def command_smart_cut(args: argparse.Namespace) -> None:
    source = Path(args.input).expanduser().resolve()
    info = probe_video(source)
    if not info["has_audio"]:
        raise ToolkitError("Smart Cut needs the original audio stream")
    transcript = load_json(Path(args.transcript).expanduser().resolve())
    source_hash = sha256(source)
    if transcript.get("source_sha256") and transcript["source_sha256"] != source_hash:
        raise ToolkitError("The transcript was created for a different source video")
    params = _smart_params(args)
    noise_info: dict[str, Any] = {}
    silences: list[dict[str, float]] = []
    ran = False
    if not args.no_audio_analysis:
        if str(args.noise_db).lower() == "auto":
            noise_info = estimate_noise_threshold(source)
            params["noise_db"] = noise_info["threshold_db"]
        else:
            params["noise_db"] = float(args.noise_db)
        min_silence = params.get("min_silence", smart_cut.DEFAULT_PARAMS["min_silence"])
        # Detect with a shorter window than min_silence so that cut ranges can be clamped inside silence.
        silences = detect_silences(source, params["noise_db"], min(0.3, float(min_silence)), info["duration_seconds"])
        ran = True
    try:
        analysis = smart_cut.build_analysis(
            transcript, info["duration_seconds"], silences, params, silence_ran=ran,
            source_file=source.name, source_sha256=source_hash)
        if ran and not args.no_audio_analysis:
            rms_lookup = {}
            for group in analysis["take_groups"]:
                for attempt in group["attempts"]:
                    rms_lookup[(attempt["start"], attempt["end"])] = window_rms(source, attempt["start"], attempt["end"])
            if rms_lookup:
                for group in analysis["take_groups"]:
                    for attempt in group["attempts"]:
                        attempt.pop("metrics", None)
                smart_cut.score_groups(analysis["take_groups"], analysis["phrases"], analysis["words"],
                                       analysis["params"], rms_lookup)
                analysis["proposed_cuts"] = smart_cut.plan_cuts(analysis)
    except smart_cut.SmartCutError as exc:
        raise ToolkitError(str(exc)) from exc
    if noise_info:
        analysis["silence_detection"].update(noise_info)
    output = Path(args.output).expanduser().resolve()
    write_json(output, analysis)
    report = smart_cut.render_report(analysis, analysis["proposed_cuts"])
    if args.report:
        Path(args.report).expanduser().resolve().write_text(report, encoding="utf-8")
    stats = smart_cut.statistics(analysis, analysis["proposed_cuts"])
    print(f"Smart Cut analysis saved: {output}")
    if args.report:
        print(f"Review report saved: {args.report}")
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    print("Next: review takes on frames (continuity-check), resolve every NEEDS REVIEW item with the user, "
          "then run apply-cuts with --confirm-user-approval.")


def command_apply_cuts(args: argparse.Namespace) -> None:
    if not args.confirm_user_approval:
        raise ToolkitError("Refusing to apply Smart Cut decisions without --confirm-user-approval after the user approved them in chat")
    source = Path(args.input).expanduser().resolve()
    decisions_path = Path(args.decisions).expanduser().resolve()
    analysis = load_json(decisions_path)
    if analysis.get("engine") != "smart-cut-best-take":
        raise ToolkitError("Not a Smart Cut decisions file")
    if analysis.get("source_sha256") != sha256(source):
        raise ToolkitError("Smart Cut decisions were made for a different source video")
    for group in analysis.get("take_groups", []):
        if group.get("status") not in smart_cut.STATUSES:
            raise ToolkitError(f"{group['id']} has an unknown status: {group.get('status')}")
    try:
        cuts = smart_cut.plan_cuts(analysis)
    except smart_cut.SmartCutError as exc:
        raise ToolkitError(str(exc)) from exc
    unresolved = smart_cut.unresolved_items(analysis, cuts)
    if unresolved:
        raise ToolkitError("Human Review Mode: resolve these items with the user first:\n- " + "\n- ".join(unresolved))

    plan: dict[str, Any] = {"version": 1, "fps": 30, "zoom_events": [], "titles": [], "sfx": []}
    if args.plan_in:
        plan = load_json(Path(args.plan_in).expanduser().resolve())
        if plan.get("titles") or plan.get("sfx"):
            print("WARNING: titles/SFX use the output timeline; re-check their times after the new cuts.", file=sys.stderr)
    plan["cuts"] = [{"start": c["start"], "end": c["end"]} for c in cuts]
    for zoom in plan.get("zoom_events", []):
        for cut in cuts:
            if float(zoom["start"]) < cut["end"] and float(zoom["end"]) > cut["start"]:
                print(f"WARNING: zoom {zoom['start']}–{zoom['end']}s overlaps cut {cut['id']}", file=sys.stderr)
    plan.setdefault("audio_edge_fade_ms", 10)
    plan["smart_cut"] = {
        "decisions_file": str(decisions_path),
        "decisions_sha256": sha256(decisions_path),
        "source_sha256": analysis["source_sha256"],
        "approved_at": datetime.now(timezone.utc).isoformat(),
        "approval_basis": "explicit_user_decision_in_current_Claude_Code_chat",
    }
    plan_out = Path(args.plan_out).expanduser().resolve()
    write_json(plan_out, plan)
    if args.kept_transcript:
        write_json(Path(args.kept_transcript).expanduser().resolve(), {
            "source_file": analysis.get("source_file"),
            "source_sha256": analysis["source_sha256"],
            "timeline": "source",
            "phrases": smart_cut.kept_phrases(analysis),
            "note": "Speech kept after Smart Cut. Draft the subtitle version from these phrases (source timeline).",
        })
    if args.report:
        Path(args.report).expanduser().resolve().write_text(
            smart_cut.render_report(analysis, cuts, final=True), encoding="utf-8")
    print(f"Edit plan with Smart Cut cuts saved: {plan_out}")
    print(json.dumps(smart_cut.statistics(analysis, cuts), ensure_ascii=False, indent=2))


def _grab_frames(source: Path, times: list[float], output: Path, width: int = 320) -> None:
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for t in times:
        command += ["-ss", f"{max(0.0, t):.3f}", "-i", str(source)]
    scaled = "".join(f"[{i}:v]scale={width}:-2,setsar=1[f{i}];" for i in range(len(times)))
    if len(times) == 1:
        graph = f"[0:v]scale={width}:-2[out]"
    else:
        graph = scaled + "".join(f"[f{i}]" for i in range(len(times))) + f"hstack=inputs={len(times)}[out]"
    command += ["-filter_complex", graph, "-map", "[out]", "-frames:v", "1", "-q:v", "3", str(output)]
    run(command)


def command_continuity_check(args: argparse.Namespace) -> None:
    require_tool("ffmpeg")
    source = Path(args.input).expanduser().resolve()
    info = probe_video(source)
    analysis = load_json(Path(args.decisions).expanduser().resolve())
    if analysis.get("source_sha256") != sha256(source):
        raise ToolkitError("Smart Cut decisions were made for a different source video")
    try:
        cuts = smart_cut.plan_cuts(analysis)
    except smart_cut.SmartCutError as exc:
        raise ToolkitError(str(exc)) from exc
    frames_dir = Path(args.frames_dir).expanduser().resolve()
    frames_dir.mkdir(parents=True, exist_ok=True)
    duration = float(info["duration_seconds"])
    frame_step = 1.0 / 30
    report: dict[str, Any] = {"source_file": source.name, "cuts": [], "take_groups": []}
    for cut in cuts:
        before_t = max(0.0, cut["start"] - frame_step)
        after_t = min(duration - frame_step, cut["end"] + 0.001)
        image = frames_dir / f"{cut['id']}.jpg"
        _grab_frames(source, [before_t, after_t], image)
        before_rms = window_rms(source, max(0.0, cut["start"] - 0.12), cut["start"])
        after_rms = window_rms(source, cut["end"], min(duration, cut["end"] + 0.12))
        flags = []
        if isinstance(before_rms, float) and isinstance(after_rms, float) and abs(before_rms - after_rms) > 6.0:
            flags.append("audio level jump across the cut (background noise/room tone differs)")
        report["cuts"].append({**cut, "frames": str(image), "rms_before_db": before_rms, "rms_after_db": after_rms,
                               "audio_flags": flags,
                               "visual_check": "PENDING — inspect the before/after frame pair for head, face and gesture jumps"})
    for group in analysis.get("take_groups", []):
        image = frames_dir / f"{group['id']}.jpg"
        mids = [(a["start"] + a["end"]) / 2 for a in group["attempts"]]
        _grab_frames(source, mids, image, width=240)
        report["take_groups"].append({"id": group["id"], "frames": str(image),
                                      "takes_left_to_right": [a["take"] for a in group["attempts"]]})
    output = Path(args.output).expanduser().resolve()
    write_json(output, report)
    flagged = sum(1 for c in report["cuts"] if c["audio_flags"])
    print(f"Continuity material saved: {output} (frames in {frames_dir})")
    print(f"Cuts: {len(cuts)} · audio flags: {flagged} · visual checks pending: {len(cuts)}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Claude Code Video Editing Toolkit V1")
    sub = parser.add_subparsers(dest="command", required=True)
    inspect = sub.add_parser("inspect", help="Read video metadata using ffprobe")
    inspect.add_argument("--input", required=True)
    inspect.add_argument("--output")
    inspect.set_defaults(func=command_inspect)

    transcribe = sub.add_parser("transcribe", help="Create a multilingual transcript with word timestamps")
    transcribe.add_argument("--input", required=True)
    transcribe.add_argument("--output", required=True)
    transcribe.add_argument("--model", default="small", choices=["tiny", "base", "small", "medium"])
    transcribe.add_argument("--language", default="", help="Optional language code, e.g. en, uk, pl; leave blank for auto-detection")
    transcribe.set_defaults(func=command_transcribe)

    approve = sub.add_parser("approve", help="Store explicit approval for the exact subtitle file")
    approve.add_argument("--source", required=True)
    approve.add_argument("--subtitles")
    approve.add_argument("--approval", default="job/subtitle-approval.json")
    approve.add_argument("--no-subtitles", action="store_true")
    approve.add_argument("--confirm-user-approval", action="store_true")
    approve.set_defaults(func=command_approve)

    render = sub.add_parser("render", help="Render approved edit plan to vertical MP4")
    render.add_argument("--input", required=True)
    render.add_argument("--plan", required=True)
    render.add_argument("--subtitles")
    render.add_argument("--approval", default="job/subtitle-approval.json")
    render.add_argument("--output", required=True)
    render.add_argument("--config")
    render.set_defaults(func=command_render)

    validate = sub.add_parser("validate", help="Validate final MP4 streams and format")
    validate.add_argument("--input", required=True)
    validate.add_argument("--output")
    validate.set_defaults(func=command_validate)

    smart = sub.add_parser("smart-cut", help="Smart Cut & Best Take analysis: repeated takes, failed starts, long pauses")
    smart.add_argument("--input", required=True)
    smart.add_argument("--transcript", required=True, help="transcript.json from the transcribe command")
    smart.add_argument("--output", default="job/smart-cut.json")
    smart.add_argument("--report", default="job/smart-cut-report.md")
    smart.add_argument("--noise-db", default="-38", help="Silence threshold in dBFS, or 'auto' to estimate from the noise floor")
    smart.add_argument("--min-silence", type=float, help="Shortest pause that may be shortened (default 0.6s)")
    smart.add_argument("--room-tone", type=float, help="Audio kept after/before each word at a cut (default 0.15s)")
    smart.add_argument("--phrase-gap", type=float, help="Word gap that splits phrases for take detection (default 0.3s)")
    smart.add_argument("--lead-in", type=float, help="Silence kept before the first word (default 0.25s)")
    smart.add_argument("--tail", type=float, help="Silence kept after the last word (default 0.5s)")
    smart.add_argument("--no-audio-analysis", action="store_true", help="Skip FFmpeg silence/level analysis (pause cuts become NEEDS REVIEW)")
    smart.set_defaults(func=command_smart_cut)

    apply_cuts = sub.add_parser("apply-cuts", help="Turn user-approved Smart Cut decisions into edit-plan cuts")
    apply_cuts.add_argument("--input", required=True)
    apply_cuts.add_argument("--decisions", default="job/smart-cut.json")
    apply_cuts.add_argument("--plan-in", help="Existing edit plan to keep zooms/titles/SFX from")
    apply_cuts.add_argument("--plan-out", default="job/edit-plan.json")
    apply_cuts.add_argument("--kept-transcript", default="job/kept-transcript.json")
    apply_cuts.add_argument("--report", default="job/smart-cut-final.md")
    apply_cuts.add_argument("--confirm-user-approval", action="store_true")
    apply_cuts.set_defaults(func=command_apply_cuts)

    continuity = sub.add_parser("continuity-check", help="Frame pairs and room-tone levels at every planned cut, plus take frames")
    continuity.add_argument("--input", required=True)
    continuity.add_argument("--decisions", default="job/smart-cut.json")
    continuity.add_argument("--frames-dir", default="job/continuity")
    continuity.add_argument("--output", default="job/continuity.json")
    continuity.set_defaults(func=command_continuity_check)
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.func(args)
        return 0
    except ToolkitError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
