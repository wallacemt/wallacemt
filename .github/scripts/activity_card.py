"""Gera assets/activity.svg: total de contribuições + maior sequência (sem sequência atual).

uso: GITHUB_TOKEN=... python3 activity_card.py <usuario>   (stdlib; falha => mantém o card)
"""
import json, os, sys, urllib.request
from datetime import date

USER = sys.argv[1] if len(sys.argv) > 1 else "wallacemt"
F = "font-family='ui-monospace,Menlo,Consolas,monospace'"
MES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def gql(q):
    r = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                               {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-activity"})
    return json.load(urllib.request.urlopen(r, timeout=30))["data"]["user"]


def fmt(d):
    return f"{d.day} {MES[d.month-1]} {d.year}"


def main():
    years = gql(f'{{user(login:"{USER}"){{contributionsCollection{{contributionYears}}}}}}')["contributionsCollection"]["contributionYears"]
    days, total = [], 0
    for y in sorted(years):
        c = gql(f'{{user(login:"{USER}"){{contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z")'
                f'{{contributionCalendar{{totalContributions weeks{{contributionDays{{date contributionCount}}}}}}}}}}}}')["contributionsCollection"]["contributionCalendar"]
        total += c["totalContributions"]
        days += [(date.fromisoformat(d["date"]), d["contributionCount"]) for w in c["weeks"] for d in w["contributionDays"]]
    best = cur = 0
    bs = be = s0 = None
    for d, n in sorted(days):
        if n:
            if not cur: s0 = d
            cur += 1
            if cur > best: best, bs, be = cur, s0, d
        else:
            cur = 0
    first = min(d for d, n in days if n)
    col = lambda x, big, label, sub: (
        f"<text x='{x}' y='92' text-anchor='middle' {F} font-size='64' font-weight='700' fill='#f3e8ff'>{big}</text>"
        f"<text x='{x}' y='128' text-anchor='middle' {F} font-size='22' font-weight='700' fill='#d629d9' letter-spacing='3'>{label}</text>"
        f"<text x='{x}' y='156' text-anchor='middle' {F} font-size='17' fill='#8921a6'>{sub}</text>")
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1000 190' width='1000' height='190'>"
           "<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#0f0526'/><stop offset='1' stop-color='#2f0559'/></linearGradient></defs>"
           "<rect x='2' y='2' width='996' height='186' rx='14' fill='url(#g)' stroke='#8921a6' stroke-opacity='.6' stroke-width='3'/>"
           "<line x1='500' y1='34' x2='500' y2='156' stroke='#4b1a78' stroke-width='2'/>"
           + col(250, f"{total:,}".replace(",", "."), "CONTRIBUIÇÕES", f"{fmt(first)} – hoje")
           + col(750, f"{best}", "MAIOR SEQUÊNCIA (DIAS)", f"{fmt(bs)} – {fmt(be)}") + "</svg>")
    open("assets/activity.svg", "w", encoding="utf-8").write(svg)
    print(total, best, bs, be)


try:
    main()
except Exception as e:
    print("aviso: card não atualizado:", repr(e))
