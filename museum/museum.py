import requests

def format_and_print(data, min, max):
    art_data = data["data"]

    for d in art_data:
        title = d["title"]
        artist = d["artist_display"]
        date = d["date_display"]
        year = d["date_start"]

        if year is not None:
            if min <= year <= max:
                print(f"{title} is by {artist} which was displayed on {date}")


search = input("What would you like to search? ")
min = int(input("What's the minimum year you'd like to search? "))
max = int(input("What's the maximum year you'd like to search? "))

url = "https://api.artic.edu/api/v1/artworks/search"

headers = {
    "AIC-User-Agent": "museum-crawler (sfrank3@berklee.edu)",
    "User-Agent": "museum-crawler (sfrank3@berklee.edu)"
}

params = {
    "q": search,
    "fields": "title,artist_display,date_display,date_start",
    "limit": 100
}

response = requests.get(url, params=params, headers=headers)

data = response.json()

format_and_print(data, min, max)