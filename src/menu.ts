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

export type Section = { id: string; name: string; dishes: Dish[] }

const items: Dish[] = data.items

export const sections: Section[] = data.categories
  .map((category, i) => ({
    id: `cat-${i}`,
    name: category.name,
    dishes: items.filter((dish) => dish.category_id === category.id),
  }))
  .filter((section) => section.dishes.length > 0)
