import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "video_toolkit.py"
spec = importlib.util.spec_from_file_location("video_toolkit", SCRIPT)
vt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vt)


class TimelineTests(unittest.TestCase):
    def test_removed_intervals_create_kept_segments(self):
        kept = vt.remove_intervals(20.0, [{"start": 5.0, "end": 7.0}, {"start": 12.0, "end": 13.0}])
        self.assertEqual(kept, [(0.0, 5.0), (7.0, 12.0), (13.0, 20.0)])

    def test_subtitle_time_shifts_after_cut(self):
        self.assertEqual(vt.map_time_to_output(10.0, [{"start": 3.0, "end": 5.0}]), 8.0)

    def test_subtitle_intersecting_cut_fails(self):
        data = {"segments": [{"start": 4.0, "end": 6.0, "text": "spoken words"}]}
        with self.assertRaises(vt.ToolkitError):
            vt.map_subtitles(data, [{"start": 5.0, "end": 5.5}])

    def test_zoom_timeline_splits_kept_segments(self):
        result = vt.make_timeline(10.0, [], [{"start": 3.0, "end": 6.0, "zoom": 1.1}])
        self.assertEqual(len(result), 3)
        self.assertEqual([x["zoom"] for x in result], [1.0, 1.1, 1.0])


class SubtitleTests(unittest.TestCase):
    def test_ass_contains_gold_and_script_styles(self):
        data = {
            "version": 1,
            "language": "en",
            "segments": [{"start": 0.5, "end": 2.5, "parts": [
                {"text": "Hello ", "style": "normal"},
                {"text": "world", "style": "gold"},
                {"text": " softly", "style": "script"}
            ]}]
        }
        vt.validate_subtitle_data(data)
        ass = vt.subtitle_ass(data, {"subtitles": {}}, [])
        self.assertIn("Style: Gold,", ass)
        self.assertIn("Style: Script,", ass)
        self.assertIn("\\rGold", ass)
        self.assertIn("\\rScript", ass)

    def test_bad_segment_order_rejected(self):
        data = {"version": 1, "segments": [
            {"start": 2, "end": 3, "text": "later"},
            {"start": 1, "end": 1.5, "text": "earlier"}
        ]}
        with self.assertRaises(vt.ToolkitError):
            vt.validate_subtitle_data(data)


if __name__ == "__main__":
    unittest.main()
