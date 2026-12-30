import { StrictMode } from 'react'
import { renderToString } from 'react-dom/server'
import { App } from './App'
import bar from './photos/bar-1040.webp'
import salle from './photos/salle-1040.webp'
import terrasse from './photos/terrasse-1040.webp'
import { structuredData } from './seo'

/** Used by scripts/prerender.mjs to write the whole page into index.html. */
export const html = renderToString(
  <StrictMode>
    <App />
  </StrictMode>,
)

export const jsonLd = JSON.stringify(structuredData([terrasse, salle, bar])).replace(/</g, '\\u003c')
