import json
import unittest
from pathlib import Path

from resume_job_fit.fit import analyze_fit


ROOT = Path(__file__).resolve().parents[1]


class ResumeFitTests(unittest.TestCase):
    def test_example_scores_well(self):
        profile = json.loads((ROOT / "examples" / "profile.json").read_text())
        job = json.loads((ROOT / "examples" / "job.json").read_text())
        report = analyze_fit(profile, job)
        self.assertGreater(report.score, 40)
        self.assertIn("openclaw", report.matched_keywords)

    def test_missing_keywords_are_reported(self):
        report = analyze_fit({"skills": [], "projects": [], "experience": []}, {"description": "Need OpenClaw and Python"})
        self.assertIn("openclaw", report.missing_keywords)


if __name__ == "__main__":
    unittest.main()
