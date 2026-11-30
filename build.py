"""Generate index.html and places.txt from places.js. Run: python3 build.py"""
import html, json, re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
ORDER = ["Restaurants", "Bars", "Cafes & Desserts", "Others"]


def load_places():
    src = (ROOT / "places.js").read_text(encoding="utf-8")
    src = re.sub(r"^\s*//.*$", "", src, flags=re.M)
    body = src[src.index("[") : src.rindex("]") + 1]
    body = re.sub(r"^(\s*)(\w+):", r'\1"\2":', body, flags=re.M)
    body = re.sub(r",(\s*[}\]])", r"\1", body)
    return json.loads(body)


def map_links(p):
    q = quote(p.get("mapQuery") or f'{p["name"]} Seoul')
    return (f"https://map.naver.com/p/search/{q}",
            f"https://www.google.com/maps/search/?api=1&query={q}")


def tried_label(p):
    return {True: "Tried", False: "Not tried yet"}.get(p.get("tried"), "")


def grouped(places):
    cats = sorted({p["category"] for p in places},
                  key=lambda c: ORDER.index(c) if c in ORDER else 99)
    for c in cats:
        items = [p for p in places if p["category"] == c]
        items.sort(key=lambda p: p.get("tried") is not True)
        yield c, items


def card(p):
    e = html.escape
    naver, google = map_links(p)
    tag = tried_label(p)
    links = ([f'<a class="ig" href="{e(p["instagram"])}" target="_blank" rel="noopener">Instagram</a>']
             if p.get("instagram") else [])
    if p.get("website"):
        links.append(f'<a href="{e(p["website"])}" target="_blank" rel="noopener">Website</a>')
    links += [f'<a href="{e(naver)}" target="_blank" rel="noopener">Naver Map</a>',
              f'<a href="{e(google)}" target="_blank" rel="noopener">Google Maps</a>']
    return "".join([
        '<div class="card"><h3>', e(p["name"]),
        f'<span class="area">{e(p["area"])}</span>' if p.get("area") else "",
        f'<span class="tag{" yes" if p.get("tried") else ""}">{tag}</span>' if tag else "",
        "</h3>",
        f'<p class="desc">{e(p["desc"])}</p>' if p.get("desc") else "",
        f'<p class="note">{e(p["note"])}</p>' if p.get("note") else "",
        f'<div class="links">{"".join(links)}</div></div>',
    ])


def build_html(places):
    groups = list(grouped(places))
    filters = "".join(
        f'<button class="{"active" if c == "All" else ""}" data-c="{html.escape(c)}">{html.escape(c)}</button>'
        for c in ["All"] + [c for c, _ in groups])
    sections = "\n".join(
        f'<section data-c="{html.escape(c)}"><h2>{html.escape(c)}</h2>{"".join(card(p) for p in items)}</section>'
        for c, items in groups)
    tpl = (ROOT / "template.html").read_text(encoding="utf-8")
    return tpl.replace("{{FILTERS}}", filters).replace("{{LIST}}", sections)


def build_txt(places):
    out = ["SEOUL RECOMMENDATIONS", "",
           '"Our take" is the author\'s own comment. "Tried" = the author went; "Not tried yet" = recommended to them.', ""]
    for c, items in grouped(places):
        out += [f"== {c.upper()} ==", ""]
        for p in items:
            naver, google = map_links(p)
            title = p["name"] + (f' ({p["area"]})' if p.get("area") else "")
            if tried_label(p):
                title += f" [{tried_label(p)}]"
            out.append(title)
            if p.get("desc"):
                out.append(f'  {p["desc"]}')
            if p.get("note"):
                out.append(f'  Our take: {p["note"]}')
            if p.get("instagram"):
                out.append(f'  Instagram: {p["instagram"]}')
            if p.get("website"):
                out.append(f'  Website: {p["website"]}')
            out += [f"  Naver Map: {naver}", f"  Google Maps: {google}", ""]
    return "\n".join(out)


if __name__ == "__main__":
    places = load_places()
    (ROOT / "index.html").write_text(build_html(places), encoding="utf-8")
    (ROOT / "places.txt").write_text(build_txt(places), encoding="utf-8")
    print(f"Built {len(places)} places")
