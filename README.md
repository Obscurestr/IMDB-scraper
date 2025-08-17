## Overview
This project is a Python-based web scraper that collects information about the top-rated movies from IMDb. The scraper uses Selenium to navigate IMDb pages, extract movie details, and store them in a local SQLite database.

The collected data includes:  
- **Title**  
- **Year of Release**  
- **IMDb Link**  
- **Rating**  
- **Genre(s)**  
- **Description / Plot Summary**

---

## Features
- Scrapes IMDb Top 50 (or any specified number) movies.  
- Retrieves movie title, year, rating, genre, and description.  
- Stores data in a SQLite database (`imdb_top_movies.db`).  
- Can be easily extended to scrape more movies or additional details.

---

## Project Structure
imdb-scraper/
│
├─ main.py # Entry point for running the scraper
├─ scraper.py # Contains IMDBScraper class with scraping logic
├─ movies.db # SQLite database created after running the scraper
├─ requirements.txt # Python dependencies
└─ README.md # This file
---

## Requirements
- Python 3.8+  
- Selenium  
- Webdriver Manager for Chrome  
- SQLite3 (built into Python)  

### Install Dependencies
```bash
pip install selenium webdriver-manager

 # Usage

### Clone the repository
```bash
git clone https://github.com/yourusername/imdb-scraper.git
cd imdb-scraper
Run the scraper
bash
Copy
Edit
python main.py
After running, a SQLite database file imdb_top_movies.db will be created in the project folder.

Optional: View the data using Python or any SQLite client
python
Copy
Edit
import sqlite3

conn = sqlite3.connect('imdb_top_movies.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM movies")
for row in cursor.fetchall():
    print(row)
conn.close()
