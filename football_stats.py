# Scraping link:
# https://www.cbssports.com/nfl/stats/player/scoring/nfl/regular/qualifiers/

import requests
from bs4 import BeautifulSoup

URL = "https://www.cbssports.com/nfl/stats/player/passing/nfl/postseason/qualifiers/"

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table")
rows = table.find_all("tr")

players = []

for row in rows[1:]:  # skip header
    cols = row.find_all("td")

    if len(cols) >= 6:
        name = cols[0].get_text(strip=True)
        team = cols[1].get_text(strip=True)
        position = cols[2].get_text(strip=True)
        touchdowns = cols[5].get_text(strip=True)

        players.append((name, position, team, touchdowns))

print("Top 20 NFL Players (Touchdowns)")
print("-" * 50)

for i, p in enumerate(players[:20], 1):
    print(f"{i}. {p[0]} | Position: {p[1]} | Team: {p[2]} | Touchdowns: {p[3]}")