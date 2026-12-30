import { useLayoutEffect, useState, type RefObject } from 'react'

/**
 * Holds the section on screen and slides its photos sideways as the visitor scrolls down.
 * Visitors who prefer less motion keep a normal gallery they can swipe.
 */
export function useSideScroll(
  section: RefObject<HTMLElement | null>,
  stage: RefObject<HTMLElement | null>,
  track: RefObject<HTMLElement | null>,
) {
  const [pinned, setPinned] = useState(() => !matchMedia('(prefers-reduced-motion: reduce)').matches)

  useLayoutEffect(() => {
    const motion = matchMedia('(prefers-reduced-motion: reduce)')
    const update = () => setPinned(!motion.matches)
    motion.addEventListener('change', update)
    return () => motion.removeEventListener('change', update)
  }, [])

  useLayoutEffect(() => {
    const outer = section.current
    const inner = stage.current
    const row = track.current
    if (!pinned || !outer || !inner || !row) return

    let distance = 0
    let pinTop = 0 // Where the section stops on screen; negative when it is taller than the screen.
    let frame = 0
    const move = () => {
      frame = 0
      const progress = distance ? Math.min(1, Math.max(0, (pinTop - outer.getBoundingClientRect().top) / distance)) : 0
      row.style.transform = `translate3d(${-progress * distance}px,0,0)`
    }
    const onScroll = () => {
      frame ||= requestAnimationFrame(move)
    }
    const measure = () => {
      distance = Math.max(0, row.scrollWidth - document.documentElement.clientWidth)
      outer.style.setProperty('--distance', `${distance}px`)
      outer.style.setProperty('--stage', `${inner.offsetHeight}px`)
      pinTop = parseFloat(getComputedStyle(inner).top) || 0
      move()
    }

    measure()
    const resize = new ResizeObserver(measure)
    resize.observe(row)
    resize.observe(inner)
    resize.observe(document.documentElement)
    window.addEventListener('scroll', onScroll, { passive: true })
    window.addEventListener('resize', measure)
    return () => {
      cancelAnimationFrame(frame)
      resize.disconnect()
      window.removeEventListener('scroll', onScroll)
      window.removeEventListener('resize', measure)
      row.removeAttribute('style')
      outer.removeAttribute('style')
    }
  }, [pinned, section, stage, track])

  return pinned
}
