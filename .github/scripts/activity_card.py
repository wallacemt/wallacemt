"""Gera assets/activity.svg: stats de contribuição + heatmap do último ano (mesmo padrão visual dos outros cards).

uso: GITHUB_TOKEN=... python3 activity_card.py <usuario>   (stdlib; falha => mantém o card)
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import date, timedelta

USER = sys.argv[1] if len(sys.argv) > 1 else "wallacemt"
F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()
BG, P1, P2, NEON = "#0f0526", "#2f0559", "#8921a6", "#d629d9"
LEVELS = ["#1d0a3a", "#4b1a78", "#8921a6", "#b524c4", "#d629d9"]


def gql(q):
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                               {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-activity"})
    return json.load(urllib.request.urlopen(r, timeout=30))["data"]["user"]


def fmt(d):
    return f"{d.day} {MES[d.month-1]} {d.year}"


def main():
    years = gql(f'{{user(login:"{USER}"){{contributionsCollection{{contributionYears}}}}}}')["contributionsCollection"]["contributionYears"]
    days, total = {}, 0
    for y in sorted(years):
        c = gql(f'{{user(login:"{USER}"){{contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z")'
                f'{{contributionCalendar{{totalContributions weeks{{contributionDays{{date contributionCount}}}}}}}}}}}}')["contributionsCollection"]["contributionCalendar"]
        total += c["totalContributions"]
        for w in c["weeks"]:
            for d in w["contributionDays"]:
                days[date.fromisoformat(d["date"])] = d["contributionCount"]
    best = cur = 0
    bs = be = s0 = None
    for d, n in sorted(days.items()):
        if n:
            if not cur: s0 = d
            cur += 1
            if cur > best: best, bs, be = cur, s0, d
        else:
            cur = 0
    first = min(d for d, n in days.items() if n)
    top_day, top_n = max(days.items(), key=lambda kv: kv[1])
    by_year = Counter()
    for d, n in days.items(): by_year[d.year] += n
    top_year, top_year_n = by_year.most_common(1)[0]
    today = date.today()
    n12 = sum(n for d, n in days.items() if d > today - timedelta(days=365))

    def col(x, big, label, sub):
        return (f"<text x='{x}' y='100' text-anchor='middle' {F} font-size='64' font-weight='700' fill='#f3e8ff'>{big}</text>"
                f"<text x='{x}' y='138' text-anchor='middle' {F} font-size='20' font-weight='700' fill='{NEON}' letter-spacing='3'>{label}</text>"
                f"<text x='{x}' y='166' text-anchor='middle' {F} font-size='17' fill='{P2}'>{sub}</text>")

    pt = lambda n: f"{n:,}".replace(",", ".")
    stats = (col(230, pt(total), "CONTRIBUIÇÕES", f"desde {fmt(first)}")
             + col(610, best, "MAIOR SEQUÊNCIA", f"dias · {fmt(bs)} – {fmt(be)}")
             + col(990, top_n, "MELHOR DIA", fmt(top_day))
             + col(1370, top_year, "ANO MAIS ATIVO", f"{pt(top_year_n)} contribuições")
             + "".join(f"<line x1='{x}' y1='56' x2='{x}' y2='176' stroke='{P1}' stroke-width='2'/>" for x in (420, 800, 1180)))

    # heatmap: últimas 53 semanas (colunas = semanas, domingo no topo)
    start = today - timedelta(days=today.weekday() + 1 + 52 * 7)  # domingo de 52 semanas atrás
    hi = max(1, max(n for d, n in days.items() if d >= start))
    cells = ""
    for i in range(53 * 7):
        d = start + timedelta(days=i)
        if d > today: break
        n = days.get(d, 0)
        lv = 0 if n == 0 else max(1, min(4, round(4 * n / hi)))
        cells += f"<rect x='{60 + (i // 7) * 25}' y='{196 + (i % 7) * 16}' width='22' height='13' rx='3' fill='{LEVELS[lv]}'/>"
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1660 340' width='1660' height='340'>"
           f"<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{BG}'/><stop offset='1' stop-color='{P1}'/></linearGradient></defs>"
           f"<rect x='3' y='3' width='1654' height='334' rx='18' fill='url(#g)' stroke='{P2}' stroke-opacity='.6' stroke-width='3'/>"
           + stats + cells
           + f"<text x='1620' y='222' text-anchor='end' {F} font-size='20' fill='#f3e8ff' opacity='.85'>{pt(n12)}</text>"
           + f"<text x='1620' y='246' text-anchor='end' {F} font-size='15' fill='{P2}'>últimos 12 meses</text>"
           + f"<text x='1620' y='318' text-anchor='end' {F} font-size='15' fill='{P2}'>GitHub · {USER} · {fmt(today)}</text></svg>")
    open("assets/activity.svg", "w", encoding="utf-8").write(svg)
    print(total, best, top_n, top_year, n12)


try:
    main()
except Exception as e:
    print("aviso: card não atualizado:", repr(e))
