import os
import json
import math
import urllib.request
import xml.etree.ElementTree as ET

from collections import Counter
from datetime import datetime, timezone, timedelta
from html import escape
from pathlib import Path


# ==========================================
# NEXUS / TELEMETRY CONFIGURATION
# ==========================================

USERNAME = "azridalimi"
TOKEN = os.environ["GITHUB_TOKEN"]

ASSETS = Path("assets")
ASSETS.mkdir(exist_ok=True)

NOW = datetime.now(timezone.utc)

CYAN = "#22D3EE"
BLUE = "#60A5FA"
PURPLE = "#A78BFA"
MINT = "#2DD4BF"
GOLD = "#FBBF24"
WHITE = "#F1F5F9"
MUTED = "#94A3B8"
BORDER = "#26344B"

COLORS = [
    CYAN,
    PURPLE,
    MINT,
    BLUE,
    GOLD,
    "#FB7185",
]


# ==========================================
# GITHUB API
# ==========================================

def api(url, payload=None):
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "NEXUS-Telemetry",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    data = None

    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode()

    request = urllib.request.Request(
        url,
        headers=headers,
        data=data,
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def graphql(query, variables):
    result = api(
        "https://api.github.com/graphql",
        {
            "query": query,
            "variables": variables,
        },
    )

    if result.get("errors"):
        messages = [
            error["message"]
            for error in result["errors"]
        ]
        raise RuntimeError("; ".join(messages))

    return result["data"]


print("Fetching GitHub profile...")

profile = api(
    f"https://api.github.com/users/{USERNAME}"
)

repositories = profile["public_repos"]
followers = profile["followers"]


# ==========================================
# REPOSITORIES AND LANGUAGE DISTRIBUTION
# ==========================================

print("Collecting repository statistics...")

languages = Counter()
stars = 0
cursor = None

repo_query = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    repositories(
      first: 50
      after: $cursor
      privacy: PUBLIC
      ownerAffiliations: OWNER
      isFork: false
    ) {
      pageInfo {
        hasNextPage
        endCursor
      }
      nodes {
        name
        stargazerCount
        languages(
          first: 100
          orderBy: {field: SIZE, direction: DESC}
        ) {
          edges {
            size
            node {
              name
            }
          }
        }
      }
    }
  }
}
"""

while True:
    result = graphql(
        repo_query,
        {
            "login": USERNAME,
            "cursor": cursor,
        },
    )

    repo_data = result["user"]["repositories"]

    for repo in repo_data["nodes"]:
        stars += repo["stargazerCount"]

        for edge in repo["languages"]["edges"]:
            language = edge["node"]["name"]
            languages[language] += edge["size"]

    if not repo_data["pageInfo"]["hasNextPage"]:
        break

    cursor = repo_data["pageInfo"]["endCursor"]


# ==========================================
# CONTRIBUTION CALENDAR
# ==========================================

print("Collecting contribution activity...")

calendar_query = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""

start = (
    NOW - timedelta(days=364)
).replace(
    hour=0,
    minute=0,
    second=0,
    microsecond=0,
)

calendar_result = graphql(
    calendar_query,
    {
        "login": USERNAME,
        "from": start.isoformat(),
        "to": NOW.isoformat(),
    },
)

calendar = calendar_result["user"][
    "contributionsCollection"
]["contributionCalendar"]

daily_counts = {}

for week in calendar["weeks"]:
    for day in week["contributionDays"]:
        daily_counts[day["date"]] = day["contributionCount"]

dates = [
    (start.date() + timedelta(days=i)).isoformat()
    for i in range(365)
]

counts = [
    daily_counts.get(date, 0)
    for date in dates
]

contributions = sum(counts)
active_days = sum(1 for value in counts if value > 0)

recent = counts[-30:]


# ==========================================
# STREAK CALCULATION
# ==========================================

current_streak = 0
longest_streak = 0
running_streak = 0

for value in counts:
    if value > 0:
        running_streak += 1
        longest_streak = max(
            longest_streak,
            running_streak,
        )
    else:
        running_streak = 0

# Do not break the streak while today is unfinished.

streak_days = counts if counts[-1] else counts[:-1]

for value in reversed(streak_days):
    if value == 0:
        break
    current_streak += 1


# ==========================================
# SVG DESIGN SYSTEM
# ==========================================

def svg_start(width, height):
    return f"""
<svg xmlns="http://www.w3.org/2000/svg"
     width="{width}" height="{height}"
     viewBox="0 0 {width} {height}">

  <defs>

    <linearGradient id="bg" x2="1" y2="1">
      <stop stop-color="#0B1120"/>
      <stop offset=".55" stop-color="#10182C"/>
      <stop offset="1" stop-color="#14132C"/>
    </linearGradient>

    <linearGradient id="accent">
      <stop stop-color="#22D3EE"/>
      <stop offset=".5" stop-color="#60A5FA"/>
      <stop offset="1" stop-color="#A78BFA"/>
    </linearGradient>

    <linearGradient id="area" x1="0" y1="0" x2="0" y2="1">
      <stop stop-color="#22D3EE" stop-opacity=".24"/>
      <stop offset="1" stop-color="#22D3EE"
            stop-opacity="0"/>
    </linearGradient>

    <pattern id="grid" width="28" height="28"
             patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28"
            fill="none"
            stroke="#94A3B8"
            stroke-width=".5"
            opacity=".1"/>
    </pattern>

  </defs>

  <rect x="2" y="2"
        width="{width - 4}" height="{height - 4}"
        rx="22" fill="url(#bg)"
        stroke="{BORDER}" stroke-width="1.5"/>

  <rect x="2" y="2"
        width="{width - 4}" height="{height - 4}"
        rx="22" fill="url(#grid)"/>
"""


def text(x, y, value, size=18, color=WHITE,
         weight=400, anchor="start", mono=False):
    font = (
        "monospace"
        if mono
        else "Arial, Helvetica, sans-serif"
    )

    value = escape(str(value))

    return f"""
  <text x="{x}" y="{y}"
        font-family="{font}"
        font-size="{size}"
        font-weight="{weight}"
        text-anchor="{anchor}"
        fill="{color}">{value}</text>
"""


def line(x1, y1, x2, y2, color=BORDER):
    return f"""
  <line x1="{x1}" y1="{y1}"
        x2="{x2}" y2="{y2}"
        stroke="{color}" stroke-width="1"/>
"""


def dot(x, y, color):
    return f"""
  <circle cx="{x}" cy="{y}" r="4" fill="{color}">
    <animate attributeName="opacity"
             values=".3;1;.3"
             dur="3s" repeatCount="indefinite"/>
  </circle>
"""


def save_svg(filename, content):
    content = content.strip() + "\n</svg>\n"

    # Validate XML before saving.
    ET.fromstring(content)

    path = ASSETS / filename
    path.write_text(content, encoding="utf-8")

    print(f"Generated: {path}")


# ==========================================
# DASHBOARD 01 / DEVELOPER TELEMETRY
# ==========================================

svg = svg_start(1200, 450)

svg += dot(36, 38, MINT)

svg += text(
    52, 44,
    "DEVELOPER TELEMETRY",
    19, CYAN, 600, mono=True,
)

svg += text(
    1160, 44,
    "AUTO-GENERATED",
    16, MUTED,
    anchor="end", mono=True,
)

svg += line(35, 65, 1165, 65)

metrics = [
    ("PUBLIC REPOS", repositories, CYAN),
    ("CONTRIBUTIONS", contributions, PURPLE),
    ("STARS", stars, GOLD),
    ("FOLLOWERS", followers, MINT),
]

for index, (label, value, color) in enumerate(metrics):
    x = 48 + index * 285

    svg += text(
        x, 107,
        label,
        17, MUTED, 500, mono=True,
    )

    svg += text(
        x, 163,
        f"{value:,}",
        48, color, 700,
    )

    if index < 3:
        svg += line(
            x + 246, 89,
            x + 246, 171,
        )

svg += line(35, 192, 1165, 192)

svg += text(
    40, 228,
    "CONTRIBUTION ACTIVITY",
    18, WHITE, 600, mono=True,
)

svg += text(
    1160, 228,
    "LAST 30 DAYS",
    16, MUTED,
    anchor="end", mono=True,
)

# Chart grid

for y in [255, 290, 325, 360]:
    svg += f"""
  <path d="M40 {y} H1160"
        stroke="{BORDER}"
        stroke-width="1"
        stroke-dasharray="4 7"/>
"""

maximum = max(max(recent), 1)

points = []

for i, value in enumerate(recent):
    x = 40 + i * (1120 / 29)
    y = 360 - (value / maximum) * 105

    points.append(
        f"{x:.2f},{y:.2f}"
    )

point_string = " ".join(points)

svg += f"""
  <polygon points="40,360 {point_string} 1160,360"
           fill="url(#area)"/>

  <polyline points="{point_string}"
            fill="none"
            stroke="url(#accent)"
            stroke-width="3.5"
            stroke-linejoin="round"
            stroke-linecap="round"/>
"""

for i, value in enumerate(recent):
    x = 40 + i * (1120 / 29)
    y = 360 - (value / maximum) * 105

    svg += f"""
  <circle cx="{x:.2f}" cy="{y:.2f}"
          r="3" fill="{CYAN}"/>
"""

svg += text(
    40, 390,
    dates[-30],
    14, MUTED, mono=True,
)

svg += text(
    600, 390,
    f"{sum(recent):,} contributions",
    15, CYAN,
    anchor="middle", mono=True,
)

svg += text(
    1160, 390,
    dates[-1],
    14, MUTED,
    anchor="end", mono=True,
)

svg += line(35, 405, 1165, 405)

svg += text(
    40, 432,
    "NEXUS / GITHUB API",
    14, MUTED, mono=True,
)

svg += text(
    1160, 432,
    NOW.strftime("UPDATED %d %b %Y · %H:%M UTC").upper(),
    14, MUTED,
    anchor="end", mono=True,
)

save_svg("telemetry.svg", svg)


# ==========================================
# DASHBOARD 02 / LANGUAGE DISTRIBUTION
# ==========================================

svg = svg_start(590, 350)

svg += dot(30, 35, PURPLE)

svg += text(
    46, 41,
    "LANGUAGE DISTRIBUTION",
    18, PURPLE, 600, mono=True,
)

svg += line(28, 62, 562, 62)

total_bytes = sum(languages.values())

items = languages.most_common(5)

other_bytes = total_bytes - sum(
    size for _, size in items
)

if other_bytes > 0:
    items.append(("Other", other_bytes))

cx = 145
cy = 193
radius = 87
circumference = 2 * math.pi * radius

svg += f"""
  <circle cx="{cx}" cy="{cy}" r="{radius}"
          fill="none"
          stroke="{BORDER}" stroke-width="24"/>
"""

offset = 0

for index, (name, size) in enumerate(items):
    if not total_bytes:
        break

    fraction = size / total_bytes
    length = fraction * circumference
    color = COLORS[index]

    svg += f"""
  <circle cx="{cx}" cy="{cy}" r="{radius}"
          fill="none"
          stroke="{color}"
          stroke-width="24"
          stroke-dasharray="{length:.3f} {circumference-length:.3f}"
          stroke-dashoffset="{-offset:.3f}"
          transform="rotate(-90 {cx} {cy})"/>
"""

    offset += length

    y = 107 + index * 34

    svg += f"""
  <circle cx="276" cy="{y-5}"
          r="5" fill="{color}"/>
"""

    label = name if len(name) <= 15 else name[:14] + "…"

    svg += text(
        291, y,
        label,
        17, WHITE, 500,
    )

    svg += text(
        560, y,
        f"{fraction * 100:.1f}%",
        16, color,
        anchor="end", mono=True,
    )

svg += text(
    cx, 193,
    len(languages),
    40, WHITE, 700,
    anchor="middle",
)

svg += text(
    cx, 218,
    "LANGUAGES",
    12, MUTED,
    anchor="middle", mono=True,
)

if not items:
    svg += text(
        285, 190,
        "No language data",
        18, MUTED,
    )

svg += line(28, 308, 562, 308)

svg += text(
    295, 334,
    "BY CODE SIZE / PUBLIC NON-FORK REPOS",
    13, MUTED,
    anchor="middle", mono=True,
)

save_svg("languages.svg", svg)


# ==========================================
# DASHBOARD 03 / CONTRIBUTION STREAK
# ==========================================

svg = svg_start(590, 350)

svg += dot(30, 35, MINT)

svg += text(
    46, 41,
    "CONTRIBUTION STREAK",
    18, MINT, 600, mono=True,
)

svg += line(28, 62, 562, 62)

# Decorative circular display

svg += f"""
  <circle cx="145" cy="190" r="88"
          fill="none"
          stroke="{BORDER}"
          stroke-width="2"/>

  <circle cx="145" cy="190" r="78"
          fill="none"
          stroke="{MINT}"
          stroke-width="2"
          stroke-dasharray="35 15 5 12">

    <animateTransform
      attributeName="transform"
      type="rotate"
      from="0 145 190"
      to="360 145 190"
      dur="35s"
      repeatCount="indefinite"/>

  </circle>

  <circle cx="145" cy="190" r="65"
          fill="#10252D"
          stroke="{MINT}"
          stroke-opacity=".3"/>
"""

svg += text(
    145, 197,
    current_streak,
    42, WHITE, 700,
    anchor="middle",
)

svg += text(
    145, 221,
    "DAYS",
    14, MINT,
    anchor="middle", mono=True,
)

streak_metrics = [
    ("CURRENT STREAK", current_streak, MINT),
    ("LONGEST STREAK", longest_streak, GOLD),
    ("ACTIVE DAYS", active_days, CYAN),
]

for index, (label, value, color) in enumerate(streak_metrics):
    y = 104 + index * 68

    svg += text(
        265, y,
        label,
        15, MUTED, mono=True,
    )

    svg += text(
        265, y + 30,
        f"{value} days",
        25, color, 700,
    )

svg += line(28, 308, 562, 308)

svg += text(
    295, 334,
    "ROLLING 365-DAY WINDOW",
    13, MUTED,
    anchor="middle", mono=True,
)

save_svg("streak.svg", svg)

print("NEXUS telemetry generated successfully.")
