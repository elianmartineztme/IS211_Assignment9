# Scraping link:
# https://en.wikipedia.org/wiki/List_of_Super_Bowl_champions

import requests
from bs4 import BeautifulSoup

URL = "https://en.wikipedia.org/wiki/List_of_Super_Bowl_champions"

response = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", class_="wikitable")

rows = table.find_all("tr")

print("Super Bowl Champions Table")
print("-" * 80)

for row in rows[:15]:
    cols = row.find_all(["th", "td"])
    values = [col.get_text(" ", strip=True) for col in cols]
    if values:
        print(" | ".join(values))