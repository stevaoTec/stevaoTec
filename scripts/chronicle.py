"""Render the contribution calendar using the existing GitHub Actions token."""

import json
import os
from datetime import date
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}
"""
LEVELS = {
    "NONE": "#383035",
    "FIRST_QUARTILE": "#79413f",
    "SECOND_QUARTILE": "#ab514d",
    "THIRD_QUARTILE": "#d17964",
    "FOURTH_QUARTILE": "#f3b590",
}
MONTHS = ("Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez")


def fetch_calendar(token):
    payload = json.dumps({"query": QUERY, "variables": {"login": "stevaoTec"}}).encode()
    req = Request("https://api.github.com/graphql", data=payload, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": "stevaoTec-profile",
    })
    with urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(f"Falha ao consultar as contribuições: {result['errors']}")
    return result["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def display_date(iso_date):
    return date.fromisoformat(iso_date).strftime("%d/%m/%Y")


def render_calendar(calendar):
    weeks = calendar["weeks"]
    days = [day for week in weeks for day in week["contributionDays"]]
    active = [day for day in days if day["contributionCount"] > 0]
    last_active = max((day["date"] for day in active), default=None)
    total = f"{calendar['totalContributions']:,}".replace(",", ".")
    summary = f"{total} contribuições · {len(active)} dias com atividade"
    period = (
        f"{display_date(days[0]['date'])} a {display_date(days[-1]['date'])}"
        if days else "Sem registros no período"
    )
    previous_month = None
    previous_label_x = -100
    cells = []
    month_labels = []
    focus = ""
    for index, week in enumerate(weeks):
        x = 32 + index * 944 / max(1, len(weeks) - 1)
        if week["contributionDays"]:
            month = date.fromisoformat(week["contributionDays"][0]["date"]).month
            if month != previous_month and x - previous_label_x >= 32:
                month_labels.append(f'<text x="{x:.1f}" y="144">{MONTHS[month - 1]}</text>')
                previous_month = month
                previous_label_x = x
        for day in week["contributionDays"]:
            y = 156 + day["weekday"] * 17
            color = LEVELS.get(day["contributionLevel"], LEVELS["NONE"])
            count = day["contributionCount"]
            unit = "contribuição" if count == 1 else "contribuições"
            label = f"{display_date(day['date'])}: {count} {unit}"
            cells.append(
                f'<rect x="{x:.1f}" y="{y}" width="14" height="14" rx="3" fill="{color}">'
                f"<title>{label}</title></rect>"
            )
            if day["date"] == last_active:
                focus = (
                    f'<rect class="newest" x="{x - 2:.1f}" y="{y - 2}" width="18" height="18" '
                    'rx="4" fill="none" stroke="#ffdab2" stroke-width="1.5" opacity=".77"/>'
                )
    legend = "".join(
        f'<rect x="{86 + index * 18}" y="290" width="14" height="14" rx="3" fill="{color}"/>'
        for index, color in enumerate(LEVELS.values())
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="325" viewBox="0 0 1024 325"
  role="img" aria-labelledby="title desc">
<title id="title">Registro de contribuições do GitHub</title>
<desc id="desc">{escape(summary + ". " + period)}</desc>
<style>
@media (prefers-reduced-motion: no-preference) {{
  .newest {{ animation: lantern 4.6s ease-in-out infinite alternate; }}
  @keyframes lantern {{ from {{ opacity: .42; }} to {{ opacity: 1; }} }}
}}
</style>
<defs>
  <linearGradient id="ink" x2="100%" y2="100%"><stop stop-color="#362d31"/><stop offset="1" stop-color="#241f23"/></linearGradient>
  <clipPath id="frame"><rect width="1024" height="325" rx="13"/></clipPath>
</defs>
<g clip-path="url(#frame)">
  <rect width="1024" height="325" fill="url(#ink)"/>
  <circle cx="881" cy="58" r="38" fill="#b83334"/>
  <path d="M524 110 625 54l80 36 65-38 99 52 62-40 93 27v35H524Z" fill="#514049"/>
  <path d="M460 126q93-30 185-15 72 10 156-5 101-27 223 4v21H460Z" fill="#3e333c"/>
  <path d="M742 67q32 6 70 0m58-11q30 4 52 0m-264 20q32 4 61-1" fill="none" stroke="#d6b688" opacity=".55"/>
  <text x="32" y="49" fill="#f1e3ce" font-family="Georgia,serif" font-size="30">Contribuições no GitHub</text>
  <text x="32" y="81" fill="#f3c6a2" font-family="sans-serif" font-size="18" font-weight="700">{escape(summary)}</text>
  <text x="32" y="106" fill="#decfc1" font-family="sans-serif" font-size="14">{escape(period)}</text>
  <path d="M32 123h960" stroke="#d5b687" opacity=".33"/>
  <g fill="#dac7a6" font-family="sans-serif" font-size="13">{"".join(month_labels)}</g>
  {"".join(cells)}
  {focus}
  <path d="M32 279h960" stroke="#d5b687" opacity=".25"/>
  <g fill="#d1c7b4" font-family="sans-serif" font-size="13">
    <text x="32" y="302">Menos</text><text x="180" y="302">Mais</text>
    <text x="992" y="302" text-anchor="end">Dados do GitHub</text>
  </g>
  {legend}
  <rect x="9" y="9" width="1006" height="307" rx="8" fill="none" stroke="#d4b681" opacity=".38"/>
</g>
</svg>
'''


def main():
    calendar = fetch_calendar(os.environ["GH_TOKEN"])
    content = render_calendar(calendar)
    (ROOT / "assets" / "contributions.svg").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
