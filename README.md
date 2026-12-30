# B42 Restaurant website

The B42 menu page, built with React, TypeScript and Vite.

## Run it

```bash
npm install
npm run dev
```

`npm run build` writes the finished site to `dist/`, which can be hosted anywhere.

## Change the content

| What | Where |
| --- | --- |
| Address, phone, email, opening hours, social links | `src/data/restaurant.json` |
| Dishes and prices | `src/data/menu.json` |
| Category names and order | `CATEGORIES` in `scripts/import-menu.mjs`, then import again |
| Categories served only at lunch or dinner | `ONLY` in `src/menu.ts` |
| Dishes for several people | `SERVES` in `src/menu.ts` |
| Google title and description | `index.html` |
| Facts for Google (address, hours, prices) | Built from `src/data/restaurant.json` and the menu by `src/seo.ts` |
| Colours and layout | `src/styles.css` |

Empty opening hours show "À compléter". Empty WhatsApp and social links are hidden.
Dishes with no price show "Rs —".

## Import the menu from the back office

Export `menu_items` as CSV or JSON, then:

```bash
npm run import-menu -- ~/Downloads/menu_items_rows.csv
```

This replaces `src/data/menu.json`. It leaves out the drinks category (Boissons) and the
`manufactured_price` column, which is the restaurant's cost and must stay private.
