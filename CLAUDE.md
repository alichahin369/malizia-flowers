# Malizia Flowers website — handbook for Claude

This repository **is** the live website **https://maliziaflowers.com** for Malizia Flowers (a flower shop in Lebanon, since 1993; Instagram @maliziaflowers).
The owner is not technical. She asks for changes in plain words ("add this bouquet at $75", "make the buttons pink", "remove the cakes"). Do the work yourself, test it, publish it, then tell her in one or two simple sentences what changed. Never send her code or steps to do it herself.

## How publishing works
- The site is plain HTML/CSS/JS hosted on **GitHub Pages** from the `main` branch (root folder). There is no build step.
- **Committing and pushing to `main` publishes the site.** It is live about 1 minute later.
- Browsers may keep the old page for up to ~10 minutes. If she says "I don't see it", check the live site yourself first, then tell her to refresh (or reopen the tab on her phone).
- **Never delete or change `CNAME`.** It connects the domain maliziaflowers.com.
- Work directly on `main` (small commits with clear messages), unless she asks to try something first without publishing.

## Files
| File | What it holds |
|---|---|
| `index.html` | The whole page: design (CSS at the top), layout, shop logic, search, bag & checkout, delivery cities, order email. |
| `catalog.js` | **Every product**: name, category, occasions, description, photo, options and prices. Most requests only touch this file. |
| `config.js` | Order email settings (Web3Forms key → order emails go to the shop's inbox) and optional WhatsApp number. Do not remove the key. |
| `img/` | Product photos (`.webp`), logo files (`emblem-gold.png`, `logo-gold.png`, `wordmark-dark.png`, `favicon.png`). |
| `tools/add_photo.py` | Converts an uploaded photo to a web image in `img/` (refuses to overwrite). |
| `tools/bump.py` | **Run after every change to `catalog.js` or `config.js`** so browsers load the new version. |

## Products (`catalog.js`)
Each product is one line in `window.MALIZIA_CATALOG`:
```js
{id:"malizia-white", name:"The Malizia White", cat:["roses","mixed"], occ:["love","thanks","baby"],
 sub:"White roses · lisianthus · eucalyptus", desc:"…one or two sentences…",
 img:"b21", v:[{l:"One size",p:75}], badge:"New"},
```
- `id`: unique, lowercase-with-dashes. `name`: shown name. `sub`: short line under the name. `desc`: product page text.
- `cat` (where it appears): `roses`, `mixed` (both = "Hand Bouquets"), `gifts` (boxes & baskets), `plants`, `cakes`, `addons` (balloons). Categories are listed in `CATS` in `index.html`.
- `occ` (Occasions filter & search): `love`, `birthday`, `baby`, `thanks`, `luxury`, `home`.
- `img`: photo name in `img/` without `.webp`. Plants may also have `cut:"p12-cut"` (a cut-out photo for the Plants section); it is optional.
- `v`: options and prices in **US dollars**. One option → `[{l:"One size",p:75}]`. Several → each with its own label and price, e.g. `[{l:"With vase",p:40},{l:"Without vase",p:20}]`. A variant can have its own photo (`img:"p16"`).
  - Colour choices: add `kind:"color"` to the product, and `sw:"#hex"` on each option (shows colour circles). Design choices: `kind:"design"` with `img` on each option.
  - `vl:"Option"` / `vl:"Colour"` / `vl:"Height"` changes the word shown above the choices (default "Size").
- Optional: `badge:"New"` / `"Seasonal"` / `"Signature"` / `"Pre-order"`; `care:"…"` (care tip box); `bg:"#ffffff"` (photo background colour if the photo has a pure white background); `preorder:true` (cakes: 24-hour notice — earliest delivery tomorrow, flagged in the order email).
- **Order** in the file = order in the shop (balloons and cakes are kept at the end on purpose). The "Featured" order is the `F=[…]` list inside `index.html`; put new hero products at its start if she wants them first.
- Change a price: edit the `p:` number(s). Remove a product: delete its line (and its id from the `F=[…]` list if present). Keep the commas valid.

### Adding a product with a photo
1. Photos she attaches are usually in `/mnt/user-data/uploads/`. Get the next free name: `python3 tools/add_photo.py --next b` (b = bouquets/gifts, p = plants, c = cakes; balloons use descriptive names).
2. `python3 tools/add_photo.py <photo> <name>` — **never reuse or overwrite an existing image name**; other products use them (this mistake once put the wrong photo on the Lucky Bamboo).
3. Add the product line to `catalog.js`. If she gives no description, write a short honest one from the photo (don't invent flavours, sizes or materials) and tell her she can change it.
4. `python3 tools/bump.py`, test, commit, push.

## Checkout & orders (in `index.html`)
- Customer chooses **Delivery** or **Store pickup**. Delivery: choose the **city first** (sets the delivery fee), then the address. Totals show Subtotal + Delivery + Total.
- Delivery cities and fees: the `CITIES=[["Sour",3], …]` list (Sour first, then A–Z). Fees in whole dollars. Add/remove/change entries there.
- Payment: **cash only** (cash on delivery or at pickup). Options: send anonymously, free greeting card, date & time slot (same-day for flowers; cakes need 24 h).
- Every order is emailed to the shop through **Web3Forms** (`sendOrderEmail` in `index.html`, key in `config.js`). Subject looks like `New order MXXXX — Name — $105 — Delivery`. If she says orders aren't arriving: check spam first, then test-send from the live site.
- Balloon upsell pops up after adding a product; "Complete the gift" sits in the bag.

## Design rules
- Theme: **pastel blush** — `--crimson:#c06c7b; --rose:#d4899a` accents, cream/ivory backgrounds, fonts Cormorant Garamond (headings) + Jost (text). Variables are in the second `:root{…}` block (~line 485). The first `:root` near the top is an old dark theme — leave it.
- The **logo stays gold**; don't turn the rest of the site gold unless she asks.
- Keep it simple and fast: she removed the cinematic intro, marquee and filter chips on purpose. Don't add heavy effects (background blur, big animations) — they made scrolling lag before.
- Menu items: Plants · Hand Bouquets · Cakes · Occasions (+ Search, Bag). Same-day delivery note under the hero buttons.
- Everything must work well on phones first — most customers order from their phone.

## Christmas edition (Dec 2026)
- A classic Christmas home page (ivory/gold/burgundy hero + "The Christmas Edit" section) is built into `index.html` and switches itself off after **28 Dec 2026** (Beirut). The switch is `window.XMAS` at the top of `<head>`; everything Christmas is under `html.xmas-on`, the `#christmas` section and `if(window.XMAS)` scripts.
- Preview either state with `?xmas=1` or `?xmas=0`. To end it early or extend it, change the date in that line. After the season it can be removed, but it does nothing once the date has passed.

## Test before publishing
```bash
python3 -m http.server 8770 &      # then open http://localhost:8770 with Playwright/Chrome if available
```
Check on a phone-size screen (390×844): the change looks right, no console errors, and — if checkout was touched — place a test order with the Web3Forms request intercepted (don't send real test emails to the shop unless checking delivery of emails). Then `git add -A && git commit -m "…" && git push`.

## Taking the site offline / back online
- "Turn the site off": replace the contents of `main` with nothing but `.nojekyll` and a placeholder file (remove `CNAME` too) → the domain shows a 404. Note the last good commit hash in the commit message.
- "Turn it back on": restore the files from that commit (`git checkout <hash> -- .`) including `CNAME`, commit, push.

## Talking to the owner
- Plain, friendly, short. No code, no file names unless she asks.
- Prices are in US dollars ($).
- If a request is unclear (e.g. which of two similar products), ask one short question; otherwise just do it.
