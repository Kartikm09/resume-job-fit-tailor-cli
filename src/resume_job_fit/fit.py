from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Any


STOPWORDS = {"and", "the", "with", "for", "you", "your", "that", "this", "from", "will", "are", "our"}


@dataclass(frozen=True)
class FitReport:
    score: int
    matched_keywords: list[str]
    missing_keywords: list[str]
    evidence_bullets: list[str]
    proposal_angle: str

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__


def analyze_fit(profile: dict[str, Any], job: dict[str, Any]) -> FitReport:
    profile_text = " ".join(profile.get("skills", []) + profile.get("projects", []) + profile.get("experience", [])).lower()
    keywords = _keywords(job.get("description", "") + " " + " ".join(job.get("required_keywords", [])))
    matched = sorted([kw for kw in keywords if kw in profile_text])
    missing = sorted([kw for kw in keywords if kw not in profile_text])[:12]
    score = round(len(matched) / max(1, len(keywords)) * 100)
    bullets = _bullets(profile, matched)
    angle = _angle(matched, missing)
    return FitReport(score, matched, missing, bullets, angle)


def _keywords(text: str) -> set[str]:
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9.+#-]{2,}", text.lower())
    phrases = {"voice agent", "ai evaluation", "openclaw", "n8n", "make.com", "python", "video", "rubric", "red teaming", "data annotation", "workflow automation"}
    return {word for word in words if word not in STOPWORDS and len(word) > 3} | {phrase for phrase in phrases if phrase in text.lower()}


def _bullets(profile: dict[str, Any], matched: list[str]) -> list[str]:
    bullets = []
    for project in profile.get("projects", [])[:5]:
        lowered = project.lower()
        hits = [kw for kw in matched if kw in lowered][:3]
        if hits:
            bullets.append(f"Evidence: {project} | matched: {', '.join(hits)}")
    return bullets or ["Add evidence-backed bullets from real projects before applying."]


def _angle(matched: list[str], missing: list[str]) -> str:
    if {"openclaw", "python"} & set(matched):
        return "Lead with agent deployment and Python-supported automation proof."
    if "voice agent" in matched:
        return "Lead with voice-agent QA, intake automation, and call workflow evidence."
    if "video" in matched:
        return "Lead with video workflow evaluation and rubric-based QA."
    if missing:
        return f"Strong general fit, but gather evidence for: {', '.join(missing[:4])}."
    return "Strong fit. Keep the proposal concise and evidence-backed."
