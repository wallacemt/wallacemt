"""Gera assets/youtube-card.svg com o último vídeo do canal (feed RSS público, stdlib only) e atualiza o bloco YOUTUBE no README.

uso: python3 youtube_card.py   (rode na raiz do repo)
Falha de rede => mantém o card anterior e sai com 0.
"""
import base64, hashlib, html, re, urllib.request
import xml.etree.ElementTree as ET

CHANNEL = "UCc5-Z-P3VOhC8_bR_F3TOkw"  # @wallacedevv
HANDLE = "https://www.youtube.com/@wallacedevv"
NS = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/", "y": "http://www.youtube.com/xml/schemas/2015"}
F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
BG, P1, P2, NEON = "#0f0526", "#2f0559", "#8921a6", "#d629d9"
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "profile-readme-youtube"}), timeout=20) as r:
        return r.read()


def wrap(s, n, k):
    out, line = [], ""
    for w in s.split():
        if len(line) + len(w) + 1 > n and line:
            out.append(line); line = w
        else:
            line = f"{line} {w}".strip()
    out.append(line)
    if len(out) > k:
        out = out[:k]; out[-1] = out[-1][: n - 1].rstrip() + "…"
    return out


def main():
    e = ET.fromstring(get(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}")).find("a:entry", NS)
    vid = e.find("y:videoId", NS).text
    title = e.find("a:title", NS).text
    pub = e.find("a:published", NS).text[:10]
    y, m, d = map(int, pub.split("-"))
    desc = re.sub(r"\s+", " ", e.find("m:group/m:description", NS).text or "").strip()
    thumb = base64.b64encode(get(f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg")).decode()
    esc = lambda s: html.escape(s, quote=True)
    t = "".join(f"<text x='640' y='{116 + i * 40}' {F} font-size='32' font-weight='700' fill='#f3e8ff'>{esc(l)}</text>" for i, l in enumerate(wrap(title, 52, 2)))
    ds = "".join(f"<text x='640' y='{222 + i * 26}' {F} font-size='19' fill='#f3e8ff' opacity='.65'>{esc(l)}</text>" for i, l in enumerate(wrap(desc, 78, 3)))
    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 340' width='1660' height='340'>"
        f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{BG}'/><stop offset='1' stop-color='{P1}'/></linearGradient>"
        "<clipPath id='t'><rect x='50' y='45' width='520' height='250' rx='12'/></clipPath></defs>"
        f"<rect x='3' y='3' width='1654' height='334' rx='18' fill='url(#g)' stroke='{P2}' stroke-opacity='.6' stroke-width='3'/>"
        f"<image href='data:image/jpeg;base64,{thumb}' x='20' y='45' width='580' height='250' preserveAspectRatio='xMidYMid slice' clip-path='url(#t)'/>"
        f"<rect x='50' y='45' width='520' height='250' rx='12' fill='none' stroke='{P2}' stroke-width='3'/>"
        f"<circle cx='310' cy='170' r='38' fill='{NEON}'/><path d='M299 150 L330 170 L299 190 Z' fill='{BG}'/>"
        f"<text x='640' y='70' {F} font-size='22' fill='{P2}'>▶ ÚLTIMO VÍDEO · {d:02d} {MES[m-1]} {y}</text>"
        f"{t}{ds}"
        f"<text x='640' y='318' {F} font-size='18' fill='{NEON}'>youtube.com/@wallacedevv →</text></svg>"
    )
    open("assets/youtube-card.svg", "w", encoding="utf-8").write(svg)
    v = hashlib.md5(svg.encode()).hexdigest()[:8]
    block = f"<a href='https://www.youtube.com/watch?v={vid}'><img src='assets/youtube-card.svg?v={v}' width='100%' alt='Último vídeo: {esc(title)}'/></a>"
    md = open("README.md", encoding="utf-8").read()
    new = re.sub(r"(<!-- YOUTUBE_START -->).*?(<!-- YOUTUBE_END -->)", lambda k: f"{k[1]}\n{block}\n{k[2]}", md, flags=re.DOTALL)
    if new != md:
        open("README.md", "w", encoding="utf-8").write(new)
    print(vid, title)


try:
    main()
except Exception as ex:  # ponytail: feed fora do ar => mantém o card anterior
    print("aviso: card não atualizado:", repr(ex))
