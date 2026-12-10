// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

// https://astro.build/config
export default defineConfig({
  site: 'https://www.woodcraftsfactory.com',
  vite: {
    plugins: [tailwindcss()],
  },
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/request-a-quote/'),
      serialize: (item) => {
        const pathname = new URL(item.url).pathname;
        const datedArticle = pathname.startsWith('/resources/') && pathname !== '/resources/';
        return {
          ...item,
          changefreq: datedArticle ? 'monthly' : pathname === '/' ? 'weekly' : 'monthly',
          priority: pathname === '/' ? '1.0' : pathname === '/contact/' ? '0.9' : '0.7',
          lastmod: new Date('2026-12-05'),
        };
      },
    }),
  ],
  server: {
    port: 5173,
    strictPort: true,
    host: true,
  },
});
