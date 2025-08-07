import requests
from bs4 import BeautifulSoup
def fetch_headlines(url):
    try:
        response = requests.get(url)
        response.raise_for_status() 
    except requests.RequestException as e:
        print(f"Error fetching the page: {e}")
        return []
    soup = BeautifulSoup(response.text, 'html.parser')
    headlines = []
    for tag in soup.find_all(['h1', 'h2', 'h3']):
        text = tag.get_text(strip=True)
        if text and len(text) > 10:
            headlines.append(text)
    return headlines
def save_to_file(headlines, filename="headlines.txt"):
    with open(filename, 'w', encoding='utf-8') as file:
        for line in headlines:
            file.write(line + "\n")
    print(f"\nSaved {len(headlines)} headlines to '{filename}'.")
def main():
    print("News Headline Scraper")
    url = input("Enter a news website URL (e.g., https://www.bbc.com): ").strip()
    headlines = fetch_headlines(url)
    if headlines:
        print("\nTop Headlines:\n")
        for i, title in enumerate(headlines[:10], start=1):
            print(f"{i}. {title}")
        save_to_file(headlines)
    else:
        print("No headlines found or failed to fetch the site.")
if __name__ == "__main__":
    main()
