"""Render the public GitHub contribution calendar as a README image."""

import argparse
import re
from calendar import month_abbr
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.heading = []
        self.in_heading = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h2" and attrs.get("id") == "js-contribution-activity-description":
            self.in_heading = True
        if tag == "td" and "ContributionCalendar-day" in attrs.get("class", "").split():
            day, level = attrs.get("data-date"), attrs.get("data-level")
            if day and level is not None:
                self.days[date.fromisoformat(day)] = int(level)

    def handle_data(self, data):
        if self.in_heading:
            self.heading.append(data)

    def handle_endtag(self, tag):
        if tag == "h2":
            self.in_heading = False

    def total(self):
        heading = " ".join("".join(self.heading).split())
        match = re.match(r"([\d,]+) contributions?\b", heading)
        if not match or not 350 <= len(self.days) <= 380:
            raise ValueError("GitHub did not return a complete rolling contribution calendar")
        return int(match.group(1).replace(",", ""))


def render(calendar):
    total = calendar.total()
    start = min(calendar.days)
    end = max(calendar.days)
    week_start = start - timedelta(days=(start.weekday() + 1) % 7)
    colors = ("#252d44", "#24554e", "#347d66", "#5bb58e", "#a6efb8")
    elements = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 252" width="960" height="252" role="img" aria-labelledby="title description">',
        f'  <title id="title">{total:,} GitHub contributions in the past year</title>',
        f'  <desc id="description">Contribution calendar through {end:%B %d, %Y}.</desc>',
        '  <rect width="960" height="252" rx="12" fill="#151d30"/>',
        '  <path d="M12 0h936a12 12 0 0 1 10 6H2a12 12 0 0 1 10-6Z" fill="#75e2bd"/>',
        '  <g font-family="Consolas, Menlo, monospace" fill="#a6b8d1">',
        '    <text x="56" y="44" font-size="23" font-weight="bold" letter-spacing="2" fill="#e7f0f2">GITHUB CONTRIBUTIONS</text>',
        f'    <text x="904" y="43" text-anchor="end" font-size="20" font-weight="bold" fill="#75e2bd">{total:,} IN THE PAST YEAR</text>',
    ]
    for day, level in sorted(calendar.days.items()):
        week, weekday = divmod((day - week_start).days, 7)
        x, y = 56 + week * 16, 82 + weekday * 16
        if day.day == 1 and day < end - timedelta(days=14):
            elements.append(f'    <text x="{x}" y="70" font-size="13">{month_abbr[day.month].upper()}</text>')
        elements.append(f'    <rect x="{x}" y="{y}" width="12" height="12" fill="{colors[level]}"/>')

    elements.extend([
        f'    <text x="56" y="230" font-size="15">CALENDAR THROUGH {end:%d %b %Y}</text>',
        '    <text x="728" y="230" font-size="14">LESS</text>',
        '    <text x="866" y="230" font-size="14">MORE</text>',
    ])
    for index, color in enumerate(colors):
        x = 780 + index * 16
        elements.append(f'    <rect x="{x}" y="220" width="12" height="12" fill="{color}"/>')

    elements.extend(["  </g>", "</svg>", ""])
    return "\n".join(elements)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("username")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", args.username):
        parser.error("username must be a GitHub login")

    request = Request(
        f"https://github.com/users/{args.username}/contributions",
        headers={"User-Agent": "github-profile-contribution-card"},
    )
    calendar = ContributionCalendar()
    with urlopen(request, timeout=30) as response:
        calendar.feed(response.read().decode("utf-8"))
    calendar.close()
    args.output.write_text(render(calendar), encoding="utf-8", newline="\n")
    print(f"Rendered {calendar.total():,} contributions for {args.username}")


if __name__ == "__main__":
    main()
