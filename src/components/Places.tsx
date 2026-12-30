import { useRef } from 'react'
import bar from '../photos/bar-1040.webp'
import barSmall from '../photos/bar-600.webp'
import enseigne from '../photos/enseigne-1040.webp'
import enseigneSmall from '../photos/enseigne-600.webp'
import salle from '../photos/salle-1040.webp'
import salleSmall from '../photos/salle-600.webp'
import terrasse from '../photos/terrasse-1040.webp'
import terrasseSmall from '../photos/terrasse-600.webp'
import { useSideScroll } from '../useSideScroll'
import { Photo } from './Photo'

const PLACES = [
  {
    name: 'La terrasse',
    text: 'Une table au bord du jardin, à l’ombre du palmier.',
    alt: 'Table dressée sur la terrasse en bois du restaurant B42 à Beau Vallon, face au jardin et à un palmier',
    small: terrasseSmall,
    large: terrasse,
  },
  {
    name: 'La salle',
    text: 'De grandes tablées entre les murs de pierre.',
    alt: 'Grande table dressée dans la salle aux murs de pierre',
    small: salleSmall,
    large: salle,
  },
  {
    name: 'Le bar',
    text: 'Un verre sur les tabourets hauts, autour du comptoir en bois.',
    alt: 'Table haute devant le bar et son comptoir en bois, décoré de feuilles tropicales',
    small: barSmall,
    large: bar,
  },
  {
    name: 'L’enseigne',
    text: 'Repérez le palmier vert sur le mur en pierre.',
    alt: 'Enseigne verte B42 Eat, Drink, Chill sur le mur en pierre du restaurant',
    small: enseigneSmall,
    large: enseigne,
  },
]

/** The three places to sit, then the sign. The photos slide sideways while the visitor scrolls down. */
export function Places() {
  const section = useRef<HTMLElement>(null)
  const stage = useRef<HTMLDivElement>(null)
  const track = useRef<HTMLDivElement>(null)
  const pinned = useSideScroll(section, stage, track)

  return (
    <section className={pinned ? 'places pinned' : 'places'} ref={section} aria-labelledby="places-title">
      <div className="stage" ref={stage}>
        <h2 id="places-title">Terrasse, salle ou bar&nbsp;?</h2>
        <div className="rail" ref={track} tabIndex={pinned ? undefined : 0} role="group" aria-label="Photos du restaurant">
          {PLACES.map(({ name, text, alt, small, large }) => (
            <figure key={name}>
              <Photo small={small} large={large} alt={alt} sizes="(max-width: 820px) 80vw, 375px" />
              <figcaption>
                <h3>{name}</h3>
                <p>{text}</p>
              </figcaption>
            </figure>
          ))}
        </div>
      </div>
    </section>
  )
}
