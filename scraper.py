# - playwright(sau lord Have mercy) = e o librarie care iti deshchide unde chronium si iti parcurge toate paginile
# - beautiful soup = se ocupa sa 
import requests
import csv
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

url = "https://www.emag.ro/search/laptop%205050?ref=effective_search"

# ------------------------
# Parcurgerea paginilor
# ------------------------
laptopuri = []

with open("laptopuri.csv", "w", newline="", encoding="utf-8") as f:
    with sync_playwright() as p:
        writer = csv.writer(f)
        browser = p.chromium.launch(headless=False) # Schimba in headless = true, HeadlessChrome!!!!
        page = browser.new_page()
        response = page.goto(url, wait_until="domcontentloaded", timeout=30000)
        print(response.status, page.url, page.title())
        pagina_curenta = page.url
        nr_pagina = 1
        while pagina_curenta:
            print(nr_pagina, page.url)
            soup = BeautifulSoup(page.content(), "lxml")
            for card in soup.select("div.card-item.card-standard"):
                link = card.select_one("a.card-v2-title")
                pret = card.select_one(".card-v2-pricing .product-new-price")
                if link is None or pret is None:  # produsele indisponibile nu au pret
                    continue
                nume = " ".join(card.get("data-name").split())
                href = link.get("href")

                pret = pret.get_text(strip=True)

                laptopuri.append([nume, href, pret, ""])  # "" = specificatiile, completate mai jos

            next_page = soup.select_one('#listing-paginator a[aria-label="Next"]')
            if next_page is None or not next_page.get("href", "").startswith("/"):
                break
            #href arata de tipul : /search/RTX5050+laptop/p2" etc]
            
            response = page.goto("https://www.emag.ro" + next_page["href"], wait_until="domcontentloaded", timeout=30000)
            if response.status != 200:
                print("Problema la:", page.url, "status: ", response.status)
                break
            nr_pagina += 1
            page.wait_for_timeout(2000)

        # ------------------------
        # Extragere de specificatii:
        # for the sake of it
        # promptul pentru gemini ar fi avut 2000cuvinte
        # ------------------------
        for i, laptop in enumerate(laptopuri, 1):
            print(i, "/", len(laptopuri))
            page.goto(laptop[1], wait_until="domcontentloaded", timeout=30000)
            soup = BeautifulSoup(page.content(), "lxml")
            specificatii = []
            for rand in soup.select("#specifications-body table.specifications-table tr"):
                celule = rand.find_all("td")
                if len(celule) == 2:
                    cheie = celule[0].get_text(" ", strip=True)
                    valoare = celule[1].get_text(" ", strip=True)
                    specificatii.append(f"{cheie}: {valoare}")
            laptop[3] = "; ".join(specificatii)
            page.wait_for_timeout(2000)

    for nume, href, pret, specificatii in laptopuri:
        writer.writerow([nume])
        writer.writerow(["link", href])
        writer.writerow(["pret", pret])
        writer.writerow(["specificatii", specificatii])

print(len(laptopuri), "laptopuri")

# -- Requests:
#res = requests.get(url)
#print(res.text[:1000])
# ---

# ------------------------
# honi soit qui mal y pense
# ------------------------