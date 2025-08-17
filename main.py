from db import setup_db, insert_movie
from scraper import IMDBScraper

if __name__ == "__main__":
    setup_db()

    scraper = IMDBScraper(top_n=100)

    movies = scraper.scrape()
    print(f"Total movies scraped: {len(movies)}")
    for movie in movies[:5]:  
        print(movie)
    for movie in movies:
        insert_movie(movie)
        print(f"Added: {movie['title']} ({movie['year']}) - {movie['rating']}")