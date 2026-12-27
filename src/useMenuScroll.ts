import { useEffect, useState, type RefObject } from 'react'

/** Tracks the section being read, whether the menu is on screen, and fades dishes in. */
export function useMenuScroll(menu: RefObject<HTMLElement | null>) {
  const [currentId, setCurrentId] = useState<string | null>(null)
  const [inMenu, setInMenu] = useState(false)

  useEffect(() => {
    const main = menu.current
    if (!main) return

    const spy = new IntersectionObserver(
      (entries) => {
        for (const { isIntersecting, target } of entries) {
          if (isIntersecting) setCurrentId(target.id)
          else setCurrentId((id) => (id === target.id ? null : id))
        }
      },
      { rootMargin: '-35% 0px -64% 0px' },
    )
    main.querySelectorAll('section').forEach((section) => spy.observe(section))

    const visible = new IntersectionObserver(([entry]) => setInMenu(entry.isIntersecting), {
      rootMargin: '-50% 0px -40% 0px',
    })
    visible.observe(main)

    const reveal = new IntersectionObserver(
      (entries) => {
        for (const { isIntersecting, target } of entries) {
          if (!isIntersecting) continue
          target.classList.add('in')
          reveal.unobserve(target)
        }
      },
      { rootMargin: '0px 0px -6% 0px' },
    )
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      main.classList.add('anim')
      main.querySelectorAll('li').forEach((dish) => reveal.observe(dish))
    }

    return () => [spy, visible, reveal].forEach((observer) => observer.disconnect())
  }, [menu])

  return { currentId, inMenu }
}
