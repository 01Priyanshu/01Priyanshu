"""Generate the profile README and original SVG artwork from profile.json."""
import json
from pathlib import Path
from html import escape

from design import (NAVY, PANEL, LINE, TEAL, AMBER, WHITE, MUTED, DIM, SANS,
                    MONO, SERIF, text, label, rect, line, svg)

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def hero(p):
    b = '<rect x="756" y="1" width="443" height="438" rx="20" fill="url(#grid)"/>'
    b += '<circle cx="965" cy="219" r="230" fill="url(#halo)"/>'
    b += label(42, 42, "SIGNAL / " + p["username"], TEAL)
    b += label(1158, 42, "DATA · MODELS · INSIGHT", MUTED, 11, "end")
    b += text(42, 129, p["name"], 61, WHITE, weight=650, extra='letter-spacing="-2"')
    b += text(42, 194, "Finding the signal.", 46, WHITE, SERIF,
              extra='font-style="italic"')
    b += text(42, 248, p["headline"], 24, MUTED)
    b += line(42, 286, 681, 286)
    b += label(42, 325, "ARIZONA STATE UNIVERSITY", TEAL, 13)
    b += text(42, 356, p["education"], 21, WHITE)
    b += text(42, 388, f'{p["location"]}  /  Expected {p["graduation"]}', 17, MUTED)
    # Abstract signal graphic: decorative geometry, not measured data.
    b += '<g fill="none" stroke="#56e0c2">'
    for r in [66, 105, 150]:
        b += f'<circle cx="970" cy="215" r="{r}" opacity=".14"/>'
    b += '<circle class="pulse" cx="970" cy="215" r="150" stroke-dasharray="2 12"/>'
    b += '</g>'
    b += line(798,215,1142,215,LINE) + line(970,59,970,371,LINE)
    points = "785,268 830,246 863,263 903,198 944,222 982,158 1021,180 1063,135 1127,155"
    b += f'<polyline points="{points}" fill="none" stroke="url(#signal)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<polyline class="trace" points="{points}" fill="none" stroke="{WHITE}" stroke-width="1.3" opacity=".6"/>'
    for x,y,c in [(830,246,TEAL),(903,198,TEAL),(982,158,AMBER),(1063,135,AMBER)]:
        b += f'<circle cx="{x}" cy="{y}" r="5" fill="{NAVY}" stroke="{c}" stroke-width="2"/>'
    path = "M785 268 L830 246 L863 263 L903 198 L944 222 L982 158 L1021 180 L1063 135 L1127 155"
    b += (f'<g class="motion"><circle r="7" fill="{AMBER}" stroke="{WHITE}" stroke-width="1.5">'
          f'<animateMotion path="{path}" dur="6s" repeatCount="indefinite"/></circle>'
          f'<circle cx="970" cy="215" r="150" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="65 878">'
          '<animateTransform attributeName="transform" type="rotate" from="0 970 215" to="360 970 215" dur="12s" repeatCount="indefinite"/></circle></g>')
    b += label(970, 355, "ASK / BUILD / EVALUATE", MUTED, 11, "middle")
    b += rect(1034,380,124,27,NAVY,LINE,13)
    b += f'<circle class="breathe" cx="1049" cy="393.5" r="3" fill="{TEAL}"/>'
    b += label(1061,397,"LET'S BUILD",TEAL,9)
    return svg(1200,440,"Priyanshu Patra — Data Science & Applied ML",b,
               "M.S. Data Science, Analytics & Engineering at Arizona State University. Tempe, Arizona. Expected graduation May 2027. Abstract animated signal artwork.")


def typing_line():
    phrases = ["Exploring data. Testing ideas.",
               "Building with Python and SQL.",
               "Evaluating models and retrieval."]
    b = text(36,55,">",26,TEAL,MONO,weight=600)
    b += '<defs><clipPath id="type-clip"><rect x="84" y="22" width="850" height="44"><animate attributeName="width" values="0;850;850;0;0;850;850;0;0;850;850;0;0" keyTimes="0;.10;.24;.30;.333;.433;.573;.633;.666;.766;.906;.966;1" dur="18s" repeatCount="indefinite"/></rect></clipPath></defs>'
    visibility = [
        ("1;1;0;0", "0;.30;.333;1"),
        ("0;0;1;1;0;0", "0;.333;.334;.633;.666;1"),
        ("0;0;1;1;0", "0;.666;.667;.966;1")]
    b += '<g class="motion" clip-path="url(#type-clip)">'
    for i,phrase in enumerate(phrases):
        values,times = visibility[i]
        b += f'<g opacity="{1 if i==0 else 0}">'
        b += text(84,55,phrase,24,WHITE,MONO)
        b += f'<animate attributeName="opacity" values="{values}" keyTimes="{times}" calcMode="discrete" dur="18s" repeatCount="indefinite"/></g>'
    b += '</g>'
    b += '<g class="still">'+text(84,55,phrases[0],24,WHITE,MONO)+'</g>'
    b += label(1164,51,"ALWAYS CURIOUS",MUTED,11,"end")
    return svg(1200,84,"Exploring data, building software, evaluating models",b,
               "Animated typing line: Exploring data. Testing ideas. Building with Python and SQL. Evaluating models and retrieval.")


def project(p):
    b = label(30,35,p["category"],TEAL,10)
    b += label(548,35,p["number"],DIM,12,"end")
    b += text(30,87,p["title"],35,WHITE,weight=650,extra='letter-spacing="-1"')
    b += text(30,117,p["subtitle"],18,MUTED)
    b += line(30,138,550,138)
    for i,t in enumerate(p["description"]):
        b += text(30,169+25*i,t,19,WHITE)
    b += text(30,253,p["metric"],40,AMBER,MONO,weight=500)
    b += text(30,280,p["metric_label"],17,WHITE)
    b += text(30,305,p["metric_note"],13,MUTED)
    b += line(30,327,550,327)
    b += text(30,354,p["stack"],13,MUTED,MONO)
    b += text(550,354,"↗",24,TEAL,anchor="end")
    return svg(580,380,p["title"],b,p["alt"])


def wide_project(p):
    b = label(36,37,p["category"],TEAL,12)
    b += label(1164,37,p["number"],DIM,12,"end")
    b += text(36,99,p["title"],38,WHITE,weight=650,extra='letter-spacing="-1"')
    b += text(36,136,p["subtitle"],22,MUTED)
    for i,t in enumerate(p["description"]):
        b += text(36,183+30*i,t,20,WHITE)
    b += line(36,239,1164,239)
    b += text(36,273,p["stack"],15,MUTED,MONO)
    b += text(1164,273,"↗",27,TEAL,anchor="end")
    b += line(798,72,798,219)
    b += text(838,120,p["metric"],39,AMBER,MONO,weight=500)
    b += text(838,158,p["metric_label"],19,WHITE)
    b += text(838,191,"3B + 7B query rewriters",16,MUTED)
    return svg(1200,300,p["title"],b,p["alt"])


def experience():
    b = label(36,37,"THE PATH / LEARNING + TEACHING",TEAL)
    b += label(1164,37,"2020 → 2027",MUTED,11,"end")
    b += line(59,88,59,298,LINE,extra='stroke-width="2"')
    entries = [
        (95,"2026 / ARIZONA STATE UNIVERSITY", "Instructional Assistant & Grader",
         "CSE 205: OOP & Data Structures  /  CSE 511: Data Processing at Scale",TEAL),
        (190,"2025–2027 / ARIZONA STATE UNIVERSITY", "M.S. Data Science, Analytics & Engineering",
         "Computing & Decision Analytics  /  Expected May 2027",AMBER),
        (285,"2020–2024 / SRM INSTITUTE OF SCIENCE AND TECHNOLOGY", "B.Tech Computer Science & Engineering",
         "From programming foundations to applied data science.",MUTED)]
    for y,cap,title,detail,color in entries:
        b += f'<circle cx="59" cy="{y}" r="6" fill="{NAVY}" stroke="{color}" stroke-width="2"/>'
        b += label(88,y-10,cap,color,11)
        b += text(88,y+21,title,24,WHITE,weight=550)
        b += text(88,y+48,detail,17,MUTED)
    return svg(1200,366,"Learning and teaching",b)


def toolkit():
    b = label(36,37,"TOOLKIT / CHOOSE THE TOOL FOR THE QUESTION",TEAL)
    groups = [
        (36,"01 / ANALYZE",["Python · SQL · Pandas","NumPy · Statsmodels","Power BI · Tableau · Excel"]),
        (430,"02 / MODEL",["Scikit-learn · PyTorch","NLP · Information retrieval","LangGraph · Model evaluation"]),
        (824,"03 / BUILD",["PostgreSQL · Neo4j","Flask · FastAPI · Streamlit","Docker · Git · Cloud tools"])]
    for x,title,items in groups:
        b += label(x,87,title,AMBER,12)
        for i,t in enumerate(items): b += text(x,123+32*i,t,19,WHITE)
    b += line(410,70,410,200) + line(804,70,804,200)
    return svg(1200,233,"Data science toolkit",b)


def footer(p):
    b = label(36,37,"NEXT / LET'S MAKE SOMETHING USEFUL",TEAL)
    b += text(36,92,"Good questions. Careful experiments. Useful software.",32,WHITE,SERIF,
              extra='font-style="italic"')
    b += text(36,131,"Open to data science, analytics, BI, and ML opportunities.",21,MUTED)
    b += label(1164,170,p["username"]+" / SIGNAL",DIM,11,"end")
    return svg(1200,194,"Let's connect",b)


def readme(p):
    cards = []
    standard = [q for q in p["projects"] if not q.get("wide")]
    for i in range(0,len(standard),2):
        cells = []
        for q in standard[i:i+2]:
            cells.append(f'<td width="50%"><a href="{q["url"]}"><img src="assets/{q["slug"]}.svg" width="100%" alt="{escape(q["alt"],quote=True)}" /></a></td>')
        cards.append("<tr>\n"+"\n".join(cells)+"\n</tr>")
    for q in p["projects"]:
        if q.get("wide"):
            cards.append(f'<tr><td colspan="2"><a href="{q["url"]}"><img src="assets/{q["slug"]}.svg" width="100%" alt="{escape(q["alt"],quote=True)}" /></a></td></tr>')
    notes = "\n\n".join(f'**[{q["title"]}]({q["url"]})** — {q["notes"]}' for q in p["projects"])
    return f'''<!-- Generated by scripts/generate_profile.py. Edit profile.json or the generator, then regenerate. -->
<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Priyanshu Patra — Data science, applied ML, and clear decisions. M.S. Data Science, Analytics &amp; Engineering at Arizona State University; expected May 2027." />
</p>

<img src="assets/signal.svg" width="100%" alt="Exploring data. Testing ideas. Building with Python and SQL. Evaluating models and retrieval." />

<p align="center">
  <a href="{p["portfolio"]}"><strong>Portfolio ↗</strong></a> &nbsp; · &nbsp;
  <a href="{p["linkedin"]}"><strong>LinkedIn ↗</strong></a> &nbsp; · &nbsp;
  <a href="mailto:{p["email"]}"><strong>Email ↗</strong></a>
</p>

### Hi, I'm Priyanshu.

I'm pursuing my **M.S. in Data Science, Analytics & Engineering at Arizona State University (4.0 GPA)**, with a concentration in Computing & Decision Analytics. I work across data analysis, statistical modeling, applied machine learning, and information retrieval.

I like work where I can ask a useful question, build something, and check whether it actually helps. That has taken me from county-level energy analysis and business dashboards to multi-agent ranking systems and database performance experiments.

**Based in Tempe, Arizona · Expected graduation: May 2027**

### Selected work

<table>
{chr(10).join(cards)}
</table>

<details>
<summary><strong>What I contributed & what we measured</strong></summary>

{notes}

Measurements describe the stated evaluation or workload; results can vary across tasks, data, and machines.

</details>

### Research & exploration

**[Multimodal Reasoning-Intensive Retrieval (MMR / MM-RQR)](https://github.com/HectorHernandez1/CSE576-project)** · Team research on vision-language query rewriting with a fixed retriever, evaluated on **MRMR using nDCG@10**. My work focused on an **evidence-anchor guardrail** for 3B and 7B rewriters, automated tests, and comparison scripts to investigate lost query details and support reproducible evaluation.

### Analytics in practice

| Project | What I explored | Tools |
| :--- | :--- | :--- |
| [E-Commerce Sales Dashboard](https://github.com/01Priyanshu/Ecommerce-sales-analysis) | Sales, profit, purchasing patterns, and category comparisons | Power BI, DAX |
| [British Airways Reviews](https://github.com/01Priyanshu/british-airways-reviews-tableau) | 1,300+ customer reviews across ratings, aircraft, and routes | Tableau |
| [Call Centre Performance](https://github.com/01Priyanshu/CallCentre_Performance_Dashboard) | Call volume, satisfaction, and representative KPIs | Excel, Power Pivot, DAX |
| [Food Insecurity & Coverage](https://github.com/01Priyanshu/CAFB-food-insecurity-dashboard) | Food insecurity and food bank coverage gaps across DC, MD, and VA | Excel, Pivot Tables |

### Tools I work with

<img src="assets/toolkit.svg" width="100%" alt="Analyze: Python, SQL, Pandas, NumPy, Statsmodels, Power BI, Tableau and Excel. Model: Scikit-learn, PyTorch, NLP, information retrieval, LangGraph and evaluation. Build: PostgreSQL, Neo4j, Flask, FastAPI, Streamlit, Docker and Git." />

### Learning & teaching

<img src="assets/journey.svg" width="100%" alt="2026: ASU Instructional Assistant for CSE 205 and Grader for CSE 511. 2025–2027: ASU M.S. in Data Science, Analytics and Engineering. 2020–2024: SRM B.Tech in Computer Science and Engineering." />

Alongside my graduate work, I support students as an **Instructional Assistant for CSE 205** and a **Grader for CSE 511** at ASU. Explaining code, investigating unexpected outputs, and checking work carefully are part of my week.

### On GitHub

<img src="assets/github-stats.svg" width="100%" alt="GitHub public profile snapshot: public repositories, primary languages and contributions in the last 365 days. Language distribution counts repositories by their primary language." />

<img src="assets/activity-wave.svg" width="100%" alt="Animated weekly contribution chart, generated from actual GitHub calendar counts over the last 26 weeks. The current week is partial." />

<img src="assets/activity.svg" width="100%" alt="GitHub contribution calendar for the trailing year. Counts reflect GitHub's calendar and do not measure code quality or hours worked." />

### Contribution snake

<img src="assets/contribution-snake.svg" width="100%" alt="An animated amber snake eats the teal squares in my real GitHub contribution grid." />

<p><sub>Generated from public GitHub data. Scheduled to refresh daily; the snapshot date is printed on each card.</sub></p>

<a href="{p["portfolio"]}"><img src="assets/connect.svg" width="100%" alt="Let's connect. Open to data science, analytics, business intelligence and ML opportunities." /></a>

<p align="center"><a href="{p["portfolio"]}">Explore my portfolio</a> &nbsp; · &nbsp; <a href="{p["linkedin"]}">Connect on LinkedIn</a></p>
'''


def main():
    p = json.loads((ROOT / "profile.json").read_text(encoding="utf-8"))
    ASSETS.mkdir(exist_ok=True)
    outputs = {"hero.svg": hero(p), "signal.svg":typing_line(), "toolkit.svg":toolkit(),
               "journey.svg":experience(), "connect.svg":footer(p)}
    outputs.update({q["slug"]+".svg": wide_project(q) if q.get("wide") else project(q)
                    for q in p["projects"]})
    for name,content in outputs.items(): (ASSETS/name).write_text(content,encoding="utf-8")
    (ROOT/"README.md").write_text(readme(p),encoding="utf-8")
    print(f"Generated README.md and {len(outputs)} original SVG assets.")


if __name__ == "__main__": main()
