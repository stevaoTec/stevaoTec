import os, json, urllib.request, html
from pathlib import Path

query = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionCount contributionLevel}}}}}}"""
req=urllib.request.Request("https://api.github.com/graphql",data=json.dumps({"query":query,"variables":{"login":"stevaoTec"}}).encode(),headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json","User-Agent":"stevaoTec-profile"})
with urllib.request.urlopen(req, timeout=30) as response:
    data=json.load(response)
if data.get("errors"):
    raise RuntimeError(str(data["errors"]))
calendar=data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
colors={"NONE":"#26383a","FIRST_QUARTILE":"#47655b","SECOND_QUARTILE":"#80916b","THIRD_QUARTILE":"#b49a61","FOURTH_QUARTILE":"#c6534a"}
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 265" role="img">','<rect width="1000" height="265" rx="12" fill="#131d22"/>','<circle cx="880" cy="56" r="30" fill="#a7353a"/>','<path d="M0 90 90 65 170 90 260 34 340 90 420 58 540 90 660 45 780 90 910 67 1000 94V112H0Z" fill="#26383a"/>','<text x="25" y="35" font-size="20" fill="#d6b77b" font-family="serif">記録 · CHRONICLE OF CONTRIBUTIONS</text>',f'<text x="25" y="61" font-size="14" fill="#e7dfce">{calendar["totalContributions"]} contribuições no período exibido</text>']
for i,week in enumerate(calendar["weeks"]):
    for day in week["contributionDays"]:
        x=25+i*17
        y=105+day["weekday"]*17
        color=colors.get(day["contributionLevel"],colors["NONE"])
        title=html.escape(f'{day["date"]}: {day["contributionCount"]} contribuições')
        out.append(f'<rect x="{x}" y="{y}" width="14" height="14" rx="2" fill="{color}"><title>{title}</title></rect>')
out.append('<text x="25" y="246" font-size="13" fill="#bfc6b5">Menos</text>')
for i,color in enumerate(colors.values()):
    out.append(f'<rect x="{80+i*17}" y="234" width="13" height="13" rx="2" fill="{color}"/>')
out.append('<text x="170" y="246" font-size="13" fill="#bfc6b5">Mais</text><text x="970" y="246" text-anchor="end" fill="#d6b77b" font-size="13">Every commit is a step.</text></svg>')
Path("assets/contributions.svg").write_text("".join(out), encoding="utf-8")
