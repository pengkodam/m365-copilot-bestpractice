import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  output: 'static',
  site: process.env.SITE_URL || 'https://example.github.io',
  base: process.env.BASE_PATH || '/',
  integrations: [
    starlight({
      title: 'M365 Copilot Dev Playbook',
      description:
        'Programmer-focused, Python-first Microsoft 365 Copilot best practices, Ponytail token optimization, and curated M365-only prompt library.',
      customCss: ['./src/styles/custom.css'],
      sidebar: [
        {
          label: 'Start Here',
          items: [
            { label: 'Overview & Mental Models', slug: 'start-here/overview' },
            { label: 'M365 Copilot vs. GitHub Copilot', slug: 'start-here/m365-vs-github-copilot' },
          ],
        },
        {
          label: 'Prompt Library',
          items: [
            { label: 'Interactive Prompt Explorer', link: '/prompts/' },
          ],
        },
        {
          label: 'Token Optimization (Ponytail)',
          items: [
            { label: 'Ponytail for M365 Copilot', slug: 'token-optimization/ponytail-for-m365' },
            { label: 'Ponytail Prompt Patterns (Before/After)', slug: 'token-optimization/ponytail-prompt-patterns' },
            { label: 'Declarative Agent Token Budgets', slug: 'token-optimization/declarative-agent-budgets' },
            { label: 'Copilot Credits & PAYG Optimization', slug: 'token-optimization/copilot-credits-and-payg' },
          ],
        },
        {
          label: 'Python First',
          items: [
            { label: 'Python Ecosystem Overview', slug: 'python/overview' },
            { label: 'M365 Agents SDK for Python', slug: 'python/agents-sdk' },
            { label: 'M365 Copilot Retrieval API', slug: 'python/retrieval-api' },
            { label: 'Copilot APIs (Chat, Retrieval & Search)', slug: 'python/copilot-apis-chat-search' },
            { label: 'Code Interpreter & Agent Skills (SKILL.md)', slug: 'python/code-interpreter-and-skills' },
            { label: 'Excel Python (=PY) & Analyst', slug: 'python/excel-and-analyst' },
            { label: 'Python FastAPI & FastMCP Plugins', slug: 'python/mcp-and-api-plugins' },
            { label: 'Python & Pro-Dev Samples Catalog', slug: 'python/samples-catalog' },
          ],
        },
        {
          label: 'Programmer Workflows',
          items: [
            { label: 'Daily M365 Apps for Devs', slug: 'workflows/programmer-m365-apps' },
            { label: 'Reasoning Agents (Researcher & Analyst)', slug: 'workflows/reasoning-agents-researcher-analyst' },
            { label: 'Declarative Agents & Work IQ Blueprint', slug: 'workflows/declarative-agents-and-work-iq' },
          ],
        },
        {
          label: 'Governance & Sources',
          items: [
            { label: 'Readiness, XPIA & Guardrails', slug: 'governance/readiness-and-guardrails' },
            { label: 'Agent Evaluation & Grounding Suites', slug: 'governance/agent-evaluation-and-testing' },
            { label: 'Open-Repo & Official Source Index', slug: 'sources/open-repos' },
          ],
        },
      ],
    }),
  ],
});
