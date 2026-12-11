#!/usr/bin/env python3
"""Downloads texts from Sefaria's public export and builds the static site into ./site"""
import json, os, re, shutil, urllib.request, urllib.parse

BASE = "https://storage.googleapis.com/sefaria-export/json/"
# To add a book, add a row. kind: "tanakh" (chapters/verses) or "talmud" (dapim/amudim)
BOOKS = [
    {"id": "genesis", "title": "Bereshis", "kind": "tanakh", "path": "Tanakh/Torah/Genesis"},
    {"id": "berakhot", "title": "Maseches Berakhos", "kind": "talmud", "path": "Talmud/Bavli/Seder Zeraim/Berakhot"},
]

def fetch(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.load(r)

def clean(s):
    s = re.sub(r"<sup[^>]*>.*?</sup>", "", s, flags=re.S)
    s = re.sub(r'<i class="footnote">.*?</i>', "", s, flags=re.S)
    s = re.sub(r"<(b|i|big|small|br)\b[^>]*>", r"<\1>", s)
    s = re.sub(r"<(?!/?(?:b|i|big|small|br)>)[^>]+>", "", s)
    return s.strip()

def sections(text, kind):
    if kind == "talmud":
        start = 0 if (len(text) > 1 and not text[0] and not text[1]) else 2  # index 0 = 1a, else list begins at 2a
        return [("%d%s" % ((i + start) // 2 + 1, "ab"[(i + start) % 2]), seg) for i, seg in enumerate(text) if seg]
    return [(str(i + 1), seg) for i, seg in enumerate(text) if seg]

def build_book(b):
    folder = urllib.parse.quote(b["path"])
    res = {}
    for lang in ("Hebrew", "English"):
        res[lang] = fetch(BASE + folder + "/" + lang + "/merged.json")["text"]
    he = dict(sections(res["Hebrew"], b["kind"]))
    en = dict(sections(res["English"], b["kind"]))
    labels = sorted(set(he) | set(en), key=lambda x: (int(re.match(r"\d+", x).group()), x[-1]))
    secs = [{"label": l, "he": [clean(x) for x in he.get(l, [])], "en": [clean(x) for x in en.get(l, [])]} for l in labels]
    return {"id": b["id"], "title": b["title"], "kind": b["kind"], "sections": secs}

def main():
    os.makedirs("site/data", exist_ok=True)
    shutil.copy("index.html", "site/index.html")
    index = []
    for b in BOOKS:
        data = build_book(b)
        with open("site/data/%s.json" % b["id"], "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        index.append({"id": b["id"], "title": b["title"], "kind": b["kind"]})
        print("built", b["id"], len(data["sections"]), "sections")
    with open("site/data/index.json", "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False)

if __name__ == "__main__":
    main()
