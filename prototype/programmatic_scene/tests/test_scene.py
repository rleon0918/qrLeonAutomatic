import json, struct, sys, tempfile, unittest
from pathlib import Path
import xml.etree.ElementTree as ET
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scene import generate

class ProgrammaticSceneTests(unittest.TestCase):
    def test_generates_svg_png_frames_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "output"
            manifest = generate(out, frame_count=5)
            self.assertEqual(manifest["frame_count"], 5)
            self.assertTrue((out / "scene.svg").is_file())
            self.assertEqual(len(list((out / "frames").glob("frame_*.svg"))), 5)
            self.assertEqual(len(list((out / "frames").glob("frame_*.png"))), 5)
            root = ET.parse(out / "scene.svg").getroot()
            self.assertTrue(any(e.tag.endswith("animate") for e in root.iter()))
            first = ET.parse(out / "frames/frame_000.svg").getroot()
            last = ET.parse(out / "frames/frame_004.svg").getroot()
            self.assertEqual(next(e for e in first.iter() if e.tag.endswith("circle")).attrib["cx"], "50.00")
            self.assertEqual(next(e for e in last.iter() if e.tag.endswith("circle")).attrib["cx"], "750.00")
            png = (out / "frames/frame_000.png").read_bytes()
            self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n"))
            self.assertEqual(struct.unpack(">II", png[16:24]), (800, 450))
            saved = json.loads((out / "manifest.json").read_text())
            self.assertEqual(saved["frame_formats"], ["SVG", "PNG"])

    def test_rejects_less_than_two_frames(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate(Path(tmp), frame_count=1)

if __name__ == "__main__":
    unittest.main()
