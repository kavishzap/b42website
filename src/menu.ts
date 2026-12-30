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

export type Service = 'lunch' | 'dinner'

export type Section = { id: string; name: string; services: Service[]; note?: { fr: string; en: string }; setPrice?: number; dishes: Dish[] }

/** Shown under the category title. Kept here so that a menu import does not remove it. */
const NOTES: Record<string, Section['note']> = {
  '7124ae11-e8ba-41d7-b2f3-e795f6d523f6': { fr: '3 boules', en: '3 scoops' }, // Glaces
  '2d7d31c5-aeb5-4b38-b4fe-3a6980d30d51': { fr: 'Jusqu’à 12 ans. Un plat au choix + une glace', en: 'Up to 12 years old. One dish of your choice + one ice cream' }, // Les petits gourmands
}

/**
 * Set menus: one price beside the category title, and none beside each dish.
 * Kept here so that a menu import does not remove it.
 */
const SET_PRICES: Record<string, number> = {
  '2d7d31c5-aeb5-4b38-b4fe-3a6980d30d51': 395, // Les petits gourmands: one dish and one ice cream
}

/**
 * Categories served at only one time of day. Any category not listed is served at both.
 * Kept here so that a menu import does not remove it.
 */
const ONLY: Record<string, Service> = {
  '3c8a0517-60ec-40a5-b71a-3ffef76dcdde': 'dinner', // Starters / Entrées
  'ef8bec2e-1a52-41b6-b9b1-37dceee2e5ce': 'lunch', // Salades
  'dacec9be-da8f-4e4f-837c-a7d75024183e': 'lunch', // Nos crêpes
  'ca26b836-92d0-450e-bc69-fb737ba0610c': 'lunch', // Nos gâteaux
  '7f011afc-8dc8-4167-b782-1680cd334055': 'lunch', // Poke bowls
  '3d3889c0-1e9a-4cdd-946c-65de28818e70': 'lunch', // Sandwiches
}

/** Dishes to share, with the number of people. Kept here so that a menu import does not remove it. */
export const SERVES: Record<string, number> = {
  'a643974b-462a-4f59-a3a8-bc24523fd0d5': 2, // L’Assiette du Pêcheur
}

const SUSHI = { fr: 'Hiro Sushi (8 pièces)', en: '8 pieces' }

/** A small label beside the name, saying what kind of dish it is and how many pieces. Kept here so that a menu import does not remove it. */
export const KINDS: Record<string, { fr: string; en: string }> = {
  'a37a9145-88f7-4236-bd2d-e7958c31212b': SUSHI, // Tropical Roll
  'b1c693fe-58b6-42c9-b42d-9d3ca7542bf8': SUSHI, // Salmon Fresh Roll
  'fa20b115-af06-400a-82a0-e68a6840097c': SUSHI, // Mauritian Tuna Roll
}

const items: Dish[] = data.items

export const sections: Section[] = data.categories
  .map((category, i) => ({
    id: `cat-${i}`,
    name: category.name,
    note: NOTES[category.id],
    setPrice: SET_PRICES[category.id],
    services: ONLY[category.id] ? [ONLY[category.id]] : (['lunch', 'dinner'] as Service[]),
    dishes: items.filter((dish) => dish.category_id === category.id),
  }))
  .filter((section) => section.dishes.length > 0)

/** Lunch opens first, unless the link points to a category served only at dinner. */
export const firstService = (hash: string): Service =>
  sections.find((section) => `#${section.id}` === hash)?.services[0] ?? 'lunch'
