import csv
import os 
from pathlib import Path 
from google import genai # Gemini

#flash
MODEL = "gemini-3.5-flash-lite"
env_file = Path(__file__).with_name(".env") #iau fisierul .env

for line in env_file.read_text(encoding="utf-8").splitlines():
    key, sep, value = line.partition("=")
    if sep:
        os.environ.setdefault(key.strip(), value.strip().strip('"'))

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# laptopuri.csv are patru randuri per laptop: [nume], ["link", url], ["pret", pret] si ["specificatii", text]
with open(Path(__file__).with_name("laptopuri.csv")) as f:
    rows = list(csv.reader(f))
laptopuri = []
laptop = None
for row in rows:
    if len(row) == 0:
        continue

    if len(row) == 1:
        laptop = {"nume": row[0], "link": "", "pret": "", "specificatii": ""}
        laptopuri.append(laptop)
        continue

    # rand de forma [eticheta, valoare], de exemplu ["pret", "2499"]
    if laptop is not None:
        eticheta = row[0]
        valoare = row[1]
        laptop[eticheta] = valoare
print(len(laptopuri), "date incarcate")

context = "\n".join(f"- {l['nume']} | {l['pret']} | {l['link']} | {l['specificatii']}" for l in laptopuri)

intrebare = input("Intrebare: ")
prompt = f"""Raspunde doar pe baza laptopurilor de mai jos. Daca raspunsul nu se afla in lista,
 spune ca nu stii.
Cand recomanzi un laptop, scrie numele, pretul si linkul lui. {context}
Intrebare: {intrebare}"""

raspuns = client.models.generate_content(model=MODEL, contents=prompt) # prompatarea
print(raspuns.text)
