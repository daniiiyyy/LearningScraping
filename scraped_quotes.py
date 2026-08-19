import csv
import os
import tempfile
import requests
from bs4 import BeautifulSoup

def scrape_quotes(url: str, output_file: str):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    print(f"Fetching data from: {url}")
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Failed to fetch page. HTTP Status: {response.status_code}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    quote_blocks = soup.find_all("div", class_="quote")

    extracted_data = []

    for block in quote_blocks:
        text = block.find("span", class_="text").get_text(strip=True)
        author = block.find("small", class_="author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in block.find_all("a", class_="tag")]

        extracted_data.append(
            {"author": author, "quote": text, "tags": ", ".join(tags)}
        )

    # -----------------------------------------------------------------
    # PERMISSION FIX: Write directly to the OS Temp directory
    # -----------------------------------------------------------------
    temp_dir = tempfile.gettempdir()
    full_output_path = os.path.join(temp_dir, output_file)

    with open(full_output_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["author", "quote", "tags"])
        writer.writeheader()
        writer.writerows(extracted_data)

    print("\n" + "=" * 50)
    print(f"SUCCESS! Saved {len(extracted_data)} quotes.")
    print(f"File saved at: {full_output_path}")
    print("=" * 50)

if __name__ == "__main__":
    scrape_quotes("https://quotes.toscrape.com/", "scraped_quotes.csv")