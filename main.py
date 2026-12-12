import os
import requests
from datetime import datetime
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic

# Check for browser.json before doing anything else
if not os.path.exists("browser.json"):
    print("browser.json not found.")
    print("You need to authenticate with YouTube Music first.")
    print("Run one of these commands in your terminal from this project folder:\n")
    print("  Mac:     pbpaste | ytmusicapi browser")
    print("  Windows: ytmusicapi browser\n")
    print("Copy the request headers from Firefox first.")
    print("This will create browser.json.")
    exit()

date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ").strip()

# Validate date
try:
    datetime.strptime(date, "%Y-%m-%d")
except ValueError:
    print("Invalid date. Please use YYYY-MM-DD.")
    exit()

# Scrape Official UK Singles Chart
chart_date = date.replace("-", "")
url = f"https://www.officialcharts.com/charts/singles-chart/{chart_date}/"

try:
    response = requests.get(
        url,
        timeout=15,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()

except requests.RequestException as e:
    print(f"Error accessing Official Charts: {e}")
    exit()

soup = BeautifulSoup(response.text, "html.parser")
song_name = soup.select('a[href*="/songs/"]')

# Extract and clean song titles
song_list = [song.getText() for song in song_name]
print(song_list)

# Connect to YouTube Music
try:
    yt = YTMusic("browser.json")
    print("\nConnected to YouTube Music.")

except Exception as e:
    print(f"Authentication error: {e}")
    exit()

# Create playlist name
PLAYLIST_NAME = f"{date} Official UK Singles Chart"

# Check if playlist already exists
try:
    playlists = yt.get_library_playlists(limit=None)

except Exception as e:
    print(f"Could not retrieve your playlists: {e}")
    exit()

playlist_id = None

for playlist in playlists:
    if playlist["title"] == PLAYLIST_NAME:
        playlist_id = playlist["playlistId"]
        break

if playlist_id:
    print("The playlist already exists.")
    print("New songs will be added to it.")

else:
    try:
        playlist_id = yt.create_playlist(
            title=PLAYLIST_NAME,
            description=f"Official UK Singles Chart from {date}.",
            privacy_status="PRIVATE",
        )
        print("Playlist created.")

    except Exception as e:
        print(f"Could not create playlist: {e}")
        exit()

#searching and adding each song
# Search and add songs
added_songs = 0
skipped_songs = 0

for song in song_list:
    try:
        search_results = yt.search(
            query=song,
            filter="songs",
            limit=1,
        )

        if not search_results:
            print(f"Not found: {song}")
            skipped_songs += 1
            continue

        video_id = search_results[0].get("videoId")

        if not video_id:
            print(f"No video ID found: {song}")
            skipped_songs += 1
            continue

        yt.add_playlist_items(
            playlist_id,
            [video_id],
        )

        print(f"Added: {song}")
        added_songs += 1

    except Exception as e:
        print(f"Skipped: {song} | Error: {e}")
        skipped_songs += 1

print("\n----- Playlist Summary -----")
print(f"Successfully added: {added_songs}")
print(f"Skipped: {skipped_songs}")
print(f"Playlist: {PLAYLIST_NAME}")
