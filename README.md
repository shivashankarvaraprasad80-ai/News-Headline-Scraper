<<<<<<< HEAD
# Task 3 – Web Scraper for News Headlines

## Project Overview
This project is a Python-based Web Scraper that automatically collects news headlines from BBC News using web scraping techniques.

It uses the Requests library to fetch webpage content and BeautifulSoup to parse HTML and extract news headlines.

## Objective
To automate the collection of top headlines from a public news website and store them in a text file.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- HTML Parsing

## Features
- Fetches webpage content using HTTP GET requests.
- Parses HTML using BeautifulSoup.
- Extracts headlines from HTML heading tags.
- Removes duplicate headlines.
- Saves extracted headlines into a `.txt` file.
- Handles HTTP and other runtime errors.

## Project Structure

```text
Task-3-News-Headline-Scraper/
│
├── scraper.py
├── headlines.txt
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Task-3-News-Headline-Scraper
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

## Execution

Run the following command:

```bash
python scraper.py
```

The extracted news headlines will automatically be saved in `headlines.txt`.

## Sample Output

```text
Scraping completed successfully!
Total headlines extracted: 15
Headlines saved to headlines.txt
```

## Concepts Learned
- HTTP GET Requests
- Web Scraping
- HTML Parsing
- BeautifulSoup
- User-Agent Headers
- Exception Handling
- File Handling in Python

## Outcome
Successfully developed a Python web scraper that automates news headline collection from BBC News and stores the extracted results in a text file.

## Author
Python Developer Internship – Task 3
=======
# News-Headline-Scraper
Developed a Python-based web scraper using Requests and BeautifulSoup to extract top news headlines from BBC News. Implemented HTTP GET requests, HTML parsing, duplicate removal, and exception handling. Successfully extracted 15 headlines and stored them in a text file.
>>>>>>> 742c41e1fe4c3db4331c749eb29edcbf991efa02
