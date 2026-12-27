import data from './data/menu.json'

export type Dish = {
  id: string
  name: string
  name_en: string
  /** French on the first line, then English. */
  description: string
  category_id: string
  /** Null when the restaurant has not set a price yet. */
  price: number | null
  image: string | null
  is_available: boolean
}

export type Section = { id: string; name: string; note?: { fr: string; en: string }; dishes: Dish[] }

/** Shown under the category title. Kept here so that a menu import does not remove it. */
const NOTES: Record<string, Section['note']> = {
  '7124ae11-e8ba-41d7-b2f3-e795f6d523f6': { fr: '3 boules', en: '3 scoops' }, // Glaces
}

const items: Dish[] = data.items

export const sections: Section[] = data.categories
  .map((category, i) => ({
    id: `cat-${i}`,
    name: category.name,
    note: NOTES[category.id],
    dishes: items.filter((dish) => dish.category_id === category.id),
  }))
  .filter((section) => section.dishes.length > 0)
