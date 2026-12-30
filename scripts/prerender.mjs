// Writes the finished page into dist/index.html, so that Google and link previews can read it without JavaScript.
import { readFile, rm, writeFile } from 'node:fs/promises'
import { build } from 'vite'

const outDir = 'node_modules/.prerender'
await build({ logLevel: 'warn', build: { ssr: 'src/prerender.tsx', outDir, copyPublicDir: false } })
const { html, jsonLd } = await import(new URL(`../${outDir}/prerender.js`, import.meta.url))
await rm(outDir, { recursive: true })

const ROOT = '<div id="root"></div>'
const page = await readFile('dist/index.html', 'utf8')
if (!page.includes(ROOT) || !page.includes('</head>')) throw new Error('dist/index.html has changed: cannot add the page to it.')
await writeFile(
  'dist/index.html',
  page
    .replace('</head>', () => `  <script type="application/ld+json">${jsonLd}</script>\n  </head>`)
    .replace(ROOT, () => `<div id="root">${html}</div>`),
)
console.log('✓ page written into dist/index.html')
