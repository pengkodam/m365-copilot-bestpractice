#!/usr/bin/env python3
"""
Import and catalog Microsoft 365 Copilot pro-dev samples and Declarative Agent
instructions from pnp/copilot-pro-dev-samples (MIT License).

Strictly excludes GitHub Copilot samples, deduplicates identical instructions
across C#/JS/Python variants (preferring Python variants), enforces the 8,000-char
Declarative Agent limit, and preserves full MIT + author attribution.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

FORBIDDEN_GH_PATTERNS = [
    r"\bgithub\s+copilot\b",
    r"\bgh\s+copilot\b",
    r"\.github/copilot-instructions\.md",
    r"github/awesome-copilot",
    r"\bcopilot\s+edits\b",
]


def detect_license(repo_dir: Path) -> str:
    lic = repo_dir / "LICENSE"
    if not lic.exists():
        raise RuntimeError(f"Missing LICENSE file at {lic}")
    text = lic.read_text(encoding="utf-8", errors="replace")
    if "MIT License" in text:
        return "MIT"
    if "Apache License" in text:
        return "Apache-2.0"
    raise RuntimeError("Upstream LICENSE is not a recognized permissive license.")


def get_git_sha(repo_dir: Path) -> str:
    try:
        return subprocess.check_output(
            ["git", "-C", str(repo_dir), "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
    except Exception:
        return "unknown"


def yaml_str(val: str) -> str:
    return json.dumps(val, ensure_ascii=False)


def contains_forbidden_gh(text: str) -> str | None:
    for pat in FORBIDDEN_GH_PATTERNS:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            return m.group(0)
    return None


def find_instruction_text(sample_dir: Path) -> tuple[str | None, list[str]]:
    """Extract Declarative Agent instructions and declared capabilities."""
    capabilities: list[str] = []

    for da_file in sorted(sample_dir.rglob("declarativeAgent.json")):
        try:
            da = json.loads(da_file.read_text(encoding="utf-8"))
        except Exception:
            continue
        for c in da.get("capabilities", []):
            if isinstance(c, dict) and c.get("name"):
                capabilities.append(str(c["name"]))

        instr = str(da.get("instructions", "")).strip()
        if instr and not instr.startswith("$[file(") and len(instr) >= 120:
            return instr, list(dict.fromkeys(capabilities))

    # Prefer instruction.txt / instructions.txt inside appPackage
    inst_files = sorted(
        list(sample_dir.rglob("instruction.txt")) + list(sample_dir.rglob("instructions.txt")),
        key=lambda p: ("appPackage" not in str(p), len(str(p))),
    )
    for inst_path in inst_files:
        text = inst_path.read_text(encoding="utf-8", errors="replace").strip()
        if len(text) >= 120:
            return text, list(dict.fromkeys(capabilities))

    return None, list(dict.fromkeys(capabilities))


def sample_priority_key(sample_dir: Path) -> tuple[int, str]:
    name = sample_dir.name.lower()
    if "python" in name:
        return (0, name)
    if "ts" in name or "js" in name or "typespec" in name:
        return (1, name)
    return (2, name)


def main() -> int:
    parser = argparse.ArgumentParser(description="Import M365 pro-dev samples from pnp/copilot-pro-dev-samples.")
    parser.add_argument("--repo-dir", type=Path, default=Path(".cache/pnp-copilot-pro-dev-samples"))
    parser.add_argument("--out-dir", type=Path, default=Path("src/content/prompts"))
    parser.add_argument("--catalog", type=Path, default=Path("src/data/pnp-prodev-catalog.json"))
    args = parser.parse_args()

    if not args.repo_dir.exists():
        print(f"ERROR: Repo directory not found: {args.repo_dir}", file=sys.stderr)
        return 1

    upstream_license = detect_license(args.repo_dir)
    upstream_sha = get_git_sha(args.repo_dir)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    args.catalog.parent.mkdir(parents=True, exist_ok=True)

    for old_file in args.out_dir.glob("pnp-prodev-*.md"):
        old_file.unlink()

    samples_root = args.repo_dir / "samples"
    sample_dirs = sorted([d for d in samples_root.iterdir() if d.is_dir()], key=sample_priority_key)

    catalog_entries: list[dict[str, object]] = []
    imported: list[dict[str, object]] = []
    skipped: list[dict[str, str]] = []
    seen_instructions: set[str] = set()

    for sample_dir in sample_dirs:
        slug = sample_dir.name
        sample_json_path = sample_dir / "assets" / "sample.json"
        if not sample_json_path.exists():
            continue

        try:
            meta_raw = json.loads(sample_json_path.read_text(encoding="utf-8"))
            meta = meta_raw[0] if isinstance(meta_raw, list) else meta_raw
        except Exception as exc:
            skipped.append({"sample": slug, "reason": f"invalid_json: {exc}"})
            continue

        products = [str(p) for p in meta.get("products", [])]
        if any("github" in p.lower() for p in products):
            skipped.append({"sample": slug, "reason": "excluded_github_copilot_product"})
            continue

        title = re.sub(r"\s+", " ", str(meta.get("title", slug))).strip()
        short_desc = re.sub(r"\s+", " ", str(meta.get("shortDescription", ""))).strip()
        long_desc = " ".join(str(x) for x in meta.get("longDescription", []))

        meta_map = {
            str(m.get("key", "")).upper(): str(m.get("value", ""))
            for m in meta.get("metadata", [])
            if isinstance(m, dict)
        }
        has_python = "python" in slug.lower() or "python" in meta_map.get("LANGUAGE", "").lower() or any(
            sample_dir.rglob("*.py")
        )
        has_mcp = "mcp" in slug.lower() or "model context protocol" in f"{short_desc} {long_desc}".lower()
        has_api_plugin = meta_map.get("API-PLUGIN", "").lower() == "yes"
        is_da = slug.startswith("da-") or any(sample_dir.rglob("declarativeAgent.json"))
        is_cea = slug.startswith("cea-") or "custom engine" in f"{title} {short_desc}".lower()

        authors = [
            str(a.get("name") or a.get("gitHubAccount"))
            for a in meta.get("authors", [])
            if a.get("name") or a.get("gitHubAccount")
        ]
        source_url = str(
            meta.get("url") or f"https://github.com/pnp/copilot-pro-dev-samples/tree/main/samples/{slug}"
        )
        update_dt = str(meta.get("updateDateTime") or meta.get("creationDateTime") or date.today().isoformat())
        m_dt = re.search(r"\d{4}-\d{2}-\d{2}", update_dt)
        last_verified = m_dt.group(0) if m_dt else date.today().isoformat()

        catalog_entries.append({
            "slug": slug,
            "title": title,
            "shortDescription": short_desc,
            "language": meta_map.get("LANGUAGE", "Python" if has_python else "Other"),
            "has_python": has_python,
            "has_mcp": has_mcp,
            "has_api_plugin": has_api_plugin,
            "is_declarative_agent": is_da,
            "is_custom_engine_agent": is_cea,
            "url": source_url,
            "authors": authors,
            "last_verified": last_verified,
        })

        instr_text, capabilities = find_instruction_text(sample_dir)
        if not instr_text:
            continue

        if len(instr_text) > 8000:
            skipped.append({"sample": slug, "reason": f"exceeds_8000_chars ({len(instr_text)})"})
            continue

        gh_hit = contains_forbidden_gh(f"{title}\n{short_desc}\n{instr_text}")
        if gh_hit:
            skipped.append({"sample": slug, "reason": f"excluded_github_copilot_text: {gh_hit}"})
            continue

        norm_key = re.sub(r"\s+", " ", instr_text).strip().lower()
        if norm_key in seen_instructions:
            skipped.append({"sample": slug, "reason": "duplicate_instruction_variant"})
            continue
        seen_instructions.add(norm_key)

        focus = ["declarative-agents", "engineering-workflow"]
        if has_python:
            focus.insert(0, "python-data")
        if "oauth" in slug.lower() or "auth" in slug.lower():
            focus.append("governance")

        prereqs = [
            f"Pro-dev sample from pnp/copilot-pro-dev-samples (`samples/{slug}`)",
            "Deploy via Microsoft 365 Agents Toolkit / Developer Portal (<= 8,000-char instructions)",
        ]
        if has_python:
            prereqs.append("Includes Python backend / Azure Functions / FastAPI / Agents SDK implementation")
        if has_mcp:
            prereqs.append("Integrates Model Context Protocol (MCP) tools")
        if capabilities:
            prereqs.append(f"Manifest capabilities: {', '.join(capabilities)}")

        out_slug = re.sub(r"[^a-z0-9-]+", "-", f"pnp-prodev-{slug}".lower()).strip("-")
        out_path = args.out_dir / f"{out_slug}.md"
        fence = "````" if "```" in instr_text else "```"

        fm_lines = [
            "---",
            f"title: {yaml_str(f'{title} (Pro-Dev Agent Instructions)')}",
            f"summary: {yaml_str(short_desc or f'Declarative Agent instructions from pnp/copilot-pro-dev-samples ({slug}).')}",
            "app: \"declarative-agent\"",
            "focus:",
            *[f"  - {yaml_str(f)}" for f in list(dict.fromkeys(focus))],
            "license_tier: \"m365-copilot-license\"",
            "task_type: \"build-agent\"",
            "graph_sources: []",
            "prerequisites:",
            *[f"  - {yaml_str(p)}" for p in prereqs[:5]],
            "source_type: \"open-repo-pnp\"",
            "source_repo: \"pnp/copilot-pro-dev-samples\"",
            f"source_url: {yaml_str(source_url)}",
            f"source_license: {yaml_str(upstream_license)}",
            "source_authors:",
            *([f"  - {yaml_str(a)}" for a in authors] if authors else ["  - \"PnP Community\""]),
            f"last_verified: {yaml_str(last_verified)}",
            "---",
            "",
            f"{fence}text",
            instr_text,
            fence,
            "",
        ]
        out_path.write_text("\n".join(fm_lines), encoding="utf-8")
        imported.append({
            "file": out_path.name,
            "sample": slug,
            "has_python": has_python,
            "chars": len(instr_text),
        })

    catalog_payload = {
        "source_repo": "pnp/copilot-pro-dev-samples",
        "upstream_commit": upstream_sha,
        "upstream_license": upstream_license,
        "catalog_count": len(catalog_entries),
        "python_samples_count": sum(1 for c in catalog_entries if c["has_python"]),
        "mcp_samples_count": sum(1 for c in catalog_entries if c["has_mcp"]),
        "imported_instructions_count": len(imported),
        "skipped_count": len(skipped),
        "imported": imported,
        "skipped": skipped,
        "samples": catalog_entries,
    }
    args.catalog.write_text(json.dumps(catalog_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"Pro-Dev Sync complete: catalog={len(catalog_entries)} "
        f"(python={catalog_payload['python_samples_count']}, mcp={catalog_payload['mcp_samples_count']}), "
        f"imported_instructions={len(imported)}, skipped={len(skipped)} (commit={upstream_sha})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
