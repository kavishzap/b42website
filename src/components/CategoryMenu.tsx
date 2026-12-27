import { useRef } from 'react'
import { sections } from '../menu'
import { Logo } from './Logo'

function CategoryList({ currentId }: { currentId: string | null }) {
  return (
    <ul className="cats">
      {sections.map(({ id, name }) => (
        <li key={id}>
          <a href={`#${id}`} aria-current={id === currentId ? 'true' : undefined}>
            {name}
          </a>
        </li>
      ))}
    </ul>
  )
}

/** Desktop: panel fixed on the left. */
export function SideMenu({ currentId }: { currentId: string | null }) {
  return (
    <div className="side">
      <nav aria-label="Catégories de la carte">
        <a href="#top" aria-label="Haut de page">
          <Logo />
        </a>
        <CategoryList currentId={currentId} />
      </nav>
    </div>
  )
}

/** Phones: floating button that opens the category list. */
export function MobileMenu({ currentId, visible }: { currentId: string | null; visible: boolean }) {
  const sheet = useRef<HTMLDialogElement>(null)
  const current = sections.find((section) => section.id === currentId)

  return (
    <>
      <button
        id="open"
        type="button"
        className={visible ? 'on' : undefined}
        aria-haspopup="dialog"
        onClick={() => sheet.current?.showModal()}
      >
        <svg viewBox="0 0 20 14" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
          <path d="M1 1h18M1 7h18M1 13h11" />
        </svg>
        <span>{current?.name ?? 'La carte'}</span>
      </button>
      <dialog
        id="sheet"
        ref={sheet}
        aria-labelledby="sheet-title"
        onClick={(event) => {
          // Close on the backdrop, the close button or a category.
          const target = event.target as Element
          if (target === sheet.current || target.closest('a, button')) sheet.current?.close()
        }}
      >
        <header>
          <h2 id="sheet-title">La carte</h2>
          <button type="button" aria-label="Fermer">
            ×
          </button>
        </header>
        <CategoryList currentId={currentId} />
      </dialog>
    </>
  )
}
