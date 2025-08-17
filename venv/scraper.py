from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class IMDBScraper:
    def __init__(self, top_n=50):
        self.url = "https://www.imdb.com/chart/top/"
        self.top_n = top_n
        self.movies = []

    def scrape(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get(self.url)
        time.sleep(3)  # wait for JS to load

        rows = driver.find_elements(By.CSS_SELECTOR, "div.sc-15ac7568-0.jQHOho.cli-children")

        movies_basic = []
        for row in rows[:self.top_n]:
            title = row.find_element(By.CSS_SELECTOR, "div.cli-title h3").text
            year = row.find_element(By.CSS_SELECTOR, "div.cli-title-metadata span.cli-title-metadata-item").text
            raw_link = row.find_element(By.CSS_SELECTOR, "div.cli-title a").get_attribute("href")
            if raw_link.startswith("http"):
                link = raw_link
            else:
                link = "https://www.imdb.com" + raw_link
            rating = float(row.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text)

            movies_basic.append({
                "title": title,
                "year": year,
                "link": link,
                "rating": rating
            })

        for movie in movies_basic:
            driver.get(movie["link"])
            time.sleep(2)  # wait for page to load

            try:
                genre_section = driver.find_element(By.CSS_SELECTOR, "div.ipc-chip-list__scroller")
                genre_elements = genre_section.find_elements(By.CSS_SELECTOR, "span.ipc-chip__text")
                genre = ", ".join([g.text for g in genre_elements])
            except:
                genre = None

            try:
                description = driver.find_element(By.CSS_SELECTOR, "span[data-testid='plot-l']").text
            except:
                description = None

            movie["genre"] = genre
            movie["description"] = description

            self.movies.append(movie)

        driver.quit()
        return self.movies


if __name__ == "__main__":
    scraper = IMDBScraper(top_n=100)
    movies = scraper.scrape()
    for m in movies[:5]:
        print(m)