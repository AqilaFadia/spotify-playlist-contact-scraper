# Spotify Playlist Contact Scraper (API Data Automation Pipeline)

This project is an automated **data extraction pipeline** built using the **Spotify Web API**.  
It searches Spotify playlists based on keyword queries, collects playlist metadata, and extracts potential contact information such as **emails** and **Instagram handles** from playlist descriptions.

The pipeline is designed for **data automation**, **lead research**, and **market analysis**, producing a structured dataset (`CSV`) that can be connected to reporting tools such as **Looker Studio**, **Tableau**, or Google Sheets.

---

## 🚀 Key Features
- Spotify playlist discovery using keyword queries (`/v1/search`)
- Playlist detail extraction (`/v1/playlists/{id}`)
- Metadata extraction:
  - playlist name
  - playlist URL
  - playlist id
  - description
  - saves count
- Contact extraction from playlist descriptions:
  - emails
  - Instagram handles
- Deduplication support
- Scheduled automation (run every X minutes)
- CSV dataset output for analysis and reporting

---

## 🛠 Tech Stack
- Python
- Spotify Web API
- Requests
- Pandas
- Regex (contact extraction)
- Scheduler automation script

---


## ⚙️ Installation & Setup
1) Clone Repository
```bash
git clone https://github.com/AqilaFadia/spotify-playlist-contact-scraper.git
cd spotify-playlist-contact-scraper
```
3) Create Virtual Environment
```bash
python -m venv venv
```
Activate environment:

Windows (PowerShell)
```bash
.\venv\Scripts\Activate.ps1
```
Mac/Linux
```bash
source venv/bin/activate
```
### Install Dependencies
```bash
pip install -r requirements.txt
```

###🔑 Spotify API Credentials
- Create Spotify Developer App
- Go to Spotify Developer Dashboard:
- https://developer.spotify.com/dashboard
- Create a new app
Copy:
- Client ID
- Client Secret
- Create .env File

In the project root folder, create a .env file:
```bash
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
```

## ▶️ How to Run
Run Once (Manual Execution)
```bash
python main.py
```

Output will be saved into:
```bash
data/filtered_usa_playlists.csv
```

### ⏱ Automation Scheduler
This project includes scheduler.py which runs the pipeline automatically every X minutes.

This allows continuous dataset updates over time and helps reduce the risk of hitting API rate limits.

Run scheduler:
```bash
python scheduler.py
```
### 📌 Output Dataset

The resulting CSV contains:
- playlist_id
- playlist_name
- playlist_url
- description
- followers
- contact (emails & instagram handles)
