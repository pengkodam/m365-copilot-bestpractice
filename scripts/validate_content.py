#!/usr/bin/env python3
"""
Validate M365 Copilot Dev Playbook prompts and documentation.

Checks:
1. Required YAML frontmatter fields and enum values on src/content/prompts/*.md
2. Anti-GitHub-Copilot contamination guard across prompts and docs
3. Declarative Agent <= 8,000 character instruction cap
4. Source URL and license attribution presence on every prompt

Uses Python 3 standard library only.
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ALLOWED_APPS = {
    "copilot-chat-work",
    "excel-python",
    "analyst",
    "researcher",
    "word",
    "powerpoint",
    "teams",
    "outlook",
    "pages-notebooks",
    "declarative-agent",
    "copilot-studio-sdk",
}

ALLOWED_FOCUS = {
    "python-data",
    "engineering-workflow",
    "token-optimization",
    "declarative-agents",
    "governance",
}

ALLOWED_LICENSE_TIERS = {
    "m365-copilot-license",
    "copilot-chat-metered",
    "custom-engine-azure",
}

ALLOWED_TASK_TYPES = {
    "analyze",
    "draft",
    "summarize",
    "build-agent",
    "optimize-tokens",
    "review-audit",
}

ALLOWED_SOURCE_TYPES = {
    "open-repo-pnp",
    "microsoft-official",
    "original-curated",
}

REQUIRED_PROMPT_FIELDS = {
    "title",
    "summary",
    "app",
    "focus",
    "license_tier",
    "task_type",
    "source_type",
    "source_url",
    "source_license",
    "last_verified",
}

FORBIDDEN_PATTERNS = [
    r"github/awesome-copilot",
    r"\.github/copilot-instructions\.md",
    r"\bgh\s+copilot\b",
    r"\bgithub\s+copilot\s+chat\b",
    r"\bcopilot\s+edits\b",
    r"\bgithub\s+copilot\b",
]


def parse_scalar(raw: str) -> str:
    val = raw.strip()
    if val.startswith('"') and val.endswith('"'):
        try:
            return str(json.loads(val))
        except Exception:
            return val[1:-1]
    if val.startswith("'") and val.endswith("'"):
        return val[1:-1]
    return val


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.DOTALL)
    if not match:
        raise ValueError("Missing or malformed YAML frontmatter delimiters")

    yaml_text, body = match.group(1), match.group(2)
    data: dict[str, object] = {}
    current_key: str | None = None

    for raw_line in yaml_text.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue

        # Top-level key: value
        m_key = re.match(r"^([A-Za-z0-9_]+):(.*)$", raw_line)
        if m_key:
            key = m_key.group(1)
            rest = m_key.group(2).strip()
            current_key = key
            if rest == "[]":
                data[key] = []
            elif rest == "":
                data[key] = None
            else:
                data[key] = parse_scalar(rest)
            continue

        # List item under current_key
        m_item = re.match(r"^\s+-\s+(.*)$", raw_line)
        if m_item and current_key:
            existing = data.get(current_key)
            if existing is None:
                existing = []
                data[current_key] = existing
            if isinstance(existing, list):
                existing.append(parse_scalar(m_item.group(1)))
            continue

        # Nested key under object (e.g. gces:)
        m_nested = re.match(r"^\s+([A-Za-z0-9_]+):(.*)$", raw_line)
        if m_nested and current_key:
            existing = data.get(current_key)
            if existing is None:
                existing = {}
                data[current_key] = existing
            if isinstance(existing, dict):
                existing[m_nested.group(1)] = parse_scalar(m_nested.group(2))

    return data, body


def extract_prompt_body(body: str) -> str:
    stripped = body.strip()
    m = re.match(r"^(`{3,4})[a-zA-Z0-9_-]*\r?\n(.*?)\r?\n\1$", stripped, re.DOTALL)
    if m:
        return m.group(2).strip()
    return stripped


def find_contamination(text: str) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    lines = text.splitlines()
    allow_next = False
    for idx, line in enumerate(lines, start=1):
        if "allow-gh-copilot-disambiguation" in line:
            # Allow both standalone comment lines (applies to next line) and inline comments
            if line.strip().startswith(("<!--", "{/*")):
                allow_next = True
            continue
        if allow_next:
            allow_next = False
            continue
        for pat in FORBIDDEN_PATTERNS:
            m = re.search(pat, line, re.IGNORECASE)
            if m:
                hits.append((idx, m.group(0)))
                break
    return hits


def main() -> int:
    prompts_dir = Path("src/content/prompts")
    docs_dir = Path("src/content/docs")

    if not prompts_dir.exists() or not docs_dir.exists():
        print("ERROR: Expected src/content/prompts and src/content/docs to exist.", file=sys.stderr)
        return 1

    errors: list[str] = []
    source_counts: Counter[str] = Counter()
    app_counts: Counter[str] = Counter()
    max_declarative_chars = 0
    contamination_hits = 0

    prompt_files = sorted(prompts_dir.glob("*.md"))
    for pfile in prompt_files:
        raw = pfile.read_text(encoding="utf-8", errors="replace")
        try:
            fm, body = parse_frontmatter(raw)
        except ValueError as exc:
            errors.append(f"{pfile}: {exc}")
            continue

        missing = [f for f in REQUIRED_PROMPT_FIELDS if not fm.get(f)]
        if missing:
            errors.append(f"{pfile}: missing required fields {missing}")

        app = str(fm.get("app", ""))
        if app not in ALLOWED_APPS:
            errors.append(f"{pfile}: invalid app '{app}'")
        else:
            app_counts[app] += 1

        focus_list = fm.get("focus")
        if not isinstance(focus_list, list) or not focus_list:
            errors.append(f"{pfile}: 'focus' must be a non-empty list")
        else:
            bad_focus = [f for f in focus_list if f not in ALLOWED_FOCUS]
            if bad_focus:
                errors.append(f"{pfile}: invalid focus values {bad_focus}")

        lic_tier = str(fm.get("license_tier", ""))
        if lic_tier not in ALLOWED_LICENSE_TIERS:
            errors.append(f"{pfile}: invalid license_tier '{lic_tier}'")

        task_type = str(fm.get("task_type", ""))
        if task_type not in ALLOWED_TASK_TYPES:
            errors.append(f"{pfile}: invalid task_type '{task_type}'")

        source_type = str(fm.get("source_type", ""))
        if source_type not in ALLOWED_SOURCE_TYPES:
            errors.append(f"{pfile}: invalid source_type '{source_type}'")
        else:
            source_counts[source_type] += 1

        src_url = str(fm.get("source_url", ""))
        if not src_url.startswith(("https://", "http://")):
            errors.append(f"{pfile}: invalid or missing source_url '{src_url}'")

        if not str(fm.get("source_license", "")).strip():
            errors.append(f"{pfile}: missing source_license")

        prompt_body = extract_prompt_body(body)
        if not prompt_body:
            errors.append(f"{pfile}: empty prompt body")

        if app == "declarative-agent":
            char_len = len(prompt_body)
            max_declarative_chars = max(max_declarative_chars, char_len)
            if char_len > 8000:
                errors.append(
                    f"{pfile}: declarative-agent instruction exceeds 8,000-char M365 limit ({char_len} chars)"
                )

        hits = find_contamination(raw)
        if hits:
            contamination_hits += len(hits)
            for line_no, term in hits:
                errors.append(f"{pfile}:{line_no}: forbidden GitHub Copilot reference '{term}'")

    doc_files = sorted(list(docs_dir.rglob("*.md")) + list(docs_dir.rglob("*.mdx")))
    for dfile in doc_files:
        raw = dfile.read_text(encoding="utf-8", errors="replace")
        try:
            fm, _ = parse_frontmatter(raw)
            if not fm.get("title"):
                errors.append(f"{dfile}: missing title in frontmatter")
        except ValueError as exc:
            errors.append(f"{dfile}: {exc}")

        if dfile.as_posix().endswith("start-here/m365-vs-github-copilot.md"):
            continue
        hits = find_contamination(raw)
        if hits:
            contamination_hits += len(hits)
            for line_no, term in hits:
                errors.append(f"{dfile}:{line_no}: forbidden GitHub Copilot reference '{term}'")

    print("=== M365 Copilot Dev Playbook Validation Summary ===")
    print(f"Prompts validated: {len(prompt_files)}")
    print(f"  By source_type:  {dict(source_counts)}")
    print(f"  By app:          {dict(sorted(app_counts.items()))}")
    print(f"Docs validated:    {len(doc_files)}")
    print(f"Max Declarative Agent chars: {max_declarative_chars} / 8000")
    print(f"GitHub Copilot contamination hits: {contamination_hits}")

    if errors:
        print(f"\nFAIL ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("Status: PASS (0 errors)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
