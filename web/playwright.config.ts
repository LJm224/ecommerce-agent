import { defineConfig, devices } from '@playwright/test'
import { resolve } from 'node:path'
import { existsSync } from 'node:fs'

const root = resolve('..')
const local = resolve(
  root,
  process.platform === 'win32' ? '.venv/Scripts/python.exe' : '.venv/bin/python',
)
const python = process.env.TEST_PYTHON || (existsSync(local) ? local : 'python')
export default defineConfig({
  testDir: './e2e',
  workers: 1,
  reporter: 'list',
  use: {
    baseURL: 'http://127.0.0.1:17431',
    trace: 'retain-on-failure',
    launchOptions: { executablePath: process.env.CHROMIUM_PATH || undefined },
  },
  projects: [
    { name: 'desktop', use: { viewport: { width: 1440, height: 900 } } },
    { name: 'mobile', use: { ...devices['Pixel 7'], defaultBrowserType: 'chromium' } },
  ],
  webServer: [
    {
      command: '"' + python + '" -m scripts.e2e_api',
      cwd: root,
      url: 'http://127.0.0.1:18431/health',
      reuseExistingServer: false,
    },
    {
      command: 'npm run dev -- --host 127.0.0.1 --port 17431',
      url: 'http://127.0.0.1:17431',
      env: { API_TARGET: 'http://127.0.0.1:18431' },
      reuseExistingServer: false,
    },
  ],
})
