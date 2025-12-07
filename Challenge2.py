# Standard Programming Procedures.
# For this case, the following deliverables should be achieved at bare minimum.

# Set up your python environment to have bs4 and requests libraries if not exists. Optionally, you might need pandas for data displaying but I'll recommend using csv library for this.
# Recall on regular expression and make neccessry imports.
# Using requests, check whether the link to the jumia site can be scrapped. Remember the status code and what each means.
# Explore the page structure with chrome devtools to understand the product division you want to scrape.
# From there, you'll be tasked to collect the following information: (Note: products scrapped should be from the deals of the week section in the homepage)
# i) Product Name
# ii) Brand Name
# iii) Price (Ksh)
# iv) Discount if Available (%)
# v) Total Number of Reviews
# vi) Product Rating (out of 5). 
# Combine the data to a CSV file or rather a Pandas DataFrame for Analyis. -- Hint:Make use of all the concepts learnt from week 1 till now):---
# Further Notes:
# The following assumptions apply to help gain insights from the data.

# 1) Number of review has a correlation with the number of product purchase. This will help determine the popularity of a particular product.
# 2) The product rating does not quantify the actuall customer satisfaction given the disparity in review count. Thus, add one negative and one positive review to better estimate the customer satisfaction from a product **(Product Rating Algorithm)**.


import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.jumia.co.ke/catalog/?q=phones"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    print("Failed to load page:", response.status_code)
    exit()

soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("article", class_="prd _fb col c-prd")
print("Products found:", len(products))

with open("jumia_scraped.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Name", "Brand", "Price", "Old Price", "Discount",
        "Reviews", "Rating", "Enhanced Rating",
        "Image URL", "Product Link"
    ])

    for p in products:

        # name
        name_tag = p.find("h3", class_="name")
        name = name_tag.text.strip() if name_tag else ""

        # brand
        brand = p.get("data-brand", "")

        # price
        price_tag = p.find("div", class_="prc")
        price = price_tag.text.strip() if price_tag else ""

        old_tag = p.find("div", class_="old")
        old_price = old_tag.text.strip() if old_tag else ""

        discount_tag = p.find("div", class_="bdg _dsct _sm")
        discount = discount_tag.text.strip() if discount_tag else ""

        # reviews
        reviews_tag = p.find("div", class_="rev")
        reviews = reviews_tag.text.strip() if reviews_tag else ""

        # rating numbers
        rating = p.get("data-rating", "")
        enhanced_rating = p.get("data-enhanced-rating", "")

        # image
        img_tag = p.find("img")
        img_url = img_tag.get("data-src") if img_tag else ""

        # product link
        link_tag = p.find("a")
        href = link_tag.get("href") if link_tag and link_tag.get("href") else ""
        full_link = f"https://www.jumia.co.ke{href}" if href.startswith("/") else href

        writer.writerow([
            name, brand, price, old_price, discount,
            reviews, rating, enhanced_rating,
            img_url, full_link
        ])

print("DONE! File saved as jumia_scraped.csv")
