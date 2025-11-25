import requests
from bs4 import BeautifulSoup

url = "https://openlibrary.org/people/el4ctr0n/lists/OL281178L/True_crime"
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

books = []

items = soup.find_all(class_="sri__main")

for item in items:
    title_tag = item.find("a", class_="results")
    author_tag = item.find("span", class_="bookauthor")

    title = title_tag.text.strip()
    author = author_tag.text.strip()
    link = "https://openlibrary.org" + title_tag["href"]  # ссылка на книгу

    books.append({
        "Название": title,
        "Автор": author,
        "Ссылка": link
    })

print("Найдено книг:", len(books))
for b in books[:10]:  # показывать только первые 10 книг
    print(b)