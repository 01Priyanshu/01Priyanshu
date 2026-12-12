"""Fetch real public GitHub data and render stats/calendar SVGs.

Uses only the Python standard library. GITHUB_TOKEN is optional locally;
GitHub Actions supplies its built-in token. Never generates example metrics.
"""
import datetime as dt
from collections import Counter
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.request

from design import (NAVY, LINE, TEAL, AMBER, WHITE, MUTED, DIM, MONO,
                    text, label, line, svg)

ROOT = Path(__file__).resolve().parents[1]
USER = json.loads((ROOT/"profile.json").read_text(encoding="utf-8"))["username"]
TOKEN = os.environ.get("GITHUB_TOKEN", "")
TODAY = dt.datetime.now(dt.timezone.utc).date()
PALETTE = ["#172b3c", "#1c625e", "#268e7d", "#3dbaa1", TEAL]
LANG_COLORS = [TEAL, AMBER, "#80b6f4", "#baacf1", "#e39cba", "#9aafbf"]


def request(url, payload=None, authenticated=True):
    headers = {"User-Agent":"01Priyanshu-profile", "Accept":"application/vnd.github+json"}
    if authenticated and TOKEN and url.startswith("https://api.github.com/"):
        headers["Authorization"] = "Bearer " + TOKEN
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    if data is not None: headers["Content-Type"] = "application/json"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=data, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as response:
                return response.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == 2: raise
        except urllib.error.URLError:
            if attempt == 2: raise
        time.sleep(2 ** attempt)


def public_profile():
    user = json.loads(request(f"https://api.github.com/users/{USER}"))
    repos = []
    page = 1
    while True:
        batch = json.loads(request(f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}"))
        if not isinstance(batch, list): raise ValueError("GitHub did not return repositories")
        repos.extend(r for r in batch if not r.get("private"))
        if len(batch) < 100: break
        page += 1
    return user, repos


class CalendarParser(HTMLParser):
    """Read the publicly rendered GitHub calendar, including exact tooltips."""
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.tooltips = {}
        self.target = None
        self.buffer = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a and "id" in a:
            self.cells[a["id"]] = a["data-date"]
        if tag == "tool-tip":
            self.target = a.get("for")
            self.buffer = []

    def handle_data(self, data):
        if self.target: self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self.target:
            self.tooltips[self.target] = "".join(self.buffer).strip()
            self.target = None
            self.buffer = []

    def days(self):
        result = {}
        for id_, date in self.cells.items():
            raw = self.tooltips.get(id_, "")
            if raw.startswith("No contributions"):
                result[date] = 0
            else:
                match = re.match(r"([\d,]+) contributions?\b", raw)
                if match: result[date] = int(match.group(1).replace(",", ""))
        return result


def calendar():
    start = TODAY - dt.timedelta(days=364)
    if TOKEN:
        try:
            query = """query($login:String!) {
              user(login:$login) {
                contributionsCollection {
                  contributionCalendar {
                    weeks { contributionDays { date contributionCount } }
                  }
                }
              }
            }"""
            result = json.loads(request("https://api.github.com/graphql",
                                        {"query":query,"variables":{"login":USER}}))
            if result.get("errors"): raise ValueError("Contribution query was not accepted")
            weeks = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
            days = {d["date"]:d["contributionCount"] for w in weeks for d in w["contributionDays"]}
            return validate_calendar(days, start)
        except (urllib.error.URLError, ValueError, KeyError, TypeError):
            # Public HTML is a fallback; never print token or response headers.
            print("Using GitHub's public contribution calendar.")
    parser = CalendarParser()
    parser.feed(request(f"https://github.com/users/{USER}/contributions",authenticated=False))
    return validate_calendar(parser.days(), start)


def validate_calendar(days, start):
    selected = {}
    for i in range(365):
        date = str(start + dt.timedelta(days=i))
        if date not in days or not isinstance(days[date], int) or days[date] < 0:
            raise ValueError(f"Calendar is incomplete at {date}; keeping existing cards.")
        selected[date] = days[date]
    return selected


def stats_svg(user, repos, days):
    original = [r for r in repos if not r["fork"]]
    counts = Counter(r["language"] for r in original if r.get("language"))
    b = label(36,38,"PUBLIC PROFILE / REPOSITORY SNAPSHOT",TEAL)
    b += label(1164,38,str(TODAY)+" UTC",MUTED,11,"end")
    metrics = [(len(repos),"PUBLIC REPOSITORIES"),
               (len(counts),"PRIMARY LANGUAGES / NON-FORK REPOS"),
               (sum(days.values()),"CONTRIBUTIONS / LAST 365 DAYS")]
    for i,(value,caption) in enumerate(metrics):
        x=36+i*394
        b += text(x,109,f"{value:,}",46,WHITE,MONO,weight=500)
        b += label(x,140,caption,MUTED,10)
    b += line(410,69,410,151)+line(804,69,804,151)
    b += line(36,169,1164,169)
    b += label(36,199,"PRIMARY LANGUAGE / PUBLIC NON-FORK REPOSITORIES",MUTED,10)
    top = counts.most_common(5)
    remainder = sum(counts.values()) - sum(v for _,v in top)
    if remainder: top.append(("Other",remainder))
    total = sum(counts.values())
    if not total:
        b += text(36,240,"No primary-language data available.",18,MUTED)
    else:
        x=36.0
        for i,(name,count) in enumerate(top):
            w=1128*count/total
            b += f'<rect x="{x:.2f}" y="218" width="{w:.2f}" height="9" fill="{LANG_COLORS[i]}"/>'
            x += w
            lx=36+i*188
            b += f'<circle cx="{lx+4}" cy="253" r="4" fill="{LANG_COLORS[i]}"/>'
            b += text(lx+16,258,name,13,WHITE)
            b += text(lx+16,279,f'{count} repo'+('s' if count!=1 else ''),12,MUTED,MONO)
    return svg(1200,304,f"GitHub public profile for {USER}",b,
               f"Snapshot {TODAY} UTC. {len(repos)} public repositories, {len(counts)} primary languages across public non-fork repositories, {sum(days.values())} GitHub contributions in the last 365 days. Language mix counts repositories by primary language, not skill or code volume.")


def activity_svg(days):
    first=dt.date.fromisoformat(min(days))
    grid_start=first-dt.timedelta(days=(first.weekday()+1)%7)
    peak=max(days.values(),default=0)
    colors = {}
    for date,count in days.items():
        colors[date] = 0 if not count else min(4,max(1,(count*4+max(peak,1)-1)//max(peak,1)))
    b=label(36,38,"ACTIVITY / A YEAR OF SMALL STEPS",TEAL)
    b+=label(1164,38,str(TODAY)+" UTC",MUTED,11,"end")
    b+=text(36,103,f"{sum(days.values()):,}",44,WHITE,MONO,weight=500)
    b+=text(36,131,"contributions",18,MUTED)
    b+=text(36,157,"in the last 365 days",14,MUTED)
    for row,caption in [(1,"M"),(3,"W"),(5,"F")]:
        b+=label(199,91+row*19,caption,DIM,10,"end")
    for date,count in sorted(days.items()):
        d=dt.date.fromisoformat(date)
        offset=(d-grid_start).days
        x=214+(offset//7)*18
        y=78+(offset%7)*19
        b+=f'<rect x="{x}" y="{y}" width="14" height="14" rx="3" fill="{PALETTE[colors[date]]}"><title>{date}: {count} contributions</title></rect>'
    b+=line(36,224,1164,224)
    b+=text(36,254,f"{first:%b %d, %Y} — {TODAY:%b %d, %Y}",14,MUTED,MONO)
    b+=label(974,253,"LESS",DIM,9,"end")
    for i,c in enumerate(PALETTE):
        b+=f'<rect x="{984+i*21}" y="242" width="14" height="14" rx="3" fill="{c}"/>'
    b+=label(1164,253,"MORE",DIM,9,"end")
    return svg(1200,279,f"GitHub contribution calendar for {USER}",b,
               f"{sum(days.values())} GitHub contributions across 365 days from {first} to {TODAY}. Contribution counts do not measure code quality or hours worked.")


def weekly_svg(days):
    sunday = TODAY - dt.timedelta(days=(TODAY.weekday()+1)%7)
    starts = [sunday-dt.timedelta(weeks=i) for i in range(25,-1,-1)]
    counts = [sum(days.get(str(start+dt.timedelta(days=d)),0) for d in range(7))
              for start in starts]
    peak = max(counts,default=0) or 1
    left,right,top,bottom = 72,1140,87,206
    pts = [(left+i*(right-left)/25,bottom-c*(bottom-top)/peak)
           for i,c in enumerate(counts)]
    path = 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)
    area = path+f' L{right} {bottom} L{left} {bottom} Z'
    b = label(36,38,"PULSE / WEEKLY CONTRIBUTIONS",TEAL)
    b += label(1164,38,str(TODAY)+" UTC",MUTED,11,"end")
    for value in [0,round(peak/2),peak]:
        y = bottom-value*(bottom-top)/peak
        b += line(left,y,right,y,LINE,extra='stroke-dasharray="2 6"')
        b += text(left-15,y+4,value,12,MUTED,MONO,anchor="end")
    b += f'<path d="{area}" fill="{TEAL}" fill-opacity=".08"/>'
    b += f'<path d="{path}" fill="none" stroke="{TEAL}" stroke-width="2.5" stroke-linejoin="round"/>'
    for x,y in pts:
        b += f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.8" fill="{TEAL}"/>'
    b += f'<g class="motion"><circle r="6" fill="{AMBER}" stroke="{WHITE}" stroke-width="1.5"><animateMotion path="{path}" dur="14s" repeatCount="indefinite"/></circle></g>'
    b += text(left,235,starts[0].strftime('%b %d'),12,MUTED,MONO)
    b += text(right,235,TODAY.strftime('%b %d'),12,MUTED,MONO,anchor="end")
    b += text(36,270,f'{sum(counts):,} contributions / last 26 weeks',15,WHITE,MONO)
    b += text(1164,270,'Current week is partial',13,MUTED,MONO,anchor="end")
    return svg(1200,292,f"Weekly GitHub contributions for {USER}",b,
               f"Real weekly GitHub contribution counts across 26 calendar weeks. Total {sum(counts)}. The current week is partial; movement follows the plotted counts.")


def main():
    user,repos=public_profile()
    days=calendar()
    # Fetch and validate every source before replacing either existing SVG.
    contents={"github-stats.svg":stats_svg(user,repos,days),
              "activity.svg":activity_svg(days),"activity-wave.svg":weekly_svg(days)}
    target=ROOT/"assets"
    target.mkdir(exist_ok=True)
    for name,value in contents.items():
        tmp=target/(name+".tmp")
        tmp.write_text(value,encoding="utf-8")
        tmp.replace(target/name)
    print(f"Updated three cards from real GitHub data ({len(days)} calendar days).")


if __name__=="__main__":main()
