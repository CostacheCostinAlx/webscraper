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

# laptopuri.csv are doua randuri pe laptop: [nume] si apoi ["link", url]
with open("laptopuri.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
laptopuri = [(nume[0], link[1]) for nume, link in zip(rows[0::2], rows[1::2])]
print(len(laptopuri), "laptopuri incarcate")


intrebare = input("Intrebare: ")
raspuns = client.models.generate_content(model=MODEL, contents=intrebare) # prompatarea
print(raspuns.text)
