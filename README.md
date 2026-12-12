# 🎵 Official Charts to YouTube Music

A Python automation project that turns historical UK Official Singles Chart data into YouTube Music playlists.

Ever wondered what songs were popular on a particular date in the past? This project lets you travel back in time and create a YouTube Music playlist based on the UK Official Singles Chart.

## ✨ Features

- **Historical Chart Scraping:** Retrieves song titles from the Official UK Singles Chart.
- **YouTube Music Integration:** Searches for matching songs using `ytmusicapi`.
- **Automated Playlist Creation:** Creates a private YouTube Music playlist.
- **Existing Playlist Detection:** Checks whether a playlist with the selected date already exists.
- **Error Handling:** Handles unsuccessful song searches and authentication errors.
- **Playlist Summary:** Displays successfully added and skipped songs.

## 🛠️ Built With

- Python
- Requests
- BeautifulSoup
- ytmusicapi

## 📦 Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd official-charts-to-youtube-music
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## 🔐 Authentication

This project uses `ytmusicapi` browser authentication.

1. Make sure you're logged into YouTube Music in your browser.
2. Follow the browser authentication instructions in the [ytmusicapi documentation](https://ytmusicapi.readthedocs.io/).
3. Save the generated authentication file as `browser.json` in the project directory.

**Important:** Never upload your `browser.json` file or share your authentication headers.

## 🚀 Usage

Run the Python script:

```bash
python main.py
```

Enter your desired date in the following format:

```text
YYYY-MM-DD
```

The program will:

1. Retrieve the corresponding UK Official Singles Chart page.
2. Extract song titles.
3. Search for matching songs on YouTube Music.
4. Create a private playlist if one doesn't already exist.
5. Add the matching songs to the playlist.
6. Display a summary of the results.

## ⚠️ Current Limitations

- Song matching depends on YouTube Music search results.
- Duplicate tracks are not currently checked against existing playlist contents.
- Chart extraction depends on the Official Charts website structure.
- Existing playlists are reused when their names match.

## ⚖️ Disclaimer

This project is intended for educational purposes.

It uses publicly accessible chart information from [Official Charts](https://www.officialcharts.com/) and the unofficial `ytmusicapi` Python library.

This is an independent project and is not affiliated with or endorsed by Official Charts, YouTube, or Google.

## 👨‍💻 Author

Created as a Python automation project to explore web scraping, API integration, and automation.

**If you find this project interesting, consider giving the repository a star!** ⭐
