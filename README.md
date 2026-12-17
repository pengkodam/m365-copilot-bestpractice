# M365 Copilot Dev Playbook

A programmer-focused, Python-first best-practices playbook and interactive prompt library for **Microsoft 365 Copilot**—with **Ponytail-style token & context optimization** and **zero GitHub Copilot content**.

## What Makes This Playbook Different

- **100% Microsoft 365 Copilot Only:** Covers Microsoft Graph grounding, Word, Excel (`=PY()`), PowerPoint, Teams, Outlook, Copilot Pages & Notebooks, Researcher & Analyst reasoning agents, Declarative Agents, and M365 Python SDKs. Automated CI checks reject GitHub Copilot / IDE coding leaks.
- **Python-First Focus:** Practical guides and prompts for `microsoft/Agents-for-python`, `microsoft/Agents-M365Copilot` (Retrieval API), Copilot in Excel with Python (`=PY()`), Analyst verification, and lean FastAPI / FastMCP plugins.
- **Ponytail Token Optimization:** Adapts [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) minimalism to M365's `8,000`-character Declarative Agent cap, `20,000`-character progressive-disclosure `SKILL.md` modules, XPIA safety rules, and API payload pruning.
- **Open-Repo Curation + Official Microsoft Synthesis:** Imports and normalizes verified M365-only samples from [`pnp/copilot-prompts`](https://github.com/pnp/copilot-prompts) (MIT) alongside original curated templates and Microsoft Learn/Adoption/Support references.

---

## Local Development

Prerequisites: **Node.js 20+** and **Python 3.11+** (Python scripts use the standard library only—no extra `pip` packages needed).

```bash
# 1. Install JS dependencies
npm install

# 2. Validate content schemas, 8k Declarative Agent cap, and anti-contamination guards
python scripts/validate_content.py

# 3. Start local dev server
npm run dev

# 4. Build static site into dist/
npm run build
```

### Refreshing `pnp/copilot-prompts` Imports

```bash
python scripts/import_pnp_prompts.py --fetch
python scripts/validate_content.py
```

The importer clones/pulls `pnp/copilot-prompts` into `.cache/pnp-copilot-prompts`, strips all GitHub Copilot and off-topic consumer samples, enforces the `8,000`-char Declarative Agent cap, preserves MIT license and author attribution, and writes an audit trail to `src/data/pnp-sync-report.json`.

---

## Deployment & Portability

### Option A: GitHub Pages (Included Workflow)
Push to `main` and enable **Settings → Pages → Source: GitHub Actions**.
`.github/workflows/deploy.yml` automatically sets `SITE_URL` and `BASE_PATH` for project pages (`/<repo-name>/`). If you attach a custom domain or deploy to `<user>.github.io`, change `BASE_PATH` to `/`.

### Option B: Migrate to AWS CodeCommit + CodeBuild + S3 / CloudFront
This repository builds 100% static HTML/CSS/JS/Pagefind assets with zero GitHub-specific runtime dependencies:

1. Push the git repository to AWS CodeCommit:
   ```bash
   git remote add aws <your-codecommit-https-or-ssh-url>
   git push aws main
   ```
2. Point AWS CodeBuild at `buildspec.yml` (already included in the repo root) and set `SITE_URL` (your CloudFront/custom domain) and `BASE_PATH=/` in CodeBuild environment variables.
3. Deploy the `dist/` artifact bucket to Amazon S3 behind CloudFront (enable default root object `index.html` and CloudFront Function / S3 static website subdirectory index rewriting for `/prompts/`, `/python/overview/`, etc.).
