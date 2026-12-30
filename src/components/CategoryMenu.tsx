import { useRef } from 'react'
import { sections, type Service } from '../menu'
import { Logo } from './Logo'

const TITLES: Record<Service, string> = { lunch: 'Lunch menu', dinner: 'Dinner menu' }

type Props = { currentId: string | null; service: Service }

function CategoryList({ currentId, service }: Props) {
  return (
    <ul className="cats">
      {sections
        .filter((section) => section.services.includes(service))
        .map(({ id, name }) => (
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
export function SideMenu({ currentId, service }: Props) {
  return (
    <div className="side">
      <nav aria-label="Catégories de la carte">
        <a href="#top" aria-label="Haut de page">
          <Logo />
        </a>
        <CategoryList currentId={currentId} service={service} />
      </nav>
    </div>
  )
}

/** Phones: floating button that opens the category list. */
export function MobileMenu({ currentId, service, visible }: Props & { visible: boolean }) {
  const sheet = useRef<HTMLDialogElement>(null)
  const current = sections.find((section) => section.id === currentId)

  return (
    <>
      <div className={visible ? 'dock on' : 'dock'}>
        <button id="open" type="button" aria-haspopup="dialog" onClick={() => sheet.current?.showModal()}>
          <span className="icon">
            <svg viewBox="0 0 20 14" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
              <path d="M1 1h18M1 7h18M1 13h11" />
            </svg>
          </span>
          <span className="label">
            <small>{TITLES[service]}</small>
            <span key={current?.id}>{current?.name ?? 'Choisir une catégorie'}</span>
          </span>
          <svg className="chevron" viewBox="0 0 14 8" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
            <path d="M1 7l6-6 6 6" />
          </svg>
        </button>
      </div>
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
          <h2 id="sheet-title">{TITLES[service]}</h2>
          <button type="button" aria-label="Fermer">
            ×
          </button>
        </header>
        <CategoryList currentId={currentId} service={service} />
      </dialog>
    </>
  )
}
