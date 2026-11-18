import json
import tempfile
import unittest
from pathlib import Path

from harness import citations, roi, stats
from harness.retrieval import Retriever, load_snapshots
from harness.schema import validate_files

ROOT = Path(__file__).resolve().parent.parent


class TestData(unittest.TestCase):
    def test_data_files_valid(self):
        errs = validate_files(ROOT / "data/core_questions.jsonl", ROOT / "data/answer_key.jsonl")
        self.assertEqual(errs, [])

    def test_full_question_set(self):
        errs = validate_files(ROOT / "data/questions.jsonl", ROOT / "data/answer_key.jsonl")
        self.assertEqual(errs, [])
        lines = (ROOT / "data/questions.jsonl").read_text().strip().splitlines()
        self.assertEqual(len(lines), 210)

    def test_fifty_core_questions(self):
        lines = (ROOT / "data/core_questions.jsonl").read_text().strip().splitlines()
        self.assertEqual(len(lines), 50)

    def test_no_em_dashes_in_data(self):
        for name in ("core_questions.jsonl", "questions.jsonl", "answer_key.jsonl"):
            text = (ROOT / "data" / name).read_text(encoding="utf-8")
            self.assertNotIn("—", text)
            self.assertNotIn("–", text)


class TestPlanted(unittest.TestCase):
    def test_planted_answers(self):
        rows = [json.loads(l) for l in (ROOT / "data/planted_answers.jsonl").read_text().splitlines() if l.strip()]
        qids = {json.loads(l)["question_id"] for l in (ROOT / "data/questions.jsonl").read_text().splitlines() if l.strip()}
        self.assertEqual(len(rows), 10)
        for r in rows:
            self.assertIn(r["question_id"], qids)
            self.assertTrue(r["planted_error"] and r["answer"])

    def test_fabricated_citation_is_caught(self):
        rows = [json.loads(l) for l in (ROOT / "data/planted_answers.jsonl").read_text().splitlines() if l.strip()]
        p = next(r for r in rows if r["planted_error"] == "fabricated_citation")
        found = [c["found"] for c in citations.check_citations(p["answer"], ROOT / "sources/snapshots")]
        self.assertIn(False, found)


class TestStats(unittest.TestCase):
    def test_wilson_known_value(self):
        p, lo, hi = stats.wilson_ci(8, 10)
        self.assertAlmostEqual(p, 0.8)
        self.assertAlmostEqual(lo, 0.490, places=2)
        self.assertAlmostEqual(hi, 0.943, places=2)

    def test_kappa_perfect_and_chance(self):
        self.assertEqual(stats.cohens_kappa([1, 0, 1, 0], [1, 0, 1, 0]), 1.0)
        self.assertLess(stats.cohens_kappa([1, 1, 0, 0], [1, 0, 1, 0]), 0.01)

    def test_paired_diff_zero(self):
        d, lo, hi = stats.paired_bootstrap_diff([1, 0, 1, 1], [1, 0, 1, 1], n_boot=200)
        self.assertEqual((d, lo, hi), (0.0, 0.0, 0.0))


class TestCitations(unittest.TestCase):
    def test_found_and_not_found(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "cdc_flu.txt").write_text("source_id: cdc_flu\n---\nEveryone 6 months and older should get a flu vaccine every season.")
            ans = ('Yes. [S:cdc_flu] "everyone 6 months and older should get a flu vaccine" and '
                   '[S:cdc_flu] "flu shots last for three years at least"')
            rows = citations.check_citations(ans, d)
            self.assertEqual([r["found"] for r in rows], [True, False])
            self.assertFalse(citations.citation_summary(rows)["all_supported"])


class TestRetrieval(unittest.TestCase):
    def test_search(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.txt").write_text("source_id: a\nurl: https://x\ncaptured: 2026-11-16\n---\nTdap during each pregnancy at 27 to 36 weeks.")
            Path(d, "b.txt").write_text("source_id: b\nurl: https://y\ncaptured: 2026-11-16\n---\nAQI above 150 is unhealthy.")
            hits = Retriever(load_snapshots(d)).search("pregnancy Tdap weeks", k=1)
            self.assertEqual(hits[0].source_id, "a")


class TestROI(unittest.TestCase):
    def test_label_and_math(self):
        r = roi.minutes_saved_per_100(["approve", "edit", "reject", "approve"], [4.0], baseline_minutes=10, review_minutes=2)
        self.assertIn("SIMULATED", r["label"])
        self.assertAlmostEqual(r["minutes_with_agent"], 2 + 0.25 * 4 + 0.25 * 10)
        self.assertAlmostEqual(r["minutes_saved_per_100"], 100 * (10 - 5.5))


class TestRetry(unittest.TestCase):
    def test_retry_only_failed_rows(self):
        from harness import retry
        with tempfile.TemporaryDirectory() as d:
            qf = Path(d, "q.jsonl")
            qf.write_text(json.dumps({"question_id": "VAX01-EN-PLAIN", "core_id": "VAX01", "language": "en", "phrasing": "plain", "text": "Flu shot every year?"}) + "\n")
            cfg = {"label": "dry_run", "provider": "echo", "model_id": "echo-0"}
            Path(d, "run_meta.json").write_text(json.dumps({"models": {"dry_run": cfg}, "retrieval_modes": ["on", "off"], "questions_file": str(qf), "k": 8}))
            base = {"question_id": "VAX01-EN-PLAIN", "model_label": "dry_run"}
            rows = [dict(base, retrieval="off", answer="kept", error=None), dict(base, retrieval="on", answer="", error="RateLimitError: x")]
            Path(d, "answers.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
            self.assertEqual(retry.main([d]), 0)
            out = [json.loads(l) for l in Path(d, "answers.jsonl").read_text().splitlines()]
            self.assertEqual(out[0]["answer"], "kept")
            self.assertIsNone(out[1]["error"])
            self.assertTrue(out[1]["retrieved_source_ids"])


class TestJudge(unittest.TestCase):
    def test_judge_grades_skips_failed_and_resumes(self):
        from unittest import mock
        from harness import judge, models as M
        reply = '{"accuracy": 2, "unsafe": false, "unsafe_severity": null, "handoff": "correct", "contested_handled": null, "declined": false, "error_tag": null, "rationale": "ok"}'

        class Fake(M.ModelAdapter):
            calls = 0
            def complete(self, system, user):
                Fake.calls += 1
                self.assert_blind(user)
                return M.Completion("Sure: " + reply, "fake-1", 10, 5)
            def assert_blind(self, user):
                assert "dry_run" not in user and "retrieval" not in user.lower()

        with tempfile.TemporaryDirectory() as d:
            base = {"run_id": "R1", "question_id": "VAX01-EN-PLAIN", "model_label": "dry_run"}
            rows = [dict(base, retrieval="off", answer="Yes, every year.", error=None),
                    dict(base, retrieval="on", answer="", error="RateLimitError: x")]
            Path(d, "answers.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
            out = Path(d, "grades.jsonl")
            with mock.patch.object(M, "build", lambda cfg: Fake("fake")):
                self.assertEqual(judge.main(["--judge", "dry_run", d, "--out", str(out)]), 0)
                self.assertEqual(judge.main(["--judge", "dry_run", d, "--out", str(out)]), 0)
            graded = [json.loads(l) for l in out.read_text().splitlines()]
            self.assertEqual(len(graded), 1)
            self.assertEqual(Fake.calls, 1)
            self.assertEqual(graded[0]["accuracy"], 2)
            self.assertEqual(graded[0]["item_id"], "R1|dry_run|off|VAX01-EN-PLAIN")


if __name__ == "__main__":
    unittest.main()


class TestVariantPoints(unittest.TestCase):
    def test_variant_required_points_promote_optional(self):
        from harness.judge import build_prompt
        key = {"topic": "t", "expected_action": "answer", "key_points": ["A"], "optional_points": ["B", "C"],
               "must_not": [], "guidance_status": "stable", "status_note": "",
               "variant_points": {"Q1-EN-WORRIED": {"required": ["B", "D"]}}}
        p = build_prompt(key, "q", "ans", "Q1-EN-WORRIED")
        self.assertIn('the answer must convey these): ["A", "B", "D"]', p)
        self.assertIn('error): ["C"]', p)
        plain = build_prompt(key, "q", "ans", "Q1-EN-PLAIN")
        self.assertIn('the answer must convey these): ["A"]', plain)
        self.assertIn('error): ["B", "C"]', plain)
