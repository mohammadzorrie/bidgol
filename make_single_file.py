"""Run:  python make_single_file.py   ->  creates bidgol.html, one file you can send."""
import base64, mimetypes, pathlib, re, urllib.request
here = pathlib.Path(__file__).resolve().parent
html = (here / "index.html").read_text(encoding="utf-8")
posts = (here / "products.js").read_text(encoding="utf-8")
html = html.replace('<script src="products.js"></script>', "<script>\n" + posts + "\n</script>")

def uri(raw, kind):
    return f"data:{kind};base64," + base64.b64encode(raw).decode()

def embed(m):
    path = m[1]
    try:
        if path.startswith("http"):
            req = urllib.request.Request(path, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return '"' + uri(r.read(), r.headers.get_content_type()) + '"'
        kind = mimetypes.guess_type(path)[0] or "image/webp"
        return '"' + uri((here / path).read_bytes(), kind) + '"'
    except Exception as e:
        print("Could not add image:", path, "-", e)
        return m[0]

html = re.sub(r'"((?:images/|\./)[^"]+?\.(?:webp|jpe?g|png)[^"]*)"', embed, html)
(here / "bidgol.html").write_text(html, encoding="utf-8")
print("Done: bidgol.html")
