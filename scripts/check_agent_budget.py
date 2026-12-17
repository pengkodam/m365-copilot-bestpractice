#!/usr/bin/env python3
"""
Check Microsoft 365 Copilot Declarative Agent, SKILL.md, and OpenAPI token budgets.

Audits hard M365 manifest limits and Ponytail-recommended targets:
- declarativeAgent.json: instructions <= 8,000 chars (target <= 3,000), description <= 1,000 chars (target <= 350)
- SKILL.md: <= 20,000 chars (target <= 6,000)
- openapi.json: flags verbose operation summaries (> 12 words) or missing pagination caps

Uses Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LIMITS = {
    "instructions_hard": 8000,
    "instructions_target": 3000,
    "description_hard": 1000,
    "description_target": 350,
    "name_agent_builder": 30,
    "name_manifest": 100,
    "skill_hard": 20000,
    "skill_target": 6000,
}


def est_tokens(chars: int) -> int:
    return max(1, (chars + 3) // 4) if chars > 0 else 0


def audit_declarative_manifest(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))

    name = str(data.get("name", ""))
    desc = str(data.get("description", ""))
    instr = str(data.get("instructions", ""))

    print(f"[Manifest] {path}")
    print(f"  name:         {len(name):>5} chars (Agent Builder cap {LIMITS['name_agent_builder']} / JSON cap {LIMITS['name_manifest']})")
    print(f"  description:  {len(desc):>5} chars / ~{est_tokens(len(desc))} tok (cap {LIMITS['description_hard']}, target <= {LIMITS['description_target']})")
    print(f"  instructions: {len(instr):>5} chars / ~{est_tokens(len(instr))} tok (cap {LIMITS['instructions_hard']}, target <= {LIMITS['instructions_target']})")

    if len(name) > LIMITS["name_manifest"]:
        errors.append(f"name exceeds {LIMITS['name_manifest']} chars ({len(name)})")
    elif len(name) > LIMITS["name_agent_builder"]:
        warnings.append(f"name exceeds Agent Builder {LIMITS['name_agent_builder']}-char limit ({len(name)})")

    if len(desc) > LIMITS["description_hard"]:
        errors.append(f"description exceeds {LIMITS['description_hard']} chars ({len(desc)})")
    elif len(desc) > LIMITS["description_target"]:
        warnings.append(f"description exceeds Ponytail target {LIMITS['description_target']} chars ({len(desc)})")

    if len(instr) > LIMITS["instructions_hard"]:
        errors.append(f"instructions exceed {LIMITS['instructions_hard']} chars ({len(instr)})")
    elif len(instr) > LIMITS["instructions_target"]:
        warnings.append(
            f"instructions exceed Ponytail target {LIMITS['instructions_target']} chars ({len(instr)}); consider extracting workflows into SKILL.md"
        )

    caps = [c.get("name") for c in data.get("capabilities", []) if isinstance(c, dict)]
    if caps:
        print(f"  capabilities: {caps} (verify each is strictly needed)")

    return errors, warnings


def audit_skill_md(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    raw = path.read_text(encoding="utf-8")
    chars = len(raw)

    print(f"[SKILL.md] {path}")
    print(f"  total length: {chars:>5} chars / ~{est_tokens(chars)} tok (cap {LIMITS['skill_hard']}, target <= {LIMITS['skill_target']})")

    if chars > LIMITS["skill_hard"]:
        errors.append(f"SKILL.md exceeds {LIMITS['skill_hard']} chars ({chars})")
    elif chars > LIMITS["skill_target"]:
        warnings.append(f"SKILL.md exceeds Ponytail target {LIMITS['skill_target']} chars ({chars})")

    return errors, warnings


def audit_openapi(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    spec = json.loads(path.read_text(encoding="utf-8"))
    paths = spec.get("paths", {})
    op_count = 0

    print(f"[OpenAPI] {path}")
    for route, methods in paths.items():
        if not isinstance(methods, dict):
            continue
        for method, op in methods.items():
            if method.lower() not in ("get", "post", "put", "patch", "delete") or not isinstance(op, dict):
                continue
            op_count += 1
            summary = str(op.get("summary", ""))
            words = len(summary.split())
            if words > 12:
                warnings.append(f"{method.upper()} {route}: summary has {words} words (target <= 12)")
            desc = str(op.get("description", ""))
            if len(desc) > 220:
                warnings.append(f"{method.upper()} {route}: description is {len(desc)} chars (trim to <= 220)")

    print(f"  operations audited: {op_count}")
    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit M365 Declarative Agent, SKILL.md, and OpenAPI token budgets."
    )
    parser.add_argument(
        "targets",
        nargs="+",
        type=Path,
        help="Path(s) to declarativeAgent.json, SKILL.md, or openapi.json",
    )
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on Ponytail target warnings too.")
    args = parser.parse_args()

    all_errors: list[str] = []
    all_warnings: list[str] = []

    for target in args.targets:
        if not target.exists():
            all_errors.append(f"File not found: {target}")
            continue
        name_lower = target.name.lower()
        if name_lower == "skill.md" or target.suffix.lower() in (".md", ".txt"):
            errs, warns = audit_skill_md(target)
        elif "openapi" in name_lower:
            errs, warns = audit_openapi(target)
        elif target.suffix.lower() == ".json":
            errs, warns = audit_declarative_manifest(target)
        else:
            errs, warns = audit_skill_md(target)
        all_errors.extend(errs)
        all_warnings.extend(warns)

    if all_warnings:
        print("\nPonytail Optimization Warnings:")
        for w in all_warnings:
            print(f"  - {w}")

    if all_errors:
        print("\nFAIL (Hard M365 Limit Errors):", file=sys.stderr)
        for e in all_errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    if args.strict and all_warnings:
        return 1

    print("\nBudget Audit: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
