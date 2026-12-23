import { fileURLToPath, URL } from 'node:url'

import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { loadEnv } from 'vite'
import { defineConfig } from 'vitest/config'

export default defineConfig(({ mode }) => {
  // Third argument '' loads every variable, not only VITE_*. API_PROXY_TARGET is read here in
  // Node and never reaches the browser bundle, which is why it has no VITE_ prefix.
  // process.env wins so docker compose can point the proxy at the `api` container.
  const env = { ...loadEnv(mode, process.cwd(), ''), ...process.env }
  const apiTarget = env.API_PROXY_TARGET ?? 'http://localhost:8080'

  return {
    plugins: [react(), tailwindcss()],
    resolve: {
      alias: { '@': fileURLToPath(new URL('./src', import.meta.url)) },
    },
    server: {
      port: 5173,
      strictPort: true,
      // The api serves its routes under /api itself, so paths are forwarded unchanged and the
      // browser only ever talks to this origin (no CORS).
      proxy: { '/api': { target: apiTarget, changeOrigin: true } },
    },
    test: {
      environment: 'jsdom',
      globals: true,
      setupFiles: ['./src/test/setup.ts'],
      // Tests must never hit a real api.
      unstubGlobals: true,
    },
  }
})
