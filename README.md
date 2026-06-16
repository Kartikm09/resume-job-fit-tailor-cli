# Resume Job Fit Tailor CLI

ATS-style job-fit analyzer for tailoring resumes and Upwork proposals without inventing experience.

The CLI compares a profile evidence file against a job description and returns:

- Keyword coverage
- Evidence-backed strengths
- Missing or weak areas
- Suggested resume bullets
- Proposal angle

## Quick Start

```bash
PYTHONPATH=src python3 -m resume_job_fit.cli analyze examples/profile.json examples/job.json
```

Run tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests
```

## Portfolio Signal

This project demonstrates resume tailoring, job-description analysis, proposal positioning, evidence mapping, and public-safe career automation.
