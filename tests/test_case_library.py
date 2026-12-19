"""Run with python -X utf8 tests/test_case_library.py, no external packages."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1] / "fengshui-photo"
SCRIPT = SKILL / "scripts" / "case_library.py"
sys.path.insert(0, str(SCRIPT.parent))
import case_library as library


class ReadingNotes(unittest.TestCase):
    def test_commercial_evidence_and_guide_can_be_located(self):
        result = library.lookup_notes("收银 卸货", "yang", 1)
        self.assertEqual(result["status"], "ok")
        hit, = result["hits"]
        self.assertEqual(hit["matched_terms"], ["收银", "卸货"])
        records = json.loads((SKILL / hit["reference"]).read_text(encoding="utf-8"))["cases"]
        source = next(r for r in records if r["record_id"] == "COMV7-003")
        self.assertEqual(hit["record_id"], source["record_id"])
        self.assertEqual(hit["source_urls"], [source["canonical_url"]])
        for key in ("source_note", "actual_read_scope", "implementation_status", "outcome_status"):
            self.assertEqual(hit["evidence"][key], source[key])
        guide, = result["guides"]
        lines = (SKILL / guide["reference"]).read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[guide["line"] - 1].lstrip("# "), guide["heading"])
        self.assertIn(guide["heading"].split("：")[0], source["rule_ids"])

    def test_yin_sources_preserve_caveats_and_deduplicate_revisions(self):
        result = library.lookup_notes("平洋 水口", "yin", 100)
        self.assertEqual(result["warnings"], [])
        self.assertTrue(all(row["domain"] == "yin" for row in result["hits"] + result["guides"]))
        by_id = {h["record_id"]: h for h in result["hits"]}
        urls = [h["source_urls"][0] for h in result["hits"]]
        self.assertEqual(len(urls), len(set(urls)))
        book = by_id["YIN-BOOK-03"]["evidence"]
        self.assertTrue((SKILL / book["local_file"]).is_file())
        self.assertTrue(book["not_done"])
        self.assertTrue(any("YIN-R4" in p["applied_rule_ids"] for p in book["passages"]))
        self.assertEqual(by_id["YIN-S05"]["evidence"]["existing_record_id"], "ROUND2-004")
        self.assertEqual(library.lookup_notes("收银", "yin")["status"], "no_match")

    def test_metadata_and_failed_requests_are_not_readings(self):
        result = library.lookup_notes("阳宅三要 阳宅十书", "yang")
        hits = {h["record_id"]: h for h in result["hits"]}
        self.assertNotIn("YBK-META-006", hits)
        self.assertNotIn("YBK-FAIL-007", hits)
        self.assertEqual(len(hits["YBK-005"]["source_urls"]), 2)
        self.assertTrue(hits["YBK-005"]["evidence"]["limits"])

    def test_term_matching_and_guide_only_results(self):
        for term, expected in (("门主灶", "S03"), ("斜顶 净高", "EXV7-006"), ("ｃｏｍｖ７-００３", "COMV7-003")):
            self.assertEqual(library.lookup_notes(term)["hits"][0]["record_id"], expected)
        self.assertEqual(library.lookup_notes("read_scope")["status"], "no_match")
        result = library.lookup_notes("雪心赋", "yin")
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["hits"], [])
        self.assertEqual(result["guides"][0]["reference"], "references/book-source-checks.md")

    def test_missing_or_corrupt_files_are_reported_independently(self):
        with tempfile.TemporaryDirectory() as temp:
            refs = Path(temp)
            (refs / "book-reading-yin.json").write_text("{", encoding="utf-8")
            notes = json.loads((library.REFERENCES / "yin-sources.json").read_text(encoding="utf-8"))
            notes["sources"].append({"source_id": "incomplete"})
            (refs / "yin-sources.json").write_text(json.dumps(notes), encoding="utf-8")
            result = library.lookup_notes("人工出水口", "yin", references=refs)
            self.assertEqual(result["status"], "partial")
            self.assertEqual([h["record_id"] for h in result["hits"]], ["YIN-S05"])
            self.assertEqual(result["guides"], [])
            for name in ("book-reading-yin.json", "yin-sources.json", "yinzhai.md"):
                self.assertTrue(any(name in warning for warning in result["warnings"]))

    def test_cli_after_copy_and_from_another_working_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            installed = Path(temp) / "安装 目录" / "fengshui-photo"
            shutil.copytree(SKILL, installed)
            script = installed / "scripts" / SCRIPT.name
            command = [sys.executable, "-I", str(script), "lookup"]
            result = subprocess.run(command + ["--query", "收银 卸货", "--domain", "yang"],
                                    cwd=temp, check=True, capture_output=True)
            self.assertEqual(json.loads(result.stdout)["hits"][0]["record_id"], "COMV7-003")
            for args in ([], ["--query", " "], ["--query", "床", "--domain", "invalid"],
                         ["--query", "床", "--limit", "0"], ["--query", "床", "--limit", "bad"]):
                failure = subprocess.run(command + args, cwd=temp, capture_output=True)
                self.assertNotEqual(failure.returncode, 0)
                self.assertEqual(json.loads(failure.stderr)["status"], "invalid")
                self.assertEqual(failure.stdout, b"")

    def test_legacy_search_and_audit_are_separate(self):
        records, locations = library.load_records(library.DEFAULT_INPUT)
        audit = library.audit_records(records, locations=locations)
        self.assertEqual(audit["counts"]["qualified_fengshui_cases"], 37)
        hits = library.search_records(records, "沙发床 通道", limit=3)["hits"]
        self.assertIn("MORE-006", [h["record_id"] for h in hits])


if __name__ == "__main__":
    unittest.main()
