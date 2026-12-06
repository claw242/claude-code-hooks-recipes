#!/usr/bin/env python3
"""prompt_secret_check.py - UserPromptSubmit hook: stop a prompt that contains an obvious secret.

Prints {"decision": "block", "reason": ...} and exits 0. The secret is never echoed back.
Made with the help of AI by Loupe & Lettres. Python 3 standard library only. MIT licence.
"""
import json
import re
import sys

SHAPES = (
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"\bAKIA[0-9A-Z]{16}\b",
    r"\bsk-[A-Za-z0-9_-]{20,}",
    r"\bghp_[A-Za-z0-9]{30,}",
)


def main():
    try:
        payload = json.load(sys.stdin)
    except ValueError:
        return 0
    prompt = payload.get("prompt") or ""
    if any(re.search(shape, prompt) for shape in SHAPES):
        print(json.dumps({"decision": "block", "reason": "The prompt looks like it contains a secret (key or token). Remove it and send it again."}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
