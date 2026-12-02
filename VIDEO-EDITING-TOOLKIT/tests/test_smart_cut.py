import importlib.util
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("smart_cut", SCRIPTS / "smart_cut.py")
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)


def seq(text, start, step=0.3, prob=0.95):
    words, t = [], start
    for token in text.split():
        words.append({"start": round(t, 3), "end": round(t + step - 0.05, 3), "text": token, "probability": prob})
        t += step
    return {"start": words[0]["start"], "end": words[-1]["end"], "text": text, "words": words}


def silences_between(segments, duration):
    out, cursor = [], 0.0
    for seg in segments:
        if seg["start"] - cursor > 0.05:
            out.append({"start": round(cursor + 0.02, 3), "end": round(seg["start"] - 0.02, 3)})
        cursor = seg["end"]
    if duration - cursor > 0.05:
        out.append({"start": round(cursor + 0.02, 3), "end": duration})
    return out


def analyse(segments, duration, **kwargs):
    return sc.build_analysis({"segments": segments}, duration, silences_between(segments, duration),
                             silence_ran=True, source_file="synthetic.mp4", **kwargs)


class FailedTakeTests(unittest.TestCase):
    def setUp(self):
        self.segments = [
            seq("So today I want to", 0.5),
            seq("wait, no.", 2.3),
            seq("So today I want to talk about vocabulary.", 4.0),
            seq("It matters a lot.", 8.0),
        ]
        self.analysis = analyse(self.segments, 10.0)

    def test_failed_start_detected_and_complete_take_selected(self):
        groups = self.analysis["take_groups"]
        self.assertEqual(len(groups), 1)
        group = groups[0]
        self.assertEqual(group["selected_take"], 2)
        self.assertEqual(group["status"], sc.AUTO)
        failed, best = group["attempts"]
        self.assertLess(failed["prescore"], best["prescore"])
        self.assertEqual(failed["status"], sc.REJECTED)
        self.assertTrue(failed["chatter_phrase_ids"], "'wait, no' should be attached as restart chatter")

    def test_failed_take_removed_with_room_tone_kept(self):
        cuts = self.analysis["proposed_cuts"]
        first = cuts[0]
        self.assertEqual(first["action"], "REMOVE")
        self.assertEqual(first["start"], 0.0)
        # The lead-in before the selected take's first word is preserved.
        self.assertAlmostEqual(first["end"], 4.0 - sc.DEFAULT_PARAMS["lead_in"], places=3)

    def test_kept_words_never_cut(self):
        kept = sc.kept_phrases(self.analysis)
        self.assertEqual([p["text"] for p in kept],
                         ["So today I want to talk about vocabulary.", "It matters a lot."])
        for cut in self.analysis["proposed_cuts"]:
            for phrase in kept:
                self.assertFalse(cut["start"] < phrase["end"] and cut["end"] > phrase["start"])

    def test_long_pause_shortened_not_removed(self):
        pause = next(c for c in self.analysis["proposed_cuts"] if c["kind"] == "silence")
        before = 4.0 + 7 * 0.3 + 0.25  # end of "vocabulary."
        remaining = (pause["start"] - before) + (8.0 - pause["end"])
        self.assertGreaterEqual(remaining, 2 * sc.DEFAULT_PARAMS["room_tone"] - 1e-6)
        self.assertEqual(pause["action"], "SHORTEN")

    def test_switching_selected_take_recomputes_cuts(self):
        self.analysis["take_groups"][0]["selected_take"] = 1
        cuts = sc.plan_cuts(self.analysis)
        kept_text = [p["text"] for p in sc.kept_phrases(self.analysis)]
        self.assertIn("So today I want to", kept_text)
        self.assertNotIn("So today I want to talk about vocabulary.", kept_text)
        self.assertTrue(any(c["kind"] == "failed_take" for c in cuts))


class HumanReviewTests(unittest.TestCase):
    def test_two_similar_complete_takes_need_review(self):
        segments = [
            seq("Grammar is a tool for clear thinking.", 0.5),
            seq("Grammar is a tool for clearer thinking.", 4.0),
        ]
        analysis = analyse(segments, 7.0)
        group = analysis["take_groups"][0]
        self.assertEqual(group["status"], sc.REVIEW)
        problems = sc.unresolved_items(analysis, analysis["proposed_cuts"])
        self.assertTrue(problems)
        # After the user decides, the group is resolved and apply is allowed.
        group["status"] = sc.USER
        group["selected_take"] = 1
        cuts = sc.plan_cuts(analysis)
        self.assertEqual(sc.unresolved_items(analysis, cuts), [])

    def test_first_take_not_preferred_by_position(self):
        segments = [
            seq("Learn ten words every single day.", 0.5, prob=0.95),
            seq("Learn ten um words every uh single", 4.0, prob=0.7),
        ]
        group = analyse(segments, 8.0)["take_groups"][0]
        self.assertEqual(group["selected_take"], 1)

    def test_unverified_silence_needs_review(self):
        segments = [seq("First sentence here.", 0.5), seq("Second sentence here.", 3.5)]
        analysis = sc.build_analysis({"segments": segments}, 5.0, [], silence_ran=False)
        silence = next(c for c in analysis["proposed_cuts"] if c["kind"] == "silence")
        self.assertEqual(silence["status"], sc.REVIEW)
        analysis["overrides"][silence["id"]] = "KEEP"
        self.assertNotIn(silence["id"], [c["id"] for c in sc.plan_cuts(analysis)])

    def test_non_silent_gap_is_kept(self):
        segments = [seq("First sentence here.", 0.5), seq("Second sentence here.", 3.5)]
        # Gap 1.45–3.5 contains sound (e.g. laughter) — detector found no silence there.
        analysis = sc.build_analysis({"segments": segments}, 4.6, [], silence_ran=True)
        self.assertFalse([c for c in analysis["proposed_cuts"] if c["kind"] == "silence"])


class PauseRuleTests(unittest.TestCase):
    def test_short_natural_pause_preserved(self):
        segments = [seq("One idea.", 0.2), seq("Another idea.", 1.2)]  # 0.45 s pause
        analysis = analyse(segments, 1.9)
        self.assertFalse([c for c in analysis["proposed_cuts"] if c["kind"] == "silence"])

    def test_distant_callback_is_not_a_retake(self):
        segments = [
            seq("Practice makes progress.", 0.5),
            seq("Read every day and write a short note.", 2.0),
            seq("Then speak with a partner for ten minutes.", 5.0),
            seq("Practice makes progress.", 8.5),
        ]
        self.assertEqual(analyse(segments, 10.0)["take_groups"], [])

    def test_standalone_filler_removed(self):
        segments = [seq("Hello there.", 0.2), seq("um", 1.4), seq("Welcome back.", 2.2)]
        analysis = analyse(segments, 3.0)
        self.assertEqual(analysis["chatter"][0]["status"], sc.AUTO)
        self.assertEqual([p["text"] for p in sc.kept_phrases(analysis)], ["Hello there.", "Welcome back."])

    def test_ukrainian_restart_marker(self):
        segments = [
            seq("Сьогодні ми поговоримо", 0.3),
            seq("ще раз", 1.8),
            seq("Сьогодні ми поговоримо про часи.", 3.0),
        ]
        analysis = analyse(segments, 5.0)
        self.assertEqual(len(analysis["take_groups"]), 1)
        self.assertEqual(analysis["take_groups"][0]["selected_take"], 2)

    def test_report_contains_required_sections(self):
        analysis = analyse([seq("So today I want to", 0.5), seq("So today I want to talk.", 2.5)], 4.0)
        report = sc.render_report(analysis, analysis["proposed_cuts"], final=True)
        for heading in ("Editing Decision Log", "Take Comparison Report", "Human Review List", "Final Statistics"):
            self.assertIn(heading, report)


if __name__ == "__main__":
    unittest.main()
