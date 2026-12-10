# The holy trinity
# - ruff? ceva? ramane sa vedem
# - playwright(sau lord Have mercy) = e o librarie care iti deshchide unde chronium si iti parcurge toate paginile
# - beautiful soup = se ocupa sa 
import requests
import csv
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup

url = "https://www.emag.ro/search/laptop%205050?ref=effective_search"
# Interesant, Emag lasa spatiile pe care le lasi in search bar si in URL ...

# ------------------------
# Parcurgerea paginilor
# ------------------------
pagini = []
laptopuri = []

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False) # Schimba in headless = true, HeadlessChrome!!!!
    page = browser.new_page()
    response = page.goto(url, wait_until="domcontentloaded", timeout=30000)
    print(response.status, page.url, page.title())
    pagina_curenta = page.url
    while pagina_curenta:
        
        html_content = page.content()
        pagini.append((len(pagini) + 1, pagina_curenta, html_content))
        print(len(pagini), pagina_curenta)

        soup = BeautifulSoup(html_content, "lxml")
        for card in soup.select("div.card-item.card-standard"):
            link = card.select_one("a.card-v2-title")
            laptopuri.append((card.get("data-name"), link.get("href") if link else ""))
        next_page = soup.select_one('#listing-paginator a[aria-label="Next"]')
        if next_page is None or not next_page.get("href", "").startswith("/"):
            break
        #href arata de tipul : /search/RTX5050+laptop/p2" etc]
        # nextpage["nume_atribut"] , primit valoarea , basically un dictionar
        page.goto("https://www.emag.ro" + next_page["href"], wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(2000)
# ------------------------
# Salvarea in CSV
# ------------------------
with open("laptopuri.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    for nume, href in laptopuri:
        writer.writerow([nume])
        writer.writerow(["link", href])

print(len(laptopuri), "laptopuri")
print(laptopuri[:5])


# -- Demo cu requests
#res = requests.get(url)
#print(res.text[:1000])
# ---

# ------------------------
# honi soit qui mal y pense
# ------------------------