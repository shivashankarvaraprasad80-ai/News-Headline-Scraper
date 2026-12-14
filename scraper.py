
import requests
from bs4 import BeautifulSoup
from datetime import datetime

# News website URL
url = "https://www.bbc.com/news"

# Set User-Agent to identify the scraper
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
}

try:
    # Send GET request
    response = requests.get(url, headers=headers, timeout=15)

    # Check HTTP response
    response.raise_for_status()

    # Parse HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract headlines
    headlines = []

    for heading in soup.find_all("h2"):
        title = heading.get_text(" ", strip=True)

        if title and title not in headlines:
            headlines.append(title)

    # Save headlines to text file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        file.write("BBC NEWS - TOP HEADLINES\n")
        file.write("=" * 40 + "\n")
        file.write(f"Scraped on: {datetime.now()}\n\n")

        for index, headline in enumerate(headlines, start=1):
            file.write(f"{index}. {headline}\n")

    print("Scraping completed successfully!")
    print(f"Total headlines extracted: {len(headlines)}")
    print("Headlines saved to headlines.txt")

except requests.exceptions.RequestException as error:
    print(f"Error fetching website: {error}")

except Exception as error:
    print(f"An unexpected error occurred: {error}")
