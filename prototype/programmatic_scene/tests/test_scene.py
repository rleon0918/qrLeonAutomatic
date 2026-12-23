import json
from pathlib import Path
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scene import generate


class ProgrammaticSceneTests(unittest.TestCase):
    def test_generates_scene_frames_and_manifest(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory) / "output"
            manifest = generate(output_dir, frame_count=5)

            self.assertEqual(manifest["frame_count"], 5)
            self.assertTrue((output_dir / "scene.svg").is_file())
            self.assertTrue((output_dir / "manifest.json").is_file())
            self.assertEqual(len(list((output_dir / "frames").glob("frame_*.svg"))), 5)

            scene_root = ET.parse(output_dir / "scene.svg").getroot()
            self.assertTrue(scene_root.tag.endswith("svg"))
            self.assertTrue(
                any(element.tag.endswith("animate") for element in scene_root.iter())
            )

            first_root = ET.parse(output_dir / "frames/frame_000.svg").getroot()
            last_root = ET.parse(output_dir / "frames/frame_004.svg").getroot()
            first_circle = next(e for e in first_root.iter() if e.tag.endswith("circle"))
            last_circle = next(e for e in last_root.iter() if e.tag.endswith("circle"))
            self.assertEqual(first_circle.attrib["cx"], "50.00")
            self.assertEqual(last_circle.attrib["cx"], "750.00")

            saved = json.loads((output_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["prototype"], manifest["prototype"])

    def test_rejects_less_than_two_frames(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            with self.assertRaises(ValueError):
                generate(Path(temporary_directory), frame_count=1)


if __name__ == "__main__":
    unittest.main()
