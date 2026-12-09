"""Compõe os SVGs animados estáticos: hero (chuva + digitação) e neon (pisca).

Fontes: assets/src/hero-{dark,light}.webp e assets/neon-ornament.webp. Rode na raiz do repo.
Saídas: assets/hero-{dark,light}.svg, assets/neon.svg. Só CSS/SMIL — GitHub não roda JS.
"""
import base64, random

F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
CHAR = 0.6  # largura média de um caractere monoespaçado, em em
VX = 560   # posição x do violino
T = 14      # duração do ciclo (s)


def b64(p):
    return base64.b64encode(open(p, "rb").read()).decode()


def hero(theme, c1, c2, c3, y, rain_color, rain_x0):
    # linhas: (texto, x, y, tamanho, peso, cor, extra); digitadas em sequência
    lines = [
        ("> WHOAMI", 100, y[0], 24, 400, c3, "letter-spacing='6'"),
        ("Wallace", 98, y[1], 62, 700, c1, ""),
        ("Santana", 98, y[2], 62, 700, c1, ""),
        ("Full Stack · Cloud Engineer", 100, y[3], 23, 700, c2, ""),
    ]
    css, body, t = "", "", 0.4
    for i, (txt, x, yy, fs, fw, col, extra) in enumerate(lines):
        n = len(txt)
        dur = n * 0.07
        a, b, hold = t / T * 100, (t + dur) / T * 100, 94
        w = n * CHAR * fs + 30
        css += (f"@keyframes t{i}{{0%,{a:.2f}%{{width:0}}{b:.2f}%,{hold}%{{width:{w:.0f}px}}100%{{width:0}}}}"
                f".t{i}{{animation:t{i} {T}s steps({n},end) infinite}}")
        body += (f"<clipPath id='c{i}'><rect class='t{i}' x='{x-4}' y='{yy-fs}' height='{fs*1.4:.0f}' width='0'/></clipPath>"
                 f"<text x='{x}' y='{yy}' {F} font-size='{fs}' font-weight='{fw}' fill='{col}' {extra} clip-path='url(#c{i})'>{txt.replace('>', '&gt;')}</text>")
        t += dur + 0.15
    # cursor piscando no fim da última linha
    cx = 100 + len(lines[-1][0]) * CHAR * 23 + 4
    body += f"<rect class='cur' x='{cx:.0f}' y='{y[3]-20}' width='12' height='24' fill='{c2}'/>"
    css += f".cur{{animation:blink 1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}"
    # chuva
    random.seed(7)
    rain = ""
    for _ in range(46):
        x = random.randint(rain_x0, 1700)
        ln = random.randint(18, 42)
        d = random.uniform(.9, 1.7)
        rain += (f"<line x1='{x}' y1='-50' x2='{x-ln*.35:.0f}' y2='{-50+ln}' stroke='{rain_color}' stroke-width='1.4' "
                 f"stroke-linecap='round' opacity='{random.uniform(.25,.6):.2f}' class='r' style='animation-duration:{d:.2f}s;animation-delay:-{random.uniform(0,2):.2f}s'/>")
    css += ".r{animation:fall linear infinite}@keyframes fall{to{transform:translate(-190px,540px)}}"
    css += ("@media (prefers-reduced-motion:reduce){.r,.cur,.fl{animation:none}}"
            ".fl{transform-box:fill-box;transform-origin:center;animation:float 6s ease-in-out infinite}"
            "@keyframes float{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-14px) rotate(3deg)}}"
)
    obj = (f"<image class='fl' href='data:image/webp;base64,{b64('assets/violin-3d.webp')}' x='{VX}' y='40' width='260' height='260'/>")
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 400' width='1660' height='400'>"
            f"<style>{css}</style>"
            f"<image href='data:image/webp;base64,{b64(f'assets/src/hero-{theme}.webp')}' width='1660' height='400'/>"
            f"<clipPath id='bounds'><rect width='1660' height='400'/></clipPath><g clip-path='url(#bounds)'>{rain}</g>"
            f"{obj}{body}</svg>")


open("assets/hero-dark.svg", "w", encoding="utf-8").write(hero("dark", "#f3e8ff", "#d629d9", "#8921a6", [150, 215, 280, 330], "#e9b6ff", 450))
open("assets/hero-light.svg", "w", encoding="utf-8").write(hero("light", "#1b0733", "#2f0559", "#2f0559", [120, 185, 250, 296], "#f1a6ff", 520))

# neon: letreiro com falha de tensão (steps = tremida seca, estilo luz queimando)
neon = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 300 900' width='300' height='900'>"
    "<style>.n{animation:fl 5s steps(1) infinite}"
    "@keyframes fl{0%,10%,14%,52%,56%,100%{opacity:1}11%,13%{opacity:.35}12%{opacity:.8}53%{opacity:.5}55%{opacity:.9}}"
    "@media (prefers-reduced-motion:reduce){.n{animation:none}}</style>"
    f"<image class='n' href='data:image/webp;base64,{b64('assets/neon-ornament.webp')}' width='300' height='900'/></svg>"
)
open("assets/neon.svg", "w", encoding="utf-8").write(neon)
print("ok")

# botão "ver mais projetos": borda neon que pulsa e seta que desliza
btn = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 520 96' width='520' height='96'>"
    "<style>.o{animation:p 2.4s ease-in-out infinite}@keyframes p{0%,100%{stroke-opacity:.45}50%{stroke-opacity:1}}"
    ".a{animation:s 1.4s ease-in-out infinite}@keyframes s{0%,100%{transform:translateX(0)}50%{transform:translateX(10px)}}"
    "@media (prefers-reduced-motion:reduce){.o,.a{animation:none}}</style>"
    "<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#2f0559'/><stop offset='1' stop-color='#8921a6'/></linearGradient></defs>"
    "<rect x='6' y='6' width='508' height='84' rx='12' fill='#0f0526'/>"
    "<rect x='6' y='6' width='508' height='84' rx='12' fill='url(#g)' opacity='.55'/>"
    "<rect class='o' x='6' y='6' width='508' height='84' rx='12' fill='none' stroke='#d629d9' stroke-width='3'/>"
    f"<text x='56' y='60' {F} font-size='30' font-weight='700' letter-spacing='3' fill='#f3e8ff'>VER MAIS PROJETOS</text>"
    "<g class='a'><path d='M450 48 H478 M466 36 L480 48 L466 60' fill='none' stroke='#d629d9' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/></g></svg>"
)
open("assets/btn-projects.svg", "w", encoding="utf-8").write(btn)

# rodapé: skyline + fones flutuando, ondas sonoras saindo das conchas
rings = "".join(f"<circle class='w' cx='1270' cy='165' r='50' style='animation-delay:-{i*1.2:.1f}s'/>" for i in range(3))
foot = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 300' width='1660' height='300'>"
    "<style>.fl{transform-box:fill-box;transform-origin:center;animation:float 7s ease-in-out infinite}"
    "@keyframes float{0%,100%{transform:translateY(0) rotate(2deg)}50%{transform:translateY(-12px) rotate(-3deg)}}"
    ".w{fill:none;stroke:#d629d9;stroke-width:3;transform-box:fill-box;transform-origin:center;animation:wv 3.6s ease-out infinite}"
    "@keyframes wv{0%{transform:scale(1);opacity:.7}100%{transform:scale(3.6);opacity:0}}"
    "@media (prefers-reduced-motion:reduce){.fl,.w{animation:none}.w{opacity:0}}</style>"
    f"<image href='data:image/webp;base64,{b64('assets/footer-skyline.webp')}' width='1660' height='300'/>"
    f"{rings}<image class='fl' href='data:image/webp;base64,{b64('assets/headphones-3d.webp')}' x='1115' y='-8' width='310' height='310'/></svg>"
)
open("assets/footer.svg", "w", encoding="utf-8").write(foot)

# títulos de seção: ícone + título + subtítulo na mesma linha, alinhados (h2 + img no GitHub desalinha)
for name, title, sub in [("projects", "Projects", "ao vivo do portfólio"), ("stack", "Stack", "do portfólio"),
                         ("certs", "Certs & Badges", ""), ("activity", "Activity", "")]:
    tw = len(title) * 0.6 * 54
    s = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 130' width='1660' height='130'>"
         f"<image href='data:image/webp;base64,{b64(f'assets/sticker-{name}.webp')}' x='0' y='10' width='100' height='100'/>"
         f"<text x='124' y='78' {F} font-size='54' font-weight='700' fill='#d629d9'>{title.replace('&', '&amp;')}</text>"
         + (f"<text x='{124 + tw + 24:.0f}' y='78' {F} font-size='28' fill='#8921a6'>· {sub}</text>" if sub else "")
         + "<line x1='0' y1='122' x2='1660' y2='122' stroke='#8921a6' stroke-opacity='.45' stroke-width='3'/></svg>")
    open(f"assets/h-{name}.svg", "w", encoding="utf-8").write(s)

# sobre mim: mascote + "terminal" com linhas chave → valor que entram em sequência
rows = [("local", "Salvador, BA · Brasil"), ("função", "Full Stack Dev &amp; Cloud Engineer"),
        ("construindo", "sistemas multi-agents &amp; produtos com IA"), ("stack", "TypeScript · Rust · Python"),
        ("infra", "AWS · Docker · CI/CD"), ("estudando", "IA e agents + teoria musical"),
        ("canal", "youtube.com/@wallacedevv"), ("tocando", "veja o toca-discos abaixo ↓")]
body, css = "", ("@keyframes in{from{opacity:0;transform:translateX(-16px)}to{opacity:1;transform:none}}"
                 ".row{opacity:0;animation:in .6s ease-out forwards}"
                 ".bk{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
                 "@media (prefers-reduced-motion:reduce){.row{animation:none;opacity:1}.bk{animation:none}}")
for i, (k, v) in enumerate(rows):
    y = 145 + i * 40
    body += (f"<g class='row' style='animation-delay:{.4 + i * .35:.2f}s'>"
             f"<text x='400' y='{y}' {F} font-size='25' fill='#8921a6'>{k}</text>"
             f"<text x='610' y='{y}' {F} font-size='25' fill='#d629d9'>→</text>"
             f"<text x='650' y='{y}' {F} font-size='28' font-weight='700' fill='#f3e8ff'>{v.replace('&amp;', '&').replace('&', '&amp;')}</text></g>")
about = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 470' width='1660' height='470'>"
    f"<style>{css}</style>"
    "<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#0f0526'/><stop offset='1' stop-color='#2f0559'/></linearGradient></defs>"
    "<rect x='3' y='3' width='1654' height='464' rx='18' fill='url(#g)' stroke='#8921a6' stroke-opacity='.6' stroke-width='3'/>"
    f"<image href='data:image/webp;base64,{b64('assets/mascot.webp')}' x='50' y='79' width='312' height='312'/>"
    f"<text x='400' y='84' {F} font-size='26' fill='#8921a6'>wallace@underground:~$</text>"
    f"<text x='775' y='84' {F} font-size='26' font-weight='700' fill='#f3e8ff'>cat sobre.md</text>"
    f"<rect class='bk' x='975' y='62' width='14' height='28' fill='#d629d9'/>"
    f"{body}"
    f"<image href='data:image/webp;base64,{b64('assets/neon-ornament.webp')}' x='1480' y='85' width='100' height='300' preserveAspectRatio='xMidYMid meet'/></svg>"
)
open("assets/about.svg", "w", encoding="utf-8").write(about)
