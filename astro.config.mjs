import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  integrations: [
    starlight({
      title: 'AgentCompass',
      logo: {
        src: './docs/assets/logo.svg',
      },
      social: {
        github: 'https://github.com/yourusername/agentcompass',
        discord: 'https://discord.gg/agentcompass',
        x: 'https://x.com/agentcompass',
      },
      sidebar: [
        {
          label: 'Getting Started',
          items: [
            { label: 'Quick Start', link: '/getting-started/quick-start/' },
            { label: 'Installation', link: '/getting-started/installation/' },
            { label: 'Your First Project', link: '/getting-started/first-project/' },
          ],
        },
        {
          label: 'Guides',
          items: [
            { label: 'Configuration', link: '/configuration/' },
            { label: 'Basic Usage', link: '/examples/basic-usage/' },
            { label: 'Advanced Usage', link: '/examples/advanced-usage/' },
            { label: 'Troubleshooting', link: '/examples/troubleshooting/' },
          ],
        },
        {
          label: 'Reference',
          items: [
            { label: 'API Reference', link: '/api/' },
            { label: 'CLI Options', link: '/api/cli-options/' },
            { label: 'Environment Variables', link: '/api/environment/' },
          ],
        },
      ],
      customCss: [
        './docs/assets/styles.css',
      ],
    }),
  ],
});
