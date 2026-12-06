"""Gera cards de projeto (SVG) e blocos de stack/certs no README a partir da API do portfólio (stdlib only).

uso: python3 profile_cards.py   (rode na raiz do repo)
API fora do ar => mantém tudo como está e sai com 0.
"""
import base64, html, json, re, textwrap, urllib.request

API = "https://api.wallacedev.com.br"
OWNER = "685b41be6ba068f5fbe56d71"
SITE = "https://wallacedev.com.br"
TOP = 4  # cards de projeto no README
F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
STACK = {  # categoria -> (título, descrição)
    "backend": ("BACKEND", "APIs, serviços, bancos de dados e filas"),
    "frontend": ("FRONTEND", "Interfaces rápidas, responsivas e acessíveis"),
    "devops": ("DEVOPS & CLOUD", "Containers, CI/CD e infraestrutura na AWS"),
    "mobile": ("MOBILE", "Apps para Android e iOS"),
    "desktop": ("DESKTOP", "Apps leves e nativos com Rust"),
    "design": ("DESIGN", "Protótipo e identidade visual"),
    "other": ("OUTROS", "Ferramentas de apoio"),
}
BG, P1, P2, NEON = "#0f0526", "#2f0559", "#8921a6", "#d629d9"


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


def thumb(url, w, mime):
    # miniatura via transformação do Cloudinary (SVG em <img> não carrega imagem externa)
    return b64(get(url.replace("w_1200", f"w_{w}")), mime)


def card(p):
    def safe(fn):
        try:
            return fn()
        except Exception:
            return ""

    shot = safe(lambda: thumb(p["previewImage"], 480, "image/webp"))
    logo = safe(lambda: thumb(p["logoUrl"], 160, "image/webp"))
    desc = (p.get("description") or {}).get("content") or ""
    lines = textwrap.wrap(re.sub(r"\s+", " ", desc), 44)[:4]
    if len(textwrap.wrap(re.sub(r"\s+", " ", desc), 44)) > 4:
        lines[-1] = cut(lines[-1], 43) + "…"
    techs = " · ".join(cut(t, 12) for t in p["techs"]["content"][:4])
    bg = f"<image href='{shot}' x='154' y='70' width='449' height='295' preserveAspectRatio='xMidYMid slice' opacity='.22'/>" if shot else ""
    lg = (
        f"<clipPath id='l'><rect x='176' y='92' width='68' height='68' rx='14'/></clipPath>"
        f"<rect x='176' y='92' width='68' height='68' rx='14' fill='#f3e8ff' opacity='.12'/>"
        f"<image href='{logo}' x='180' y='96' width='60' height='60' preserveAspectRatio='xMidYMid meet'/>"
        if logo
        else ""
    )
    txt = "".join(f"<text x='176' y='{205+i*23}' {F} font-size='16' fill='#f3e8ff' opacity='.9'>{esc(l)}</text>" for i, l in enumerate(lines))
    return (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 820 500' width='820' height='500'>"
        "<defs><clipPath id='c'><rect x='154' y='70' width='449' height='295'/></clipPath></defs>"
        f"<image href='{FRAME}' width='820' height='500'/>"
        f"<rect x='154' y='70' width='449' height='295' fill='{BG}'/>"
        f"<g clip-path='url(#c)'>{bg}</g>"
        f"{lg}"
        f"<text x='262' y='122' {F} font-size='23' font-weight='700' fill='#f3e8ff'>{esc(cut(p['title'], 22))}</text>"
        f"<text x='262' y='148' {F} font-size='14' fill='{NEON}'>{esc(techs)}</text>"
        f"<line x1='176' y1='176' x2='581' y2='176' stroke='{P2}' stroke-opacity='.6'/>"
        f"{txt}"
        f"<text x='581' y='350' text-anchor='end' {F} font-size='16' font-weight='700' fill='{NEON}'>ver projeto →</text></svg>"
    )


def stack_svg(skills):
    by = {}
    for sk in skills:
        by.setdefault(sk["stack"], []).append(sk)
    cols, tile, gap, x0 = 9, 112, 14, 470
    y, body, n = 30, "", 0
    for k in [k for k in STACK if k in by] + [k for k in by if k not in STACK]:
        title, sub = STACK.get(k, (k.upper(), ""))
        items = by[k]
        h = -(-len(items) // cols) * (tile + gap) - gap
        body += (
            f"<rect x='40' y='{y}' width='6' height='{max(h, 110)}' rx='3' fill='{NEON}'/>"
            f"<text x='66' y='{y+38}' {F} font-size='34' font-weight='700' fill='#f3e8ff'>{esc(title)}</text>"
            + "".join(f"<text x='66' y='{y+68+j*24}' {F} font-size='17' fill='{P2}'>{esc(t)}</text>" for j, t in enumerate(textwrap.wrap(sub, 30)))
            + f"<text x='66' y='{y+68+24*len(textwrap.wrap(sub, 30))+10}' {F} font-size='15' fill='{NEON}'>{len(items)} {'skill' if len(items) == 1 else 'skills'}</text>"
        )
        for i, sk in enumerate(items):
            tx, ty = x0 + (i % cols) * (tile + gap), y + (i // cols) * (tile + gap)
            try:  # PNG 96px via Cloudinary: tamanho previsível e funciona dentro do SVG
                ic = b64(get(sk["image"].replace("/upload/", "/upload/f_png,w_96,h_96,c_fit/", 1)), "image/png")
            except Exception:
                ic = ""
            n += 1
            body += (
                f"<g class='t' style='animation-delay:-{(n*0.37)%5:.2f}s'>"
                f"<rect x='{tx}' y='{ty}' width='{tile}' height='{tile}' rx='14' fill='#1a0a35' stroke='{P1}' stroke-width='2'/>"
                f"<rect x='{tx+22}' y='{ty+12}' width='68' height='68' rx='16' fill='#f3e8ff' opacity='.92'/>"
                + (f"<image href='{ic}' x='{tx+28}' y='{ty+18}' width='56' height='56'/>" if ic else "")
                + f"<text x='{tx+tile//2}' y='{ty+99}' text-anchor='middle' {F} font-size='13' fill='#f3e8ff'>{esc(cut(sk['title'], 13))}</text></g>"
            )
        y += max(h, 110) + 40
        body += f"<line x1='40' y1='{y-20}' x2='1620' y2='{y-20}' stroke='{P1}' stroke-width='2' stroke-dasharray='4 10'/>"
    css = (".t{animation:glow 5s ease-in-out infinite}@keyframes glow{0%,100%{opacity:.8}50%{opacity:1}}"
           "@media (prefers-reduced-motion:reduce){.t{animation:none}}")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 {y}' width='1660' height='{y}'><style>{css}</style>"
            f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{BG}'/><stop offset='1' stop-color='{P1}'/></linearGradient></defs>"
            f"<rect width='1660' height='{y}' rx='16' fill='url(#g)'/>{body}</svg>")


def link(p):
    return p.get("deployment") or p.get("frontend") or p.get("backend") or SITE


def block(name, body, text):
    pat = rf"(<!-- {name}_START -->).*?(<!-- {name}_END -->)"
    return re.sub(pat, lambda m: f"{m[1]}\n{body}\n{m[2]}", text, flags=re.DOTALL)


def main():
    projects = sorted(api(f"projects/owner/{OWNER}?language=pt")["projects"], key=lambda p: p["createdAt"], reverse=True)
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
    proj = (f"<table>\n{rows}</table>\n<p align='center'><a href='{SITE}'>"
            "<img src='assets/btn-projects.svg' width='360' alt='ver mais projetos'/></a></p>")

    open("assets/stack.svg", "w", encoding="utf-8").write(stack_svg(skills))
    stack = "<p align='center'><img src='assets/stack.svg' width='100%' alt='stack do portfólio'/></p>"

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
