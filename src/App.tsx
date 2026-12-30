import { useEffect, useLayoutEffect, useRef, useState } from 'react'
import { flushSync } from 'react-dom'
import { MobileMenu, SideMenu } from './components/CategoryMenu'
import { DishItem, rupees } from './components/DishItem'
import { Footer } from './components/Footer'
import { Hero } from './components/Hero'
import { LogoSprite } from './components/Logo'
import { Places } from './components/Places'
import { ServiceSwitch } from './components/ServiceSwitch'
import { firstService, sections, type Service } from './menu'
import { useMenuScroll } from './useMenuScroll'

export function App() {
  const menu = useRef<HTMLElement>(null)
  const [service, setService] = useState<Service>('lunch')
  const { currentId, inMenu } = useMenuScroll(menu)

  /** A link to a category served only at dinner opens the dinner menu, then goes to that category. */
  const linked = useRef('')
  useLayoutEffect(() => {
    const { hash } = window.location
    if (firstService(hash) === 'lunch') return
    linked.current = hash.slice(1)
    setService('dinner')
  }, [])
  useEffect(() => {
    if (service !== 'dinner' || !linked.current) return
    document.getElementById(linked.current)?.scrollIntoView({ behavior: 'instant' })
    linked.current = ''
  }, [service])

  /** Categories appear or disappear, so a visitor already in the menu goes back to its start. */
  const changeService = (next: Service) => {
    flushSync(() => setService(next))
    const top = menu.current?.offsetTop ?? 0
    if (window.scrollY > top) window.scrollTo({ top, behavior: 'instant' })
  }

  return (
    <>
      <LogoSprite />
      <Hero />
      <Places />
      <div className="page">
        <SideMenu currentId={currentId} service={service} />
        <main id="menu" ref={menu}>
          <ServiceSwitch value={service} onChange={changeService} />
          {sections.map((section) => (
            <section key={section.id} id={section.id} hidden={!section.services.includes(service)}>
              {section.setPrice ? (
                <h2 className="set">
                  {section.name} <span className="price">{rupees(section.setPrice)}</span>
                </h2>
              ) : (
                <h2>{section.name}</h2>
              )}
              {section.note && (
                <p className="section-note">
                  {section.note.fr} <i lang="en">/ {section.note.en}</i>
                </p>
              )}
              <ul>
                {section.dishes.map((dish) => (
                  <DishItem key={dish.id} dish={dish} sectionName={section.name} hidePrice={!!section.setPrice} />
                ))}
              </ul>
            </section>
          ))}
        </main>
      </div>
      <MobileMenu currentId={currentId} service={service} visible={inMenu} />
      <Footer />
    </>
  )
}
