import { useState } from 'react'
import { KINDS, SERVES, type Dish } from '../menu'

export const rupees = (price: number) => `Rs\u00a0${price.toLocaleString('fr-FR', { maximumFractionDigits: 2 })}`

/** "Glaces Chocolat" under "Glaces" reads as "Chocolat". */
function shortName(name: string, sectionName: string) {
  const prefix = `${sectionName} `
  return name.toLowerCase().startsWith(prefix.toLowerCase()) ? name.slice(prefix.length) : name
}

export function DishItem({ dish, sectionName, hidePrice }: { dish: Dish; sectionName: string; hidePrice?: boolean }) {
  const [imageFailed, setImageFailed] = useState(false)
  const serves = SERVES[dish.id]
  const kind = KINDS[dish.id]
  const name = shortName(dish.name, sectionName)
  const nameEn = dish.name_en.toLowerCase() === name.toLowerCase() ? '' : dish.name_en
  const [french, ...rest] = dish.description
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)
  const english = rest.join(' ')

  return (
    <li>
      {dish.image && !imageFailed && (
        <img src={dish.image} alt="" loading="lazy" onError={() => setImageFailed(true)} />
      )}
      <div className={dish.is_available ? 'txt' : 'txt off'}>
        <div className="row">
          <h3>
            {name}
            {kind && <span className="kind">{kind.fr}</span>}
          </h3>
          {hidePrice ? null : dish.price === null ? (
            <span className="price todo">Rs —</span>
          ) : (
            <span className="price">{rupees(dish.price)}</span>
          )}
        </div>
        {serves && (
          <p className="serves">
            <svg viewBox="0 0 24 20" fill="currentColor" aria-hidden="true">
              <circle cx="8" cy="5.5" r="3.5" />
              <path d="M1 18a7 7 0 0 1 14 0Z" />
              <circle cx="17" cy="6.5" r="3" />
              <path d="M16.9 18H23a6 6 0 0 0-8.3-5.5A9 9 0 0 1 16.9 18Z" />
            </svg>
            Pour {serves} personnes <i lang="en">/ For {serves} people</i>
          </p>
        )}
        {french && <p className="desc">{french}</p>}
        {(nameEn || english) && (
          <p className="desc en" lang="en">
            {kind && <b>{kind.en}. </b>}
            {nameEn && <b>{nameEn}</b>}
            {nameEn && english && '. '}
            {english}
          </p>
        )}
        {!dish.is_available && <span className="tag">Épuisé</span>}
      </div>
    </li>
  )
}
