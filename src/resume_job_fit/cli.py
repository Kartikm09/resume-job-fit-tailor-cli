from __future__ import annotations

import argparse
import json
from pathlib import Path

from .fit import analyze_fit


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyze resume/job fit.")
    parser.add_argument("command", choices=["analyze"])
    parser.add_argument("profile", type=Path)
    parser.add_argument("job", type=Path)
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args(argv)
    report = analyze_fit(json.loads(args.profile.read_text(encoding="utf-8")), json.loads(args.job.read_text(encoding="utf-8")))
    if args.format == "json":
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print(f"Resume Job Fit Tailor CLI\nScore: {report.score}/100\nMatched: {', '.join(report.matched_keywords[:12])}\nMissing: {', '.join(report.missing_keywords[:12])}\nAngle: {report.proposal_angle}")
        for bullet in report.evidence_bullets:
            print(f"- {bullet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
