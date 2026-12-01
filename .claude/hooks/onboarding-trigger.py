#!/usr/bin/env python3
"""Inject first-run onboarding instructions for a standalone greeting.

Read-only: checks only the submitted prompt and local onboarding status.
No network calls, telemetry, writes, or external account access.
"""
from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from pathlib import Path

GREETINGS = {
    "привіт", "привет", "вітаю", "hello", "hi", "hey",
    "доброго ранку", "добрий ранок", "добрий день", "доброго дня",
    "добрий вечір", "good morning", "good afternoon", "good evening",
}

CONTEXT = (
    "[AI LAB — FIRST-RUN ONBOARDING]\n"
    "The user sent a standalone greeting. This installation has no completed onboarding status.\n"
    "Invoke the project-local /onboarding Skill now and follow its complete welcome message exactly. "
    "Do not replace the welcome with a short generic greeting. Do not ask the user to type /onboarding.\n"
    "Begin in Ukrainian unless the user has clearly chosen another language. After the full welcome, "
    "ask only the first onboarding question, in the wording provided by the Skill.\n"
    "Read .user-profile/onboarding-status.json if it exists and resume from its saved step. "
    "Never inspect, mention, or ask about 02-INSTAGRAM-AGENT/voice.md or its author; if a stale local copy exists, ignore it. "
    "Use only .user-profile/ for this person’s profile. "
    "Do not overwrite existing profile files. Do not mark onboarding complete until the user "
    "explicitly approves the generated profile.\n"
)


def normalize_greeting(value: str) -> str:
    value = unicodedata.normalize("NFKC", value).casefold().strip()
    value = re.sub(r"[^\w\s]", " ", value, flags=re.UNICODE)
    return " ".join(value.split())


def resolve_project_root(payload: dict) -> Path:
    raw_root = os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd")
    if not isinstance(raw_root, str) or not raw_root.strip():
        return Path.cwd().resolve()
    return Path(raw_root).expanduser().resolve()


def onboarding_completed(root: Path) -> bool:
    status_file = root / ".user-profile" / "onboarding-status.json"
    if not status_file.is_file():
        return False
    try:
        data = json.loads(status_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return isinstance(data, dict) and data.get("status") == "completed"


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        return 0
    if not isinstance(payload, dict):
        return 0
    prompt = payload.get("prompt")
    if not isinstance(prompt, str) or normalize_greeting(prompt) not in GREETINGS:
        return 0
    try:
        root = resolve_project_root(payload)
    except (OSError, RuntimeError):
        return 0
    if onboarding_completed(root):
        return 0
    output = {
        "hookSpecificOutput": {
            "hookEventName": "UserPromptSubmit",
            "additionalContext": CONTEXT,
        }
    }
    sys.stdout.write(json.dumps(output, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
