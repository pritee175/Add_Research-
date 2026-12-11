import json
import tempfile
import unittest
from pathlib import Path
from research_validation.holdout import validate,evaluate

class HoldoutGates(unittest.TestCase):
    def test_absent_human_bundle_fails_without_output(self):
        with tempfile.TemporaryDirectory() as t:
            out=Path(t)/'output'
            with self.assertRaises(FileNotFoundError):evaluate(t,'missing_predictions.json',out)
            self.assertFalse(out.exists())

    def test_blank_attestations_rejected(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t)/'freeze.json').write_text(json.dumps({'human_labels_complete':False}))
            with self.assertRaisesRegex(ValueError,'Missing human evidence'):validate(t)

    def test_incomplete_template_not_a_valid_freeze(self):
        from research_validation.data import ROOT
        with tempfile.TemporaryDirectory() as t:
            source=ROOT/'research_audit/holdout_preparation/freeze.json.example'
            (Path(t)/'freeze.json').write_bytes(source.read_bytes())
            with self.assertRaises(ValueError):validate(t)
