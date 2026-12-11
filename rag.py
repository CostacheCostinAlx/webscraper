import csv
import os 
from pathlib import Path 
from google import genai # Gemini

MODEL = "gemini-3.5-flash-lite"
env_file = Path(__file__).with_name(".env") #iau fisierul .csv

for line in env_file.read_text(encoding="utf-8").splitlines():
    key, sep, value = line.partition("=")
    if sep:
        os.environ.setdefault(key.strip(), value.strip().strip('"'))

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# laptopuri.csv are trei randuri per laptop: [nume], ["link", url] si ["pret", pret]
with open("laptopuri.csv") as f:
    rows = list(csv.reader(f))
laptopuri = [(nume[0], link[1], pret[1]) for nume, link, pret in zip(rows[0::3], rows[1::3], rows[2::3])]
print(len(laptopuri), "ldate incarcate")

for nume, link, pret in laptopuri:
    context = "\n".join(f"- {nume} | {pret} | {link}")

intrebare = input("Intrebare: ")
prompt = f"""Raspunde doar pe baza laptopurilor de mai jos. Daca raspunsul nu se afla in lista, spune ca nu stii.
Cand recomanzi un laptop, scrie numele, pretul si linkul lui.

{context}

Intrebare: {intrebare}"""

raspuns = client.models.generate_content(model=MODEL, contents=prompt) # prompatarea
print(raspuns.text)
