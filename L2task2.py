# Data Scraper
import requests
from bs4 import BeautifulSoup
import csv

# Step 1: Website
url = "https://news.ycombinator.com/"

# Step 2: Send request to the website
response = requests.get(url)

# Step 3: Parse the HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Step 4: Find all news titles
titles = soup.find_all("span", class_="titleline")

# Step 5: Open CSV file to save data
with open("news_headlines.csv", "w", newline="", encoding="utf-8") as file:
    
    writer = csv.writer(file)
    
    # CSV header
    writer.writerow(["Number", "Headline"])
    
    # Step 6: Extract and store headlines
    for i, title in enumerate(titles, start=1):
        headline = title.get_text()
        writer.writerow([i, headline])

print("Data successfully saved into news_headlines.csv")





