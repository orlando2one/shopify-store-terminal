# Shopify Store Terminal

A one-page dashboard for a small Shopify store: sales and visit numbers, live product prices and stock,
a "fix first" list, a Meta ads table, and notes on winning ads. It runs on your own PC and changes nothing in your store.

**This repo holds only the code and demo numbers.** Your real numbers go in `snapshot.json`, which stays on
your computer and is never uploaded (it is listed in `.gitignore`).

## What you need

- Windows (Mac/Linux works too, see step 4)
- Python 3 from <https://www.python.org/downloads/> (tick "Add Python to PATH" when installing)
- A Shopify store

## Quick start (Windows)

Needs [Python 3](https://www.python.org/downloads/). No packages, no API keys.

1. Clone: `git clone https://github.com/<you>/shopify-store-terminal` (or **Code**, **Download ZIP**)
2. Run: double-click `start_terminal.bat`. It opens http://127.0.0.1:8766 with demo numbers.
3. Make it yours: edit `snapshot.json` (created on first run): store name, `domain`, and your numbers. Press **Reload**.

On Mac/Linux: `cp snapshot.example.json snapshot.json`, then `python3 server.py`.

## Step by step (more detail)

1. Click the green **Code** button on this page, then **Download ZIP**. Unzip it anywhere, for example `Documents\store-terminal`.
2. In that folder, copy `snapshot.example.json` and rename the copy to `snapshot.json`.
3. Open `snapshot.json` in Notepad and change:
   - `"store"`: your store name, for example `"My Shop"`
   - `"domain"`: your store address, for example `"my-shop.myshopify.com"` (Shopify admin, Settings, Domains)
   - the numbers under `last30`, `all_time`, `orders` and `inventory`, copied from Shopify admin (Analytics and Orders)
4. Double-click `start_terminal.bat`. The dashboard opens at <http://127.0.0.1:8766>.
   On Mac/Linux run `python3 server.py` and open that address.

Product prices and stock come live from your store's public product list. No password or API key is needed.
Everything else shows what you typed into `snapshot.json`. Update it whenever you want fresh numbers, then press **Reload**.

## Optional sections

All of these live in `snapshot.json`. Leave them as they are if you do not use them.

- `fixes`: your to-do list, shown in order
- `pricing.break_even_cost_per_sale`: the most you can pay Meta per sale and still make money
- `meta_live.rows`: one row per ad (spend, clicks, add to cart, checkout, purchases, Shopify orders, revenue)
- `ad_research`: ads you want to learn from, patterns, and your own video scripts

## Can I open it from my phone or another computer?

GitHub only stores the code. It does not run it.

- The full dashboard runs on the PC where `server.py` is running, at `127.0.0.1`, which only that PC can open. This keeps your numbers private.
- GitHub Pages can show a **demo** of the page with the example numbers (no live prices, no real data). Do not put real numbers in a public repo or on GitHub Pages: anyone with the link can see them.
- To see your own real numbers from anywhere, you would need a host with a login. That is extra work and not part of this repo.

## Keep your data private

Never commit or upload: `snapshot.json`, backups of it, ad videos, logos, or any ad account IDs, pixel IDs, keys or tokens.
The `.gitignore` file blocks the usual ones, but check before you upload anything.
