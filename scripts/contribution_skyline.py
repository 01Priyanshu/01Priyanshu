"""Render an animated isometric GitHub contribution skyline."""

import datetime as dt
from pathlib import Path

from design import TEAL, AMBER, WHITE, MUTED, LINE
from design import text, label, line, svg

ROOT = Path(__file__).resolve().parents[1]


def skyline_svg(days):
    first = dt.date.fromisoformat(min(days))
    last = dt.date.fromisoformat(max(days))

    grid_start = first - dt.timedelta(
        days=(first.weekday() + 1) % 7
    )

    total = sum(days.values())
    peak = max(days.values(), default=0)
    active = sum(count > 0 for count in days.values())

    body = label(
        36, 38, "SIGNAL / CONTRIBUTION SKYLINE", TEAL
    )

    body += label(
        1164, 38, str(last) + " UTC", MUTED, 11, "end"
    )

    metrics = [
        (f"{total:,}", "TOTAL CONTRIBUTIONS"),
        (str(active), "ACTIVE DAYS"),
        (str(peak), "PEAK DAILY CONTRIBUTIONS"),
    ]

    for index, (value, caption) in enumerate(metrics):
        x = 36 + index * 394
        body += text(x, 92, value, 34, WHITE, weight=500)
        body += label(x, 117, caption, MUTED, 10)

    body += line(36, 137, 1164, 137, LINE)

    buildings = []

    for date, count in sorted(days.items()):
        day = dt.date.fromisoformat(date)
        offset = (day - grid_start).days

        week = offset // 7
        row = offset % 7

        x = 55 + week * 19 + row * 13
        y = 350 + row * 12 - week

        height = 3 if count == 0 else (
            8 + 142 * count / max(peak, 1)
        )

        buildings.append((y, x, height, count, date))

    for y, x, height, count, date in sorted(buildings):
        width = 11
        depth = 6
        rise = 4

        top = y - height

        if count == 0:
            front = "#172b3c"
            side = "#102338"
            roof = "#25384a"
        elif count == peak:
            front = "#b98240"
            side = "#815a2d"
            roof = AMBER
        else:
            front = "#268e7d"
            side = "#1c625e"
            roof = TEAL

        body += f'''
        <g>
            <title>{date}: {count} contributions</title>

            <polygon
                points="{x},{top}
                        {x+width},{top}
                        {x+width},{y}
                        {x},{y}"
                fill="{front}"
            />

            <polygon
                points="{x+width},{top}
                        {x+width+depth},{top-rise}
                        {x+width+depth},{y-rise}
                        {x+width},{y}"
                fill="{side}"
            />

            <polygon
                points="{x},{top}
                        {x+depth},{top-rise}
                        {x+width+depth},{top-rise}
                        {x+width},{top}"
                fill="{roof}"
            />
        </g>
        '''

        if peak and count == peak:
            body += f'''
            <g class="motion">
                <polygon
                    points="{x},{top}
                            {x+depth},{top-rise}
                            {x+width+depth},{top-rise}
                            {x+width},{top}"
                    fill="{WHITE}">
                    <animate
                        attributeName="opacity"
                        values="0;0.8;0"
                        dur="3s"
                        repeatCount="indefinite"
                    />
                </polygon>
            </g>
            '''

    body += line(36, 445, 1164, 445, LINE)

    body += text(
        36, 476,
        f"{first:%b %d, %Y} — {last:%b %d, %Y}",
        14, MUTED
    )

    body += label(
        1164, 476,
        "HEIGHT / DAILY CONTRIBUTIONS",
        MUTED, 10, "end"
    )

    return svg(
        1200,
        505,
        "GitHub Contribution Skyline",
        body,
        f"Isometric skyline of real GitHub contributions. "
        f"{total} total contributions, {active} active days, "
        f"and {peak} peak daily contributions."
    )


def main():
    from update_stats import calendar

    days = calendar()
    content = skyline_svg(days)

    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)

    target = assets / "contribution-skyline.svg"
    temporary = assets / "contribution-skyline.svg.tmp"

    temporary.write_text(content, encoding="utf-8")
    temporary.replace(target)

    print("Generated contribution skyline from real GitHub data.")


if __name__ == "__main__":
    main()
