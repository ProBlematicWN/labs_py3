import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

data = []

quotes = soup.find_all("div", class_="quote")

for q in quotes:
    text = q.find("span", class_="text").text.strip()
    author = q.find("small", class_="author").text.strip()
    tags = [tag.text for tag in q.find_all("a", class_="tag")]

    data.append({
        "Цитата": text,
        "Автор": author,
        "Теги": ", ".join(tags)
    })

with open("quotes.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["Цитата", "Автор", "Теги"])
    writer.writeheader()
    writer.writerows(data)