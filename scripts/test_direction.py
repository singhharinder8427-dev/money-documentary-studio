"""Regression tests for the Studio planning command. No rendering required."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / ".claude/skills/documentary-animator"
sys.path.insert(0, str(SKILL))
from engine import direction as d


def land(c, t):
    pass


class TestDirection(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.script = {"lines": [{"id": i, "text": i} for i in ["a", "b", "c"]]}
        (self.folder / "script.json").write_text(json.dumps(self.script))
        self.path = self.folder / "direction.json"
        self.turns = d.draft(self.script, ["a", "c"])
        for turn in self.turns:
            for row in [turn, *turn["options"], *turn["shots"]]:
                for key in row:
                    if row[key] == "":
                        row[key] = key
            for i, option in enumerate(turn["options"]):
                option.update(object=f"object {i}", action=f"action {i}")
            turn["chosen"] = 1
            turn["shots"][0].update(function="land", frames=60, beats=[30])
        self.shots = [
            dict(draw=land, dur=2, beats=[1], action="action 0") for _ in self.turns
        ]

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SKILL / "make_video.py"), "beats", *args],
            cwd=self.folder,
            capture_output=True,
            text=True,
        )

    def test_workflow(self):
        self.assertEqual(self.cli("a", "c").returncode, 0)
        draft = self.path.read_bytes()
        self.assertEqual(len(json.loads(draft)[0]["lines"]), 2)
        self.assertNotEqual(self.cli().returncode, 0)
        self.assertEqual(draft, self.path.read_bytes())
        self.path.write_text(json.dumps(self.turns))
        old = self.folder / "beats.md"
        old.write_text("manual")
        self.assertEqual(self.cli().returncode, 0)
        self.assertEqual(old.read_text(), "manual")
        self.assertIn("[60, 120)", (self.folder / "astra-beats.md").read_text())
        d.check(self.folder, self.script, self.shots, 30)

    def test_missing_and_stale(self):
        with self.assertRaises(ValueError):
            d.check(self.folder, self.script, self.shots, 30)
        self.path.write_text(json.dumps(self.turns))
        self.script["lines"][0]["text"] = "changed"
        with self.assertRaises(ValueError):
            d.check(self.folder, self.script, self.shots, 30)

    def test_idea_variation(self):
        self.turns[0]["options"][0]["action"] = "action 1"
        with self.assertRaises(ValueError):
            d.validate(self.script, self.turns)

    def test_implementation(self):
        self.path.write_text(json.dumps(self.turns))
        for change in [
            dict(action="other"),
            dict(draw=print),
            dict(dur=1),
            dict(beats=[]),
        ]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                d.check(
                    self.folder,
                    self.script,
                    [self.shots[0], dict(self.shots[1], **change)],
                    30,
                )

    def test_legacy(self):
        self.assertTrue((d.ROOT / "videos/ponzi-full/shots.py").exists())
        d.check(d.ROOT / "videos/ponzi-full", self.script, self.shots, 30)


if __name__ == "__main__":
    unittest.main()
