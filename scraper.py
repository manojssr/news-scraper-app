import requests
from bs4 import BeautifulSoup

# News Website URL
url = "https://www.bbc.com/news"

# Send request to website
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find all headlines (h2 tags)
headlines = soup.find_all("h2")

# Open txt file to save headlines
with open("headlines.txt", "w", encoding="utf-8") as file:
    for headline in headlines:
        text = headline.get_text().strip()
        if text:
            print(text)
            file.write(text + "\n")

print("Headlines saved successfully!")
