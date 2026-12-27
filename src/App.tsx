import { useRef } from 'react'
import { MobileMenu, SideMenu } from './components/CategoryMenu'
import { DishItem } from './components/DishItem'
import { Footer } from './components/Footer'
import { Hero } from './components/Hero'
import { LogoSprite } from './components/Logo'
import { sections } from './menu'
import { useMenuScroll } from './useMenuScroll'

export function App() {
  const menu = useRef<HTMLElement>(null)
  const { currentId, inMenu } = useMenuScroll(menu)

  return (
    <>
      <LogoSprite />
      <Hero />
      <div className="page">
        <SideMenu currentId={currentId} />
        <main id="menu" ref={menu}>
          {sections.map((section) => (
            <section key={section.id} id={section.id}>
              <h2>{section.name}</h2>
              {section.note && (
                <p className="section-note">
                  {section.note.fr} <i lang="en">/ {section.note.en}</i>
                </p>
              )}
              <ul>
                {section.dishes.map((dish) => (
                  <DishItem key={dish.id} dish={dish} sectionName={section.name} />
                ))}
              </ul>
            </section>
          ))}
        </main>
      </div>
      <MobileMenu currentId={currentId} visible={inMenu} />
      <Footer />
    </>
  )
}
