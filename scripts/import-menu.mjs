// Puts the menu_items export (CSV or JSON) into src/data/menu.json.
//   npm run import-menu -- menu_items_rows.csv [menu_categories_rows.csv]
// The second file is optional and supplies the real category names and order.
import { readFileSync, writeFileSync } from 'node:fs'

// Names and order from menu_categories (display_order). Edit here, then import again.
const CATEGORIES = {
  '3c8a0517-60ec-40a5-b71a-3ffef76dcdde': 'Starters / Entrées',
  'ef8bec2e-1a52-41b6-b9b1-37dceee2e5ce': 'Salades',
  'f973f111-1b1a-4e05-b83c-23af3e868220': 'Plats principaux',
  'fcaacd1a-ea55-455d-b1c1-a8821ccc7511': 'Desserts',
  '7124ae11-e8ba-41d7-b2f3-e795f6d523f6': 'Glaces',
  '2d7d31c5-aeb5-4b38-b4fe-3a6980d30d51': 'Les petits gourmands du B42',
  'dacec9be-da8f-4e4f-837c-a7d75024183e': 'Nos crêpes',
  'ca26b836-92d0-450e-bc69-fb737ba0610c': 'Nos gâteaux',
  '41e481c4-8ca1-4f4f-857d-5b6752b7261d': 'Tapas | À partager',
  '7f011afc-8dc8-4167-b782-1680cd334055': 'Poke bowls',
  '33e339d1-2535-4268-bb05-695f8fb3c94f': 'Sorbets',
  '3d3889c0-1e9a-4cdd-946c-65de28818e70': 'Sandwiches',
}
const EXCLUDED = new Set(['e6bc43d7-20fd-4849-b10c-8d0facd0f748'])
const output = new URL('../src/data/menu.json', import.meta.url)

function parseCsv(path) {
  const s = readFileSync(path, 'utf8').replace(/^\uFEFF/, '')
  if (s.trimStart().startsWith('[')) return JSON.parse(s)
  const rows = []
  let row = [], cell = '', quoted = false
  for (let i = 0; i < s.length; i++) {
    const c = s[i]
    if (quoted) {
      if (c !== '"') cell += c
      else if (s[i + 1] === '"') { cell += '"'; i++ }
      else quoted = false
    } else if (c === '"') quoted = true
    else if (c === ',') { row.push(cell); cell = '' }
    else if (c === '\n') { row.push(cell.replace(/\r$/, '')); rows.push(row); row = []; cell = '' }
    else cell += c
  }
  if (cell || row.length) { row.push(cell.replace(/\r$/, '')); rows.push(row) }
  const [head, ...body] = rows
  return body.filter(r => r.length === head.length).map(r => Object.fromEntries(head.map((h, i) => [h, r[i]])))
}
const text = v => (v && v !== 'null' ? v.trim() : '')
const isTrue = v => /^(t|true|1)$/i.test(String(v ?? ''))

const [itemsCsv, categoriesCsv] = process.argv.slice(2)
if (!itemsCsv) { console.error('Usage: npm run import-menu -- menu_items_rows.csv [menu_categories_rows.csv]'); process.exit(1) }

const all = parseCsv(itemsCsv)
for (const col of ['id', 'name', 'category_id', 'price']) {
  if (!all.length || !(col in all[0])) { console.error(`Column "${col}" not found, nothing changed.`); process.exit(1) }
}
// Only these columns are published: manufactured_price (cost) must stay private.
// Oldest first, which is the order the dishes were entered in.
const items = all.filter(r => !EXCLUDED.has(r.category_id))
  .sort((a, b) => String(a.created_at ?? '').localeCompare(String(b.created_at ?? ''))).map(r => ({
  id: r.id, name: text(r.name), name_en: text(r.name_en), description: text(r.description),
  category_id: r.category_id, price: Number(r.price) > 0 ? Number(r.price) : null, image: text(r.image) || null,
  is_available: !('is_available' in r) || isTrue(r.is_available),
}))

const ids = [...new Set(items.map(i => i.category_id))]

let categories
if (categoriesCsv) {
  const rows = new Map(parseCsv(categoriesCsv).map(r => [r.id, r]))
  categories = ids.map(id => ({ id, name: text(rows.get(id)?.name) || 'Autres plats', order: Number(rows.get(id)?.display_order ?? 999) }))
    .sort((a, b) => a.order - b.order).map(({ id, name }) => ({ id, name }))
} else {
  // The items file has no category names, so they come from CATEGORIES above.
  const order = Object.keys(CATEGORIES)
  const rank = id => (order.indexOf(id) + 1) || 999
  categories = ids.map(id => ({ id, name: CATEGORIES[id] ?? 'Autres plats' })).sort((a, b) => rank(a.id) - rank(b.id))
}

writeFileSync(output, JSON.stringify({ categories, items }, null, 2) + '\n')
console.log(`${items.length} dishes imported, ${all.length - items.length} excluded.`)
for (const c of categories) console.log(`  ${c.name}: ${items.filter(i => i.category_id === c.id).length}  (${c.id})`)
