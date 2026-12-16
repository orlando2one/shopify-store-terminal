"""Shopify store terminal.

Serves dashboard.html on http://127.0.0.1:8766
- /snapshot.json : your numbers (sales, orders, visits, stock). Reads snapshot.json;
                   if you have not made one yet, it shows snapshot.example.json (demo data).
- /api/live      : live prices + in-stock flags from your store's public products feed
                   (https://<your-store>.myshopify.com/products.json, no keys needed)
Read-only: nothing here changes the store.
"""
import json
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
# Windows lets two servers share a port when SO_REUSEADDR is on: keep it off so a second copy fails to start.
ThreadingHTTPServer.allow_reuse_address = False
from pathlib import Path

HERE = Path(__file__).resolve().parent
PORT = 8766
SNAPSHOT = HERE / "snapshot.json"
EXAMPLE = HERE / "snapshot.example.json"


def snapshot_path():
    return SNAPSHOT if SNAPSHOT.exists() else EXAMPLE


def store_domain():
    """The store address comes from the "domain" field in your snapshot file."""
    with open(snapshot_path(), encoding="utf-8") as f:
        domain = (json.load(f).get("domain") or "").strip()
    if not domain or domain.startswith("your-store"):
        raise ValueError('set "domain" in snapshot.json to your store, e.g. my-shop.myshopify.com')
    return domain.replace("https://", "").replace("http://", "").strip("/")


def live_products():
    feed = f"https://{store_domain()}/products.json?limit=250"
    req = urllib.request.Request(feed, headers={"User-Agent": "store-terminal/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        data = json.load(r)
    out = []
    for p in data.get("products", []):
        variants = p.get("variants", [])
        out.append({
            "title": p["title"],
            "handle": p["handle"],
            "image": (p.get("images") or [{}])[0].get("src"),
            "price": min(float(v["price"]) for v in variants) if variants else None,
            "variants": [{"name": v["title"], "available": v["available"]} for v in variants],
            "has_description": len((p.get("body_html") or "").strip()) > 80,
            "vendor": p.get("vendor"),
            "zero_weight": all(v.get("grams", 0) == 0 for v in variants),
        })
    return out


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(HERE), **k)

    def do_GET(self):
        if self.path in ("/", ""):
            self.path = "/dashboard.html"
        if self.path.startswith("/snapshot.json") and not SNAPSHOT.exists():
            self.path = "/snapshot.example.json"
        if self.path.startswith("/api/live"):
            try:
                body = json.dumps({"ok": True, "products": live_products()}).encode()
            except Exception as e:  # show the error on the page instead of crashing
                body = json.dumps({"ok": False, "error": str(e)}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body)
            return
        return super().do_GET()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print(f"Store terminal: http://127.0.0.1:{PORT}")
    # 127.0.0.1 = only this computer can open it. Your numbers stay on your PC.
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
