import { defineCollection, z } from 'astro:content';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';
import { glob } from 'astro/loaders';

export const collections = {
  docs: defineCollection({
    loader: docsLoader(),
    schema: docsSchema(),
  }),
  prompts: defineCollection({
    loader: glob({ pattern: '**/*.md', base: './src/content/prompts' }),
    schema: z.object({
      title: z.string(),
      summary: z.string(),
      app: z.enum([
        'copilot-chat-work',
        'excel-python',
        'analyst',
        'researcher',
        'word',
        'powerpoint',
        'teams',
        'outlook',
        'pages-notebooks',
        'declarative-agent',
        'copilot-studio-sdk',
      ]),
      focus: z
        .array(
          z.enum([
            'python-data',
            'engineering-workflow',
            'token-optimization',
            'declarative-agents',
            'governance',
          ])
        )
        .min(1),
      license_tier: z.enum([
        'm365-copilot-license',
        'copilot-chat-metered',
        'custom-engine-azure',
      ]),
      task_type: z.enum([
        'analyze',
        'draft',
        'summarize',
        'build-agent',
        'optimize-tokens',
        'review-audit',
      ]),
      graph_sources: z.array(z.string()).default([]),
      prerequisites: z.array(z.string()).default([]),
      gces: z
        .object({
          goal: z.string(),
          context: z.string(),
          expectations: z.string(),
          source: z.string(),
        })
        .optional(),
      source_type: z.enum([
        'open-repo-pnp',
        'microsoft-official',
        'original-curated',
      ]),
      source_repo: z.string().optional(),
      source_url: z.string().url(),
      source_license: z.string(),
      source_authors: z.array(z.string()).default([]),
      last_verified: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
    }),
  }),
};
