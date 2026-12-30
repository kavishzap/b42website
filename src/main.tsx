import { StrictMode } from 'react'
import { createRoot, hydrateRoot } from 'react-dom/client'
import { App } from './App'
import './styles.css'

const root = document.getElementById('root')!
const app = (
  <StrictMode>
    <App />
  </StrictMode>
)

// The published page is already written in the HTML (see scripts/prerender.mjs); in development it is empty.
if (root.hasChildNodes()) hydrateRoot(root, app)
else createRoot(root).render(app)
