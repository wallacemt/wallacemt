"""Gera assets/music-card.svg a partir do ListenBrainz (stdlib only).

uso: python3 music_card.py <saida.svg> [usuario]
Falha de rede/API => mantém o card anterior e sai com 0 (não quebra o workflow).
"""
import base64, collections, html, json, os, sys, time, urllib.request
from datetime import datetime, timedelta, timezone

OUT = sys.argv[1]
USER = sys.argv[2] if len(sys.argv) > 2 else "wallacedev"
LB = "https://api.listenbrainz.org/1"
BG, P1, P2, NEON = "#0f0526", "#2f0559", "#8921a6", "#d629d9"
F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
TZ = timezone(timedelta(hours=-3))  # Salvador, sem horário de verão
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def get(url):
    # no-cache + parâmetro único: evita resposta velha de CDN/cache intermediário
    url += ("&" if "?" in url else "?") + f"_={int(time.time())}"
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme-music-card", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()


def j(url):
    b = get(url)
    return json.loads(b) if b else {}


def esc(s):
    return html.escape(s, quote=True)


def cut(s, n):
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def split(l):
    # ponytail: heurística de música clássica — 1º artista = compositor, resto = intérpretes
    tm = l["track_metadata"]
    names = (tm.get("additional_info") or {}).get("artist_names") or [tm["artist_name"]]
    return names[0], ", ".join(names[1:])


def work(l):
    # "Piano Concerto No. 23 in A Major, K. 488: I. Allegro" -> mantém o catálogo, tira o movimento
    return l["track_metadata"]["track_name"].split(":")[0]


def vinyl(cover, playing):
    grooves = "".join(
        f"<circle r='{r}' fill='none' stroke='#fff' stroke-opacity='{.07 if i % 4 == 0 else .035}'/>"
        for i, r in enumerate(range(64, 124, 3))
    )
    cover_img = (
        f"<image href='{cover}' x='-58' y='-58' width='116' height='116' clip-path='url(#lbl)'/>" if cover else ""
    )
    # arm: apoiado no disco quando está tocando, recolhido na lateral quando não
    # disco sempre gira (mais devagar quando parado); o braço indica se está tocando
    spin = f"<animateTransform attributeName='transform' type='rotate' from='0' to='360' dur='{4 if playing else 9}s' repeatCount='indefinite'/>"
    # braço: tocando => desce até o disco (2 s) e fica "seguindo o sulco" com leve oscilação; parado => recolhido
    park = ""
    arm = (
        "<animateTransform attributeName='transform' type='rotate' from='-49 320 56' to='0 320 56' dur='2s' fill='freeze' "
        "calcMode='spline' keyTimes='0;1' keySplines='.3 0 .2 1'/>"
        "<animateTransform attributeName='transform' type='rotate' additive='sum' begin='2s' dur='9s' repeatCount='indefinite' "
        "values='0 320 56;-1.8 320 56;0 320 56;1.4 320 56;0 320 56'/>"
    )
    return (
        "<defs>"
        "<radialGradient id='rec'><stop offset='0' stop-color='#1b0733'/><stop offset='.55' stop-color='#0a0212'/>"
        "<stop offset='1' stop-color='#16062c'/></radialGradient>"
        "<linearGradient id='shine' gradientUnits='userSpaceOnUse' x1='0' y1='0' x2='125' y2='0'>"
        "<stop offset='0' stop-color='#fff' stop-opacity='.02'/><stop offset='1' stop-color='#e9b6ff' stop-opacity='.2'/></linearGradient>"
        "<clipPath id='lbl'><circle r='58'/></clipPath><clipPath id='disc'><circle r='125'/></clipPath></defs>"
        "<g transform='translate(170 170)'>"
        "<circle r='131' fill='#000' opacity='.35'/>"  # sombra
        f"<g>{spin}"
        f"<circle r='125' fill='url(#rec)'/>{grooves}"
        "<circle r='84' fill='none' stroke='#000' stroke-width='3' opacity='.55'/>"
        "<circle r='104' fill='none' stroke='#000' stroke-width='3' opacity='.55'/>"
        f"<circle r='112' fill='none' stroke='{NEON}' stroke-width='2' stroke-opacity='.3' stroke-dasharray='46 660'/>"
        f"<circle r='93' fill='none' stroke='{P2}' stroke-width='2' stroke-opacity='.4' stroke-dasharray='26 560'/>"
        f"<circle r='58' fill='{NEON}'/>{cover_img}"
        "<circle r='8' fill='#050010' stroke='#000'/></g>"
        # reflexo de luz fixo (o disco gira por baixo dele)
        "<g clip-path='url(#disc)' transform='rotate(-38)'>"
        "<path d='M0 0 L119 -39 A125 125 0 0 1 119 39 Z' fill='url(#shine)'/>"
        "<path d='M0 0 L-119 -39 A125 125 0 0 0 -119 39 Z' fill='url(#shine)'/></g>"
        f"<circle r='125' fill='none' stroke='#4b1a78' stroke-width='2'/></g>"
        # braço do toca-discos
        f"<g{park}>{arm}<circle cx='320' cy='56' r='15' fill='#1a0630' stroke='{P2}' stroke-width='3'/>"
        "<path d='M320 56 L262 104 L249 117' fill='none' stroke='#cbb0e8' stroke-width='5' stroke-linecap='round' stroke-linejoin='round'/>"
        f"<circle cx='342' cy='37' r='9' fill='{P1}' stroke='{P2}' stroke-width='2'/>"
        f"<rect x='238' y='110' width='20' height='11' rx='3' fill='{NEON}' transform='rotate(-40 248 116)'/></g>"
    )


def eq(playing):
    # equalizador: anima só quando está tocando; parado = barras baixas e apagadas
    hs = [.5, .9, .65, 1, .75, .55, .95, .7]
    bars = "".join(
        f"<rect class='b' x='{1054+i*12}' y='46' width='7' height='44' rx='2' fill='{NEON}' "
        f"style='animation-duration:{.55+i%4*.17:.2f}s;animation-delay:-{i*.13:.2f}s;--h:{h}'/>"
        for i, h in enumerate(hs)
    )
    anim = ".b{transform-box:fill-box;transform-origin:bottom;animation:eq ease-in-out infinite alternate" + ("}" if playing else ";opacity:.4}")
    css = f"{anim}@keyframes eq{{from{{transform:scaleY(.12)}}to{{transform:scaleY(var(--h))}}}}@media (prefers-reduced-motion:reduce){{.b{{animation:none}}}}"
    return f"<style>{css}</style>{bars}"


def cover_of(l, small=False):
    """Capa via oEmbed público do Spotify (data URI). small=64px p/ miniaturas. Falha => ''."""
    try:
        url = l["track_metadata"]["additional_info"]["origin_url"]
        th = j("https://open.spotify.com/oembed?url=" + url)["thumbnail_url"]
        if small:
            try:
                return "data:image/jpeg;base64," + base64.b64encode(get(th.replace("ab67616d00001e02", "ab67616d00004851"))).decode()
            except Exception:
                pass
        return "data:image/jpeg;base64," + base64.b64encode(get(th)).decode()
    except Exception:
        return ""


def fmt_dur(ms):
    s = int(ms // 1000)
    return f"{s // 60}:{s % 60:02d}"


def player(playing, dur_ms, frac):
    """Barra de progresso + controles (anterior / play-pause / próxima) no centro do card."""
    x0, w, y = 400, 750, 238
    if playing:
        w0 = max(0, min(w, round(w * frac)))
        rem = max(1, int(dur_ms * (1 - frac) / 1000))
        a = lambda attr, f, t: f"<animate attributeName='{attr}' from='{f}' to='{t}' dur='{rem}s' fill='freeze'/>"
        fill = f"<rect x='{x0}' y='{y}' width='{w0}' height='6' rx='3' fill='{NEON}'>{a('width', w0, w)}</rect>"
        knob = f"<circle cx='{x0+w0}' cy='{y+3}' r='8' fill='#f3e8ff'>{a('cx', x0+w0, x0+w)}</circle>"
    else:
        fill = f"<rect x='{x0}' y='{y}' width='{w}' height='6' rx='3' fill='{P2}'/>"
        knob = f"<circle cx='{x0+w}' cy='{y+3}' r='8' fill='#f3e8ff' opacity='.6'/>"
    cx, cy = x0 + w // 2, 286
    icon = (  # tocando => pausa; parado => play
        f"<rect x='{cx-8}' y='{cy-10}' width='6' height='20' rx='1.5' fill='{BG}'/><rect x='{cx+3}' y='{cy-10}' width='6' height='20' rx='1.5' fill='{BG}'/>"
        if playing
        else f"<path d='M{cx-6} {cy-11} L{cx+11} {cy} L{cx-6} {cy+11} Z' fill='{BG}'/>"
    )
    skip = lambda dx, d: f"<g transform='translate({cx+dx} {cy})' fill='#f3e8ff' opacity='.85'>{d}</g>"
    prev = skip(-72, "<rect x='-11' y='-10' width='3.5' height='20' rx='1'/><path d='M10 -10 L-6 0 L10 10 Z'/>")
    nxt = skip(72, "<rect x='7.5' y='-10' width='3.5' height='20' rx='1'/><path d='M-10 -10 L6 0 L-10 10 Z'/>")
    return (
        f"<rect x='{x0}' y='{y}' width='{w}' height='6' rx='3' fill='{P1}'/>{fill}{knob}"
        f"<text x='{x0+w}' y='{y+34}' text-anchor='end' {F} font-size='16' fill='#f3e8ff' opacity='.6'>{fmt_dur(dur_ms)}</text>"
        f"{prev}{nxt}<circle cx='{cx}' cy='{cy}' r='24' fill='{NEON}'/>{icon}"
    )


def recent_list(rest, covers):
    """Coluna lateral direita: capas + título das últimas ouvidas."""
    out = ""
    for i, l in enumerate(rest):
        cy = 46 + i * 62
        op = .95 - i * .1
        if covers[i]:
            img = f"<image href='{covers[i]}' x='1215' y='{cy}' width='52' height='52' clip-path='url(#rc{i})' preserveAspectRatio='xMidYMid slice'/>"
        else:
            img = f"<rect x='1215' y='{cy}' width='52' height='52' rx='6' fill='{P1}'/><text x='1241' y='{cy+35}' text-anchor='middle' {F} font-size='24' fill='{P2}'>♪</text>"
        out += (
            f"<clipPath id='rc{i}'><rect x='1215' y='{cy}' width='52' height='52' rx='6'/></clipPath>{img}"
            f"<rect x='1215' y='{cy}' width='52' height='52' rx='6' fill='none' stroke='{P2}' stroke-opacity='.5' stroke-width='1.5'/>"
            f"<text x='1283' y='{cy+22}' {F} font-size='18' fill='{NEON}' opacity='{op}'>{esc(cut(split(l)[0], 28))}</text>"
            f"<text x='1283' y='{cy+44}' {F} font-size='16' fill='#f3e8ff' opacity='{op-.1:.2f}'>{esc(cut(work(l), 32))}</text>"
        )
    return out


def main():
    listens = j(f"{LB}/user/{USER}/listens?count=50")["payload"]["listens"]
    if not listens:
        print("sem ouvidas; card mantido")
        return
    playing = j(f"{LB}/user/{USER}/playing-now")["payload"]["listens"]
    cur = playing[0] if playing else listens[0]
    if not playing:
        # o importador do Spotify só registra a ouvida (listened_at = início da faixa) sem playing-now:
        # se ainda estamos dentro da duração da faixa, considera que está tocando
        dur = (cur["track_metadata"].get("additional_info") or {}).get("duration_ms") or 360000
        playing = time.time() < cur["listened_at"] + dur / 1000 + 90
    if playing:
        label = "▶ NOW SPINNING"
    else:
        d = datetime.fromtimestamp(cur["listened_at"], TZ)
        label = f"♪ ÚLTIMA OUVIDA · {d.day:02d} {MES[d.month-1]} {d:%H:%M}"
    rest = [l for l in listens if l is not cur][:4]
    top = [n for n, _ in collections.Counter(split(l)[0] for l in listens).most_common(3)]

    cover = cover_of(cur)
    covers = [cover_of(l, small=True) for l in rest]
    dur_ms = (cur["track_metadata"].get("additional_info") or {}).get("duration_ms") or 0
    # fração já tocada, quantizada em 5% (evita commit a cada rodada de 30 min dentro da mesma faixa)
    frac = min(.95, max(0, int((time.time() - cur["listened_at"]) / (dur_ms / 1000) * 20) / 20)) if dur_ms else 0

    comp, perf = split(cur)
    b = f"<rect x='20' y='20' width='1620' height='300' rx='14' fill='#000' opacity='.55' stroke='{P2}' stroke-width='3'/>"
    b += vinyl(cover, playing) + eq(playing)
    b += f"<text x='400' y='80' {F} font-size='22' fill='{P2}'>{esc(label)}</text>"
    b += f"<text x='400' y='134' {F} font-size='30' font-weight='700' fill='#f3e8ff'>{esc(cut(work(cur), 40))}</text>"
    b += f"<text x='400' y='176' {F} font-size='26' fill='{NEON}'>{esc(cut(comp, 40))}</text>"
    b += f"<text x='400' y='208' {F} font-size='20' fill='#f3e8ff' opacity='.7'>{esc(cut(perf, 58))}</text>"
    b += player(playing, dur_ms, frac) if dur_ms else ""
    b += f"<text x='40' y='334' {F} font-size='16' fill='{P2}'>top → {esc(' · '.join(n.split()[-1] for n in top))}</text>"
    b += f"<line x1='1190' y1='50' x2='1190' y2='290' stroke='{P1}' stroke-width='2'/>"
    b += recent_list(rest, covers)
    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 340' width='1660' height='340'>"
        f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{BG}'/><stop offset='1' stop-color='{P1}'/></linearGradient></defs>"
        f"<rect width='1660' height='340' fill='url(#g)'/>{b}"
        f"<text x='1640' y='334' text-anchor='end' {F} font-size='16' fill='{P2}'>ListenBrainz · {USER}</text></svg>"
    )
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(svg)
    # cache-bust do Camo: a URL muda junto com o conteúdo do card
    import hashlib, re
    v = hashlib.md5(svg.encode()).hexdigest()[:8]
    if os.path.exists("README.md"):
        md = open("README.md", encoding="utf-8").read()
        new = re.sub(r"assets/music-card\.svg(\?v=\w+)?", f"assets/music-card.svg?v={v}", md)
        if new != md:
            open("README.md", "w", encoding="utf-8").write(new)
    print(label, "|", work(cur), "| capa", bool(cover), "|", len(svg) // 1024, "KB")


try:
    main()
except Exception as e:  # ponytail: API fora do ar => mantém o card anterior; troque por exit(1) se quiser alerta
    print("aviso: card não atualizado:", repr(e))
