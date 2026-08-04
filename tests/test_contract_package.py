"""Offline integrity tests for the standalone ConditionProof contract package."""

from __future__ import annotations

import hashlib
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "contracts" / "conditionproof_report_bradbury.py"
EVIDENCE = ROOT / "docs" / "BRADBURY_TEXT_REPORT_FINALITY_EVIDENCE.md"
DOCUMENTS = (
    ROOT / "docs" / "README.md",
    ROOT / "docs" / "API_REFERENCE.md",
    ROOT / "docs" / "ARCHITECTURE.md",
    ROOT / "docs" / "INTEGRATION_GUIDE.md",
    ROOT / "docs" / "SECURITY_AND_LIMITS.md",
    ROOT / "docs" / "STUDIO_DEPLOYMENT.md",
)

def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

class ConditionProofPackageTests(unittest.TestCase):
    def test_professional_documentation_set_is_present(self) -> None:
        for document in DOCUMENTS:
            self.assertTrue(document.is_file(), document)

        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for required in ("docs/API_REFERENCE.md", "docs/INTEGRATION_GUIDE.md", "docs/SECURITY_AND_LIMITS.md"):
            self.assertIn(required, readme)

    def test_contract_has_consensus_and_input_boundaries(self) -> None:
        source = CONTRACT.read_text(encoding="utf-8")
        for required in ("gl.nondet.web.get", "hashlib.sha256", "gl.nondet.exec_prompt", "gl.vm.run_nondet_unsafe", "Baseline report URL must use HTTPS", "Evidence report URL must use HTTPS", "MAX_REPORT_BYTES = 32_000", "MODEL_RESULT_INCONSISTENT_DAMAGE"):
            self.assertIn(required, source)

    def test_deployed_source_and_fixture_hashes_are_documented(self) -> None:
        evidence = EVIDENCE.read_text(encoding="utf-8")
        expected = {
            CONTRACT: "2a45d10e7cd3d2eedc67245171a026eea6f597e67b993b03871d8ef24032bbcf",
            ROOT / "fixtures/reports/baseline_clean.txt": "ea626ab87bbbdf0b8f2bbd5221bcdbdeaab50422262a1bd0882ff04a3e41a479",
            ROOT / "fixtures/reports/evidence_no_material_change.txt": "cde71d7da82c19d65a82e77930145381d1883059b7b02d20cab5608e40aa0489",
            ROOT / "fixtures/reports/evidence_damage_crack.txt": "3b113be54e17809db171334153dd2b890ded24d2949c9fe5e5f081198176df6e",
        }
        for path, expected_digest in expected.items():
            self.assertEqual(digest(path), expected_digest)
            self.assertIn(expected_digest, evidence)

    def test_finalized_bradbury_records_are_present(self) -> None:
        evidence = EVIDENCE.read_text(encoding="utf-8")
        for value in ("0x6C7F5F77FE481232877bcC14A98F75E02bC8D564", "0xa4c7302e547bd5758cc6b5de30cfe16948c77dc6df1f2a7b820b8077d143895f", "0x1c757ab369be9e2514094a997bc90e4a6f77eb299c45ae60cad06eaf8142f141", "0x9f3ad68329c83a82e54885f9a937751f9c9643d64eb751b2cf370e8380c1a187", "NO_MATERIAL_CHANGE", "DAMAGE_DETECTED"):
            self.assertIn(value, evidence)
