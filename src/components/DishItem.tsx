import { useState } from 'react'
import type { Dish } from '../menu'

const rupees = (price: number) => `Rs\u00a0${price.toLocaleString('fr-FR', { maximumFractionDigits: 2 })}`

/** "Glaces Chocolat" under "Glaces" reads as "Chocolat". */
function shortName(name: string, sectionName: string) {
  const prefix = `${sectionName} `
  return name.toLowerCase().startsWith(prefix.toLowerCase()) ? name.slice(prefix.length) : name
}

export function DishItem({ dish, sectionName }: { dish: Dish; sectionName: string }) {
  const [imageFailed, setImageFailed] = useState(false)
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
          <h3>{name}</h3>
          {dish.price === null ? (
            <span className="price todo">Rs —</span>
          ) : (
            <span className="price">{rupees(dish.price)}</span>
          )}
        </div>
        {french && <p className="desc">{french}</p>}
        {(nameEn || english) && (
          <p className="desc en" lang="en">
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
