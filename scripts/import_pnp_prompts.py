#!/usr/bin/env python3
"""
Import and normalize Microsoft 365 Copilot prompts, agent instructions, and
Cowork skills from the open-source pnp/copilot-prompts repository.

Strictly excludes GitHub Copilot / IDE coding samples and preserves full
MIT license + author attribution. Uses Python 3 standard library only.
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
    r"\bvisual\s+studio\s+code\b",
    r"\bvs\s*code\b",
]

OFFTOPIC_CONSUMER_KEYWORDS = [
    "party-planner",
    "dental-care",
    "lifecoach",
    "life-coach",
    "80s-legends",
    "childrens-book",
    "photo-booth",
    "recipe",
    "astrology",
    "horoscope",
    "karaoke",
    "trivia",
    "workout",
    "vacation-itinerary",
    "wedding",
    "santa",
    "christmas-card",
    "halloween",
]

M365_PRODUCTS_ALLOW = {
    "microsoft 365 copilot",
    "copilot for microsoft 365",
    "copilot for microsoft word",
    "copilot for word",
    "copilot chat in microsoft teams",
    "microsoft teams",
    "teams",
    "outlook",
    "agent builder",
    "copilot researcher agent",
    "microsoft copilot studio",
    "copilot studio",
    "copilot cowork",
    "cowork",
}

ALLOWED_SOURCE_PREFIXES = ("pnp-",)


def detect_license(repo_dir: Path) -> str:
    license_path = repo_dir / "LICENSE"
    if not license_path.exists():
        raise RuntimeError(f"Missing LICENSE file at {license_path}")
    text = license_path.read_text(encoding="utf-8", errors="replace")
    if "MIT License" in text:
        return "MIT"
    if "Apache License" in text:
        return "Apache-2.0"
    raise RuntimeError("Upstream LICENSE is not a recognized permissive license (MIT/Apache-2.0).")


def get_git_sha(repo_dir: Path) -> str:
    try:
        out = subprocess.check_output(
            ["git", "-C", str(repo_dir), "rev-parse", "--short", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
        )
        return out.strip()
    except Exception:
        return "unknown"


def split_top_h2_sections(md_text: str) -> dict[str, str]:
    """Split markdown by ## headings outside of fenced code blocks."""
    sections: dict[str, list[str]] = {}
    current_heading = "_preamble"
    sections[current_heading] = []
    in_fence = False
    fence_marker = ""

    for line in md_text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""

        if not in_fence:
            m = re.match(r"^##\s+(.+?)\s*$", line)
            if m:
                current_heading = m.group(1).strip()
                sections.setdefault(current_heading, [])
                continue

        sections.setdefault(current_heading, []).append(line)

    return {k: "\n".join(v).strip() for k, v in sections.items()}


def extract_fenced_blocks(text: str) -> list[str]:
    blocks: list[str] = []
    pattern = re.compile(r"```[a-zA-Z0-9_-]*\r?\n(.*?)\r?\n```", re.DOTALL)
    for m in pattern.finditer(text):
        body = m.group(1).strip()
        if body:
            blocks.append(body)
    return blocks


def extract_prompt_text(kind: str, sample_dir: Path, readme_text: str) -> str | None:
    if kind == "skills":
        skill_md = sample_dir / "SKILL.md"
        if not skill_md.exists():
            return None
        raw = skill_md.read_text(encoding="utf-8", errors="replace").strip()
        # Strip optional YAML frontmatter from SKILL.md
        if raw.startswith("---"):
            parts = raw.split("---", 2)
            if len(parts) == 3:
                raw = parts[2].strip()
        return raw or None

    sections = split_top_h2_sections(readme_text)

    if kind == "agent-instructions":
        for candidate_prefix in (
            "instructions",
            "agent instructions",
            "system instructions",
            "prompt",
        ):
            for heading, body in sections.items():
                clean_h = re.sub(r"[^\w\s-]", "", heading).strip().lower()
                if clean_h == candidate_prefix or clean_h.startswith(candidate_prefix):
                    blocks = extract_fenced_blocks(body)
                    if blocks:
                        # Pick longest fenced block (avoids tiny shell snippets)
                        return max(blocks, key=len)
                    # Avoid mistaking "1. Open Copilot..." usage steps for system instructions
                    if not re.match(r"^\s*1\.\s+(Make sure|Open|Go to|Copy)", body, re.I):
                        if len(body) > 120:
                            return body
        return None

    # kind == "prompts"
    for candidate_prefix in ("prompt", "original prompt", "prompts"):
        for heading, body in sections.items():
            clean_h = re.sub(r"[^\w\s-]", "", heading).strip().lower()
            if clean_h == candidate_prefix or clean_h.startswith(candidate_prefix):
                blocks = extract_fenced_blocks(body)
                if blocks:
                    return max(blocks, key=len)
                # Strip markdown quote markers if the whole prompt is a blockquote
                cleaned = re.sub(r"^>\s?", "", body, flags=re.M).strip()
                if len(cleaned) >= 40:
                    return cleaned
    return None


def extract_prerequisites(readme_text: str, app: str) -> list[str]:
    sections = split_top_h2_sections(readme_text)
    prereqs: list[str] = []
    for heading, body in sections.items():
        clean_h = re.sub(r"[^\w\s-]", "", heading).strip().lower()
        if clean_h.startswith("prerequisites"):
            for line in body.splitlines():
                line = line.strip()
                if line.startswith(("*", "-")):
                    item = re.sub(r"^[\*\-]\s+", "", line)
                    # Convert markdown link [text](url) -> text
                    item = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", item).strip()
                    if item and "developer.microsoft.com" not in item.lower():
                        prereqs.append(item)
    if not prereqs:
        defaults = {
            "teams": ["Microsoft 365 Copilot license", "Teams meeting transcription enabled for meeting prompts"],
            "outlook": ["Microsoft 365 Copilot license with Outlook Graph access"],
            "word": ["Microsoft 365 Copilot license in Word"],
            "excel-python": ["Microsoft 365 Copilot in Excel; format data as an Excel Table (Ctrl+T)"],
            "declarative-agent": ["Microsoft 365 Copilot or metered Agent Builder access; stay <= 8,000 chars"],
            "copilot-studio-sdk": ["Microsoft Copilot Studio or M365 Agents SDK environment"],
            "researcher": ["Microsoft 365 Copilot license with Researcher reasoning agent enabled"],
        }
        prereqs = defaults.get(app, ["Microsoft 365 Copilot license (Work tab)"])
    return prereqs[:5]


def infer_app(kind: str, slug: str, products: list[str], title: str, body: str) -> str:
    joined = f"{slug} {' '.join(products)} {title}".lower()
    if kind == "agent-instructions":
        return "declarative-agent"
    if "researcher" in joined:
        return "researcher"
    if "copilot studio" in joined or "power automate" in joined or "dataverse" in joined:
        return "copilot-studio-sdk"
    if "excel" in joined:
        return "excel-python"
    if "outlook" in joined or "inbox" in joined or "sent-review" in joined or "email" in slug:
        return "outlook"
    if "teams" in joined or "meeting" in slug or "transcript" in joined:
        return "teams"
    if "word" in joined:
        return "word"
    if "powerpoint" in joined or "presentation" in joined or "slide" in slug:
        return "powerpoint"
    if "cowork" in joined or "notebook" in joined or "loop" in joined or "pages" in joined:
        return "pages-notebooks"
    return "copilot-chat-work"


def infer_focus(kind: str, slug: str, title: str, body: str, app: str) -> list[str]:
    text = f"{slug} {title} {body}".lower()
    focus: list[str] = []
    if kind == "agent-instructions" or app == "declarative-agent":
        focus.append("declarative-agents")
    if "python" in text or app == "excel-python":
        focus.append("python-data")
    if any(
        k in text
        for k in (
            "token",
            "context engineer",
            "context window",
            "concise",
            "brevity",
            "prompt-coach",
            "prompt-context",
            "ponytail",
        )
    ):
        focus.append("token-optimization")
    if any(k in text for k in ("compliance", "governance", "permission", "security", "audit", "risk", "gdpr", "dlp")):
        focus.append("governance")
    if any(k in text for k in ("code", "devops", "pipeline", "architecture", "api", "mermaid", "blocker", "triage", "technical", "software", "sprint", "project", "meeting", "inbox", "decision")):
        focus.append("engineering-workflow")
    if not focus:
        focus.append("engineering-workflow")
    return list(dict.fromkeys(focus))


def infer_task_type(kind: str, title: str, body: str) -> str:
    if kind == "agent-instructions":
        return "build-agent"
    text = f"{title} {body[:400]}".lower()
    if any(k in text for k in ("audit", "review", "compliance", "blocker", "check", "validator", "qualify")):
        return "review-audit"
    if any(k in text for k in ("summarize", "summary", "recap", "minutes", "triage", "inbox")):
        return "summarize"
    if any(k in text for k in ("analyze", "analysis", "compare", "roi", "data", "matrix", "metrics")):
        return "analyze"
    if any(k in text for k in ("optimize", "clean ai writing", "context engineer", "improve this prompt")):
        return "optimize-tokens"
    return "draft"


def infer_license_tier(app: str, products: list[str]) -> str:
    joined = " ".join(products).lower()
    if app == "copilot-studio-sdk" or "copilot studio" in joined:
        return "copilot-chat-metered"
    return "m365-copilot-license"


def yaml_str(val: str) -> str:
    return json.dumps(val, ensure_ascii=False)


def clean_text(val: str) -> str:
    # Strip emojis/surrogates only if problematic? Keep readable UTF-8, strip leading decorative emojis in title.
    cleaned = re.sub(r"\s+", " ", val).strip()
    return cleaned


def contains_forbidden_gh(text: str) -> str | None:
    for pat in FORBIDDEN_GH_PATTERNS:
        m = re.search(pat, text, re.IGNORECASE)
        if m:
            return m.group(0)
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Import M365 Copilot samples from pnp/copilot-prompts.")
    parser.add_argument("--repo-dir", type=Path, default=Path(".cache/pnp-copilot-prompts"))
    parser.add_argument("--out-dir", type=Path, default=Path("src/content/prompts"))
    parser.add_argument("--report", type=Path, default=Path("src/data/pnp-sync-report.json"))
    parser.add_argument("--fetch", action="store_true", help="Clone or pull pnp/copilot-prompts before importing.")
    args = parser.parse_args()

    if args.fetch:
        if (args.repo_dir / ".git").exists():
            subprocess.run(["git", "-C", str(args.repo_dir), "pull", "--ff-only"], check=True)
        else:
            args.repo_dir.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(
                ["git", "clone", "--depth", "1", "https://github.com/pnp/copilot-prompts.git", str(args.repo_dir)],
                check=True,
            )

    if not args.repo_dir.exists():
        print(f"ERROR: Repo directory not found: {args.repo_dir}", file=sys.stderr)
        return 1

    upstream_license = detect_license(args.repo_dir)
    upstream_sha = get_git_sha(args.repo_dir)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)

    # Clear previously imported pnp-*.md files for deterministic sync
    for old_file in args.out_dir.glob("pnp-*.md"):
        old_file.unlink()

    sample_files = sorted(args.repo_dir.glob("samples/*/*/assets/sample.json"))
    skipped: list[dict[str, str]] = []
    imported: list[dict[str, object]] = []

    for sample_json_path in sample_files:
        sample_dir = sample_json_path.parent.parent
        kind = sample_dir.parent.name
        slug = sample_dir.name

        if kind not in ("prompts", "agent-instructions", "skills"):
            continue

        try:
            meta_list = json.loads(sample_json_path.read_text(encoding="utf-8"))
            meta = meta_list[0] if isinstance(meta_list, list) else meta_list
        except Exception as exc:
            skipped.append({"sample": f"{kind}/{slug}", "reason": f"invalid_json: {exc}"})
            continue

        products = [str(p) for p in meta.get("products", [])]
        products_lower = [p.lower() for p in products]

        # 1. Strict GitHub Copilot product exclusion
        if any("github" in p for p in products_lower):
            skipped.append({"sample": f"{kind}/{slug}", "reason": "excluded_github_copilot_product"})
            continue

        # 2. Must explicitly target M365 Copilot / M365 ecosystem
        if not any(p in M365_PRODUCTS_ALLOW for p in products_lower):
            skipped.append({"sample": f"{kind}/{slug}", "reason": f"non_m365_product: {products}"})
            continue

        # 3. Skip consumer/off-topic novelty samples
        if any(k in slug.lower() for k in OFFTOPIC_CONSUMER_KEYWORDS):
            skipped.append({"sample": f"{kind}/{slug}", "reason": "excluded_offtopic_consumer"})
            continue

        readme_path = sample_dir / "README.md"
        if not readme_path.exists():
            skipped.append({"sample": f"{kind}/{slug}", "reason": "missing_readme"})
            continue

        readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
        prompt_text = extract_prompt_text(kind, sample_dir, readme_text)
        if not prompt_text:
            skipped.append({"sample": f"{kind}/{slug}", "reason": "missing_prompt_block"})
            continue

        title = clean_text(str(meta.get("title", slug)))
        short_desc = clean_text(str(meta.get("shortDescription", "")))
        if not short_desc:
            short_desc = f"Community M365 Copilot {kind.rstrip('s')} imported from pnp/copilot-prompts."

        # 4. Strict text-level GitHub Copilot contamination check
        gh_hit = contains_forbidden_gh(f"{slug}\n{title}\n{short_desc}\n{prompt_text}")
        if gh_hit:
            skipped.append({"sample": f"{kind}/{slug}", "reason": f"excluded_github_copilot_text: {gh_hit}"})
            continue

        app = infer_app(kind, slug, products, title, prompt_text)

        # 5. Enforce M365 Declarative Agent 8,000-character manifest ceiling
        if app == "declarative-agent" and len(prompt_text) > 8000:
            skipped.append({
                "sample": f"{kind}/{slug}",
                "reason": f"exceeds_8000_char_declarative_limit ({len(prompt_text)} chars)",
            })
            continue

        focus = infer_focus(kind, slug, title, prompt_text, app)
        task_type = infer_task_type(kind, title, prompt_text)
        license_tier = infer_license_tier(app, products)
        prerequisites = extract_prerequisites(readme_text, app)

        authors = []
        for a in meta.get("authors", []):
            name = a.get("name") or a.get("gitHubAccount")
            if name:
                authors.append(str(name))

        update_dt = str(meta.get("updateDateTime") or meta.get("creationDateTime") or date.today().isoformat())
        m_date = re.search(r"\d{4}-\d{2}-\d{2}", update_dt)
        last_verified = m_date.group(0) if m_date else date.today().isoformat()

        source_url = str(
            meta.get("url")
            or f"https://github.com/pnp/copilot-prompts/tree/main/samples/{kind}/{slug}"
        )

        # Use safe filename
        out_slug = re.sub(r"[^a-z0-9-]+", "-", f"pnp-{kind}-{slug}".lower()).strip("-")
        out_path = args.out_dir / f"{out_slug}.md"

        # Choose code fence longer than any backticks inside prompt_text
        fence = "````" if "```" in prompt_text else "```"

        fm_lines = [
            "---",
            f"title: {yaml_str(title)}",
            f"summary: {yaml_str(short_desc)}",
            f"app: {yaml_str(app)}",
            "focus:",
            *[f"  - {yaml_str(f)}" for f in focus],
            f"license_tier: {yaml_str(license_tier)}",
            f"task_type: {yaml_str(task_type)}",
            "graph_sources: []",
            "prerequisites:",
            *[f"  - {yaml_str(p)}" for p in prerequisites],
            "source_type: \"open-repo-pnp\"",
            "source_repo: \"pnp/copilot-prompts\"",
            f"source_url: {yaml_str(source_url)}",
            f"source_license: {yaml_str(upstream_license)}",
            "source_authors:",
            *([f"  - {yaml_str(a)}" for a in authors] if authors else ["  - \"PnP Community\""]),
            f"last_verified: {yaml_str(last_verified)}",
            "---",
            "",
            f"{fence}text",
            prompt_text,
            fence,
            "",
        ]
        out_path.write_text("\n".join(fm_lines), encoding="utf-8")
        imported.append({
            "file": out_path.name,
            "sample": f"{kind}/{slug}",
            "app": app,
            "chars": len(prompt_text),
        })

    report = {
        "source_repo": "pnp/copilot-prompts",
        "upstream_commit": upstream_sha,
        "upstream_license": upstream_license,
        "scanned_total": len(sample_files),
        "imported_count": len(imported),
        "skipped_count": len(skipped),
        "imported": imported,
        "skipped": skipped,
    }
    args.report.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        f"PnP Sync complete: scanned={len(sample_files)}, "
        f"imported={len(imported)}, skipped={len(skipped)} (commit={upstream_sha}, license={upstream_license})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
