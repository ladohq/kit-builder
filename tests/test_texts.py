"""Tests of what kit-builder shows the human at a gate: plain artifacts, no codes.

A gate of `create` and `improve` shows the human its `ask` and the artifacts it `reads`,
so it reads only the plain ones (`outline`, `release-summary`), never the agents'
blueprint, plan or report; the gates' `ask` and the templates of the plain artifacts have
no finding or requirement codes (F5.3, R6).
Run: uv run --with pyyaml python -m unittest discover -s tests -v
"""

import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
PLAIN = {"outline", "release-summary"}
CODE = re.compile(r"\b[FR]\d+(\.\d+)?\b")
TEMPLATES = [
    ROOT / "skills" / "kit-interview" / "outline-template.md",
    ROOT / "skills" / "kit-rubric" / "release-summary-template.md",
]


def gates(flow):
    states = yaml.safe_load((ROOT / "flows" / f"{flow}.yaml").read_text())["states"]
    return {name: state for name, state in states.items() if "gate" in state}


class GateTest(unittest.TestCase):
    def test_gates_read_only_plain_artifacts(self):
        for flow in ("create", "improve"):
            for name, gate in gates(flow).items():
                with self.subTest(flow=flow, gate=name):
                    self.assertTrue(gate.get("reads"))
                    self.assertLessEqual(set(gate["reads"]), PLAIN)

    def test_gate_ask_has_no_codes(self):
        for flow in ("create", "improve"):
            for name, gate in gates(flow).items():
                with self.subTest(flow=flow, gate=name):
                    self.assertIsNone(CODE.search(gate["ask"]))

    def test_plain_artifacts_are_produced(self):
        for flow in ("create", "improve"):
            states = yaml.safe_load((ROOT / "flows" / f"{flow}.yaml").read_text())["states"]
            produced = {a for s in states.values() for a in s.get("produces", [])}
            with self.subTest(flow=flow):
                self.assertLessEqual(PLAIN, produced)


class TemplateTest(unittest.TestCase):
    def test_templates_have_no_codes(self):
        for path in TEMPLATES:
            with self.subTest(template=path.name):
                self.assertIsNone(CODE.search(path.read_text()))


    def test_release_summary_is_honest_about_later_rounds(self):
        text = TEMPLATES[1].read_text()
        self.assertIn("only serious problems were looked", " ".join(text.split()))
        self.assertIn("smaller things are in the kit's backlog", text)


if __name__ == "__main__":
    unittest.main()
