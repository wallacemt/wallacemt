"""Gera cards de projeto (SVG) e blocos de stack/certs no README a partir da API do portfólio (stdlib only).

uso: python3 profile_cards.py   (rode na raiz do repo)
API fora do ar => mantém tudo como está e sai com 0.
"""
import base64, html, json, re, urllib.request

API = "https://api.wallacedev.com.br"
OWNER = "685b41be6ba068f5fbe56d71"
SITE = "https://wallacedev.com.br"
TOP = 4  # cards de projeto no README
F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
STACK_ORDER = ["backend", "frontend", "devops", "mobile", "desktop", "design", "other"]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme-cards"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def api(path):
    return json.loads(get(f"{API}/{path}"))


def esc(s):
    return html.escape(str(s), quote=True)


def cut(s, n):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def b64(data, mime):
    return f"data:{mime};base64," + base64.b64encode(data).decode()


FRAME = b64(open("assets/project-frame.webp", "rb").read(), "image/webp")


def card(p):
    shot = ""
    try:  # miniatura pequena via transformação do Cloudinary (SVG-em-<img> não carrega imagem externa)
        url = p["previewImage"].replace("w_1200", "w_480")
        shot = b64(get(url), "image/webp")
    except Exception:
        pass
    techs = " · ".join(cut(t, 12) for t in p["techs"]["content"][:4])
    img = (
        f"<image href='{shot}' x='154' y='70' width='449' height='295' preserveAspectRatio='xMidYMid slice' clip-path='url(#c)'/>"
        if shot
        else ""
    )
    return (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 820 500' width='820' height='500'>"
        "<defs><clipPath id='c'><rect x='154' y='70' width='449' height='295'/></clipPath></defs>"
        f"<image href='{FRAME}' width='820' height='500'/>{img}"
        "<rect x='154' y='305' width='449' height='60' fill='#0f0526' opacity='.82'/>"
        f"<text x='170' y='333' {F} font-size='26' font-weight='700' fill='#f3e8ff'>{esc(cut(p['title'], 26))}</text>"
        f"<text x='170' y='355' {F} font-size='16' fill='#d629d9'>{esc(techs)}</text></svg>"
    )


def link(p):
    return p.get("deployment") or p.get("frontend") or p.get("backend") or SITE


def block(name, body, text):
    pat = rf"(<!-- {name}_START -->).*?(<!-- {name}_END -->)"
    return re.sub(pat, lambda m: f"{m[1]}\n{body}\n{m[2]}", text, flags=re.DOTALL)


def main():
    projects = sorted(api(f"projects/owner/{OWNER}?language=en")["projects"], key=lambda p: p["createdAt"], reverse=True)
    skills = api(f"skills/owner/{OWNER}")["skills"]
    certs = api(f"certifications/owner/{OWNER}")["certifications"]
    badges = api(f"badges/owner/{OWNER}")["badges"]

    top = projects[:TOP]
    for i, p in enumerate(top, 1):
        open(f"assets/card-{i}.svg", "w", encoding="utf-8").write(card(p))
    rows = ""
    for i in range(0, len(top), 2):
        rows += "  <tr>\n" + "".join(
            f"    <td width='50%'><a href='{esc(link(p))}'><img src='assets/card-{i+j+1}.svg' width='100%' alt='{esc(p['title'])}'/></a></td>\n"
            for j, p in enumerate(top[i : i + 2])
        ) + "  </tr>\n"
    proj = f"<table>\n{rows}</table>\n<p align='center'><a href='{SITE}'><b>ver os {len(projects)} projetos →</b></a></p>"

    by = {}
    for s in skills:
        by.setdefault(s["stack"], []).append(s)
    lines = []
    for k in STACK_ORDER + [k for k in by if k not in STACK_ORDER]:
        if k in by:
            icons = " ".join(f"<img src='{esc(s['image'])}' height='34' alt='{esc(s['title'])}' title='{esc(s['title'])}'/>" for s in by[k])
            lines.append(f"<p align='center'><sub><b>{k.upper()}</b></sub><br/>{icons}</p>")
    stack = "\n".join(lines)

    items = [(c["credentialUrl"], c["badgeImageUrl"], c["title"]) for c in certs] + [
        (b["badgeUrl"], b["imageUrl"], b["title"]) for b in badges
    ]
    cert = "<p align='center'>\n" + "\n".join(
        f"  <a href='{esc(u)}'><img src='{esc(i)}' width='15%' hspace='0.6%' alt='{esc(t)}' title='{esc(t)}'/></a>" for u, i, t in items
    ) + "\n</p>"

    md = open("README.md", encoding="utf-8").read()
    md = block("PROJECTS", proj, md)
    md = block("STACK", stack, md)
    md = block("CERTS", cert, md)
    md = re.sub(r"(<!-- SKILLS_COUNT -->).*?(<!-- /SKILLS_COUNT -->)", rf"\g<1>{len(skills)} skills\g<2>", md)
    open("README.md", "w", encoding="utf-8").write(md)
    print(f"{len(top)} cards | {len(skills)} skills | {len(items)} certs/badges")


try:
    main()
except Exception as e:  # ponytail: API fora do ar => mantém o README como está
    print("aviso: README não atualizado:", repr(e))
