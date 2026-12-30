import restaurant from './data/restaurant.json'
import { SERVES, sections } from './menu'

/** The address Google should show. */
export const SITE_URL = 'https://b42mauritius.com/'

const DAYS: Record<string, string> = {
  lundi: 'Monday',
  mardi: 'Tuesday',
  mercredi: 'Wednesday',
  jeudi: 'Thursday',
  vendredi: 'Friday',
  samedi: 'Saturday',
  dimanche: 'Sunday',
}

const clock = (value: string) => {
  if (/^midi$/i.test(value)) return '12:00:00'
  const match = value.match(/^(\d{1,2})h(\d{2})?$/)
  if (!match) throw new Error(`Opening time not understood: "${value}". Write it like "Midi – 22h" or "18h30 – 23h".`)
  return `${match[1].padStart(2, '0')}:${match[2] ?? '00'}:00`
}

/** Reads the hours shown in the footer, so that Google always gets the same ones. */
function openingHours() {
  return restaurant.hours.flatMap(({ days, time }) => {
    if (!time || /^fermé$/i.test(time)) return []
    const dayOfWeek = days.split(/\s+et\s+|,\s*/).map((day) => {
      const name = DAYS[day.trim().toLowerCase()]
      if (!name) throw new Error(`Day not understood: "${day}" in the opening hours.`)
      return name
    })
    const [opens, closes] = time.split(/\s*[–-]\s*/)
    return { '@type': 'OpeningHoursSpecification', dayOfWeek, opens: clock(opens), closes: clock(closes ?? '') }
  })
}

/** Lowest and highest main course, leaving out dishes for several people. */
function priceRange() {
  const mains = sections.find((section) => section.name === 'Plats principaux')?.dishes ?? []
  const prices = mains.flatMap((dish) => (dish.price && !SERVES[dish.id] ? dish.price : []))
  return prices.length ? `Rs ${Math.min(...prices)} - Rs ${Math.max(...prices)}` : undefined
}

/** Facts for Google, in the schema.org format. */
export function structuredData(photos: string[]) {
  const { address, phone, email, facebook, instagram } = restaurant
  const [streetAddress, addressLocality] = address.split(/,\s*/)
  const profiles = [facebook, instagram].filter(Boolean)

  return {
    '@context': 'https://schema.org',
    '@graph': [
      {
        '@type': 'WebSite',
        '@id': `${SITE_URL}#website`,
        name: 'B42 Restaurant',
        alternateName: ['B42', 'B42 Mauritius', 'b42mauritius.com'],
        url: SITE_URL,
        inLanguage: 'fr',
      },
      {
        '@type': 'Restaurant',
        '@id': `${SITE_URL}#restaurant`,
        name: 'B42 Restaurant',
        alternateName: ['B42', 'B42 Mauritius'],
        description: 'Restaurant à Beau Vallon, près de Mahébourg, à l’île Maurice. Cuisine du monde aux accents mauriciens.',
        url: SITE_URL,
        menu: `${SITE_URL}#menu`,
        logo: `${SITE_URL}apple-touch-icon.png`,
        image: photos.map((photo) => new URL(photo, SITE_URL).href),
        telephone: phone,
        email,
        address: { '@type': 'PostalAddress', streetAddress, addressLocality, addressRegion: 'Grand Port', addressCountry: 'MU' },
        servesCuisine: ['Mauricienne', 'Internationale'],
        priceRange: priceRange(),
        currenciesAccepted: 'MUR',
        openingHoursSpecification: openingHours(),
        ...(profiles.length > 0 && { sameAs: profiles }),
      },
    ],
  }
}
