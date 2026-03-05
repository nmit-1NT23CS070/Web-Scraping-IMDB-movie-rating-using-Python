import pandas as pd
import requests
from bs4 import BeautifulSoup

url = "https://www.imdb.com/chart/top/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.title)

movies=soup.select("li.ipc-metadata-list-summary-item")
'''select() is a BeautifulSoup method that finds elements using
 CSS selectors (same style used in HTML/CSS).
 eg:soup.select("p")'''
movie_data = []

for movie in movies:
    title = movie.select_one("h3.ipc-title__text").text.strip()
    year = movie.select_one("span.cli-title-metadata-item").text.strip()
    rating_tag = movie.select_one("span.ipc-rating-star--rating")
    rating = rating_tag.text.strip() if rating_tag else "N/A"
    
    movie_data.append({
        "Title": title,
        "Year": year,
        "Rating": rating
    })
for movie in movie_data:
    print(f"{movie['Title']} ({movie['Year']})-Rating {movie['Rating']}")

df=pd.DataFrame(movie_data)
df.to_csv("imdb_top_25_movies.csv",index=False)
print("IMDB data saved successfully to imdb_top_250_movies.csv!")