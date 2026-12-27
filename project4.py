#!/usr/bin/env python
# coding: utf-8

# In[ ]:





# In[1]:


import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    print("\n--- Scraping Quotes ---")
    url = "http://toscrape.com"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        quotes = soup.find_all("div", class_="quote")
        filename = "scraped_quotes.txt"

        with open(filename, "w", encoding="utf-8") as file:
            file.write("=== Famous Quotes ===\n\n")
            for idx, q in enumerate(quotes[:10], start=1):
                text = q.find("span", class_="text").get_text(strip=True)
                author = q.find("small", class_="author").get_text(strip=True)
                line = f"{idx}. {text} — {author}\n"
                print(line.strip())
                file.write(line)

        print(f"\nSuccess! Top 10 quotes '{filename}' me save ho gaye hain.")
    except Exception as e:
        print(f"Error aaya: {e}")

def scrape_headlines():
    print("\n--- Scraping Latest Tech Headlines ---")
    url = "https://ycombinator.com"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        titles = soup.find_all("span", class_="titleline")
        filename = "tech_headlines.txt"

        with open(filename, "w", encoding="utf-8") as file:
            file.write("=== Latest Tech Headlines ===\n\n")
            for idx, t in enumerate(titles[:10], start=1):
                headline = t.find("a").get_text(strip=True)
                link = t.find("a")["href"]
                entry = f"{idx}. {headline}\n   Link: {link}\n\n"
                print(f"{idx}. {headline}")
                file.write(entry)

        print(f"\nSuccess! Top 10 tech headlines '{filename}' me save ho gayi hain.")
    except Exception as e:
        print(f"Error aaya: {e}")

def main():
    while True:
        print("\n=========================================")
        print("   Web Scraper for Headlines & Quotes    ")
        print("=========================================")
        print("1. Scrape Famous Quotes")
        print("2. Scrape Latest Tech Headlines")
        print("3. Exit")

        choice = input("Apna option chunein (1-3): ")

        if choice == '1':
            scrape_quotes()
        elif choice == '2':
            scrape_headlines()
        elif choice == '3':
            print("Program band ho raha hai. Dhanyavaad!")
            break
        else:
            print("Galat option! Kripya 1, 2, ya 3 chunein.")

if __name__ == "__main__":
    main()


# In[ ]:





# In[ ]:





# In[ ]:




