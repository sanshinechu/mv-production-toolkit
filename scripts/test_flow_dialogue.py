"""Flow 原聲接軌：用不同頻率代替台詞，實測選段、時間位置、靜音與音樂閃避。"""
import array
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import make_mv

ROOT = Path(__file__).resolve().parent.parent


class FlowDialogueTests(unittest.TestCase):
    def test_rejects_invalid_ranges_and_missing_cuts(self):
        board = [("cut01", "zoom_in", "fade", "fade", 3)]
        for item in ({"cut": "cut09", "in": 0, "out": 1},
                     {"cut": "cut01", "in": -1, "out": 1},
                     {"cut": "cut01", "in": 0, "out": 4},
                     {"cut": "cut01", "in": 0, "out": float("nan")}):
            with self.subTest(item=item), self.assertRaises(ValueError):
                make_mv.expand_flow_dialogue({"flow_dialogue": [item]}, ROOT, board)

    def test_rejects_missing_audio_and_overlapping_ranges(self):
        board = [("cut01", "zoom_in", "fade", "fade", 3)]
        item = {"cut": "cut01", "in": 0.5, "out": 1.5}
        with patch.object(make_mv, "find_video", return_value=ROOT / "cut01.mp4"), \
             patch.object(make_mv, "probe_duration", return_value=3), \
             patch.object(make_mv, "run_ff", return_value=subprocess.CompletedProcess([], 0, stdout="")):
            with self.assertRaisesRegex(ValueError, "沒有音軌"):
                make_mv.expand_flow_dialogue({"flow_dialogue": [item]}, ROOT, board)
        with patch.object(make_mv, "find_video", return_value=ROOT / "cut01.mp4"), \
             patch.object(make_mv, "probe_duration", return_value=3), \
             patch.object(make_mv, "run_ff", return_value=subprocess.CompletedProcess([], 0, stdout="1")):
            with self.assertRaisesRegex(ValueError, "重疊"):
                make_mv.expand_flow_dialogue({"flow_dialogue": [item, item]}, ROOT, board)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "需要 FFmpeg")
    def test_real_render_keeps_only_selected_audio_in_sync(self):
        def run(args):
            result = subprocess.run(args, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stdout.decode("utf-8", "replace")[-2000:] + result.stderr.decode("utf-8", "replace")[-2000:])
            return result

        with tempfile.TemporaryDirectory(prefix="flow_dialogue_", dir=ROOT) as folder:
            work = Path(folder)
            videos = work / "videos"
            shots = work / "shots"
            videos.mkdir()
            shots.mkdir()
            # 有尾幀時也不能自動變速：兩支原片 4 秒、分鏡各 3 秒。
            (shots / "cut02_last.png").touch()
            for cut, freq in (("cut01", 440), ("cut02", 880)):
                run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=navy:s=320x180:r=24",
                     "-f", "lavfi", "-i", f"sine=frequency={freq}:sample_rate=48000",
                     *(["-af", "volume='between(t,0.4,1.3)':eval=frame"] if cut == "cut02" else []),
                     "-t", "4", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(videos / f"{cut}_test.mp4")])
            run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "sine=frequency=220:sample_rate=48000", "-t", "6", str(work / "music.wav")])
            board = work / "storyboard.md"
            board.write_text("| Cut | 秒數 | 動畫 | 進/出轉場 |\n|---|---|---|---|\n"
                             "| cut01 | 3 | zoom_in | fade/fade |\n| cut02 | 3 | zoom_in | fade/fade |\n", encoding="utf-8")
            cues = work / "audio_cues.json"
            cues.write_text(json.dumps({"flow_dialogue": [{"cut": "cut02", "in": 0.5, "out": 1.2, "text": "測試"}]}), encoding="utf-8")
            (work / "dialog.srt").write_text("1\n00:00:03,500 --> 00:00:04,300\n測試對白\n", encoding="utf-8")
            (work / "lyrics.srt").write_text("1\n00:00:03,600 --> 00:00:03,900\n重疊歌詞\n", encoding="utf-8")
            command = [sys.executable, str(ROOT / "scripts" / "make_mv.py"), "--videos", str(videos),
                       "--shots", str(shots), "--storyboard", str(board), "--size", "320x180", "--music", str(work / "music.wav"),
                       "--audio-cues", str(cues), "--sub-dialog", str(work / "dialog.srt"),
                       "--sub-lyrics", str(work / "lyrics.srt"), "--out", str(work / "out.mp4")]
            result = run(command)
            self.assertIn("Flow 對白鏡".encode(), result.stdout)
            self.assertIn("與口白重疊拿掉 1 條".encode(), result.stdout)
            pcm = run(["ffmpeg", "-v", "error", "-i", str(work / "out.mp4"), "-f", "f32le", "-ac", "1", "-ar", "48000", "pipe:1"]).stdout
            values = array.array("f", pcm)

            def amplitude(at, freq):
                chunk = values[round(at * 48000):round((at + 0.1) * 48000)]
                real = sum(v * math.cos(2 * math.pi * freq * i / 48000) for i, v in enumerate(chunk))
                imag = sum(v * math.sin(2 * math.pi * freq * i / 48000) for i, v in enumerate(chunk))
                return 2 * math.hypot(real, imag) / len(chunk)

            self.assertGreater(amplitude(3.7, 880), 0.02)  # 對白在正確位置
            self.assertLess(amplitude(3.1, 880), 0.001)    # in 之前沒有原聲
            self.assertLess(amplitude(4.5, 880), 0.001)    # out 之後沒有原聲
            self.assertLess(amplitude(1.5, 440), 0.001)    # 未指定鏡頭原聲全丟
            ratio = amplitude(3.7, 220) / amplitude(1.5, 220)
            self.assertGreater(ratio, 0.16)
            self.assertLess(ratio, 0.28)                 # 音樂確實降到約 22%
            rejected = subprocess.run(command + ["--fit", "cut02"], capture_output=True)
            self.assertNotEqual(rejected.returncode, 0)
            self.assertIn("不可放進".encode(), rejected.stderr)


if __name__ == "__main__":
    unittest.main()
