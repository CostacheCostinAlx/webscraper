## Aplicatii:
- Poti face un input prin care iti cauta scraper ul direct pe emag ce iti trebuie, de exemmplu cand rulezi scarperul ai un camp de input unde scrii ce vrei sa ti caute.
- Poti face o analiza de preturi in timpul unui eveniment de exemplu Black Friday, Craciun etc, sa vezi cum variaza preturile in timpul sarbatorilor fata de normal. Faci o statistica, grafice etc.
- Poti sa faci un RAG, care bazat pe informatii pe care doar tu le consider importante sa ti  aleaga cel mai bun laptop / (orice altceva) 
- Pentru un business mic,  poti sa il folosesti sa te compari cu marii de pe piata
- Pentru machine learning , poti sa antrenezi modele ai si eventual sa ti faci prorpiul ai / model
- Sistem de alerte!
## Pros:
- face cautarea mult mai simpla
- ajuta la compararea rezultatelor / analiza asupra datelor
- Datele se updateaza de cate ori rulezi programul


## Cons:
- Scraperul e cam hardcodat, adica daca se schimba ceva pe pagina e cam over
- Unele pagini pot sa ti blocheze scaper ul / request urile ciudate, caz in care trebuie sa ti headere si sa impersonezi browsere reale (sa dai bypass)
- Pentru un numar mare de date, poate dura foarte mult timp => consuma resurse


##  Ce am facut si cum functioneaza:
### Parsarea de informatii WIP
- am intrat pe emag si am verificat elementele HTML care ma intereseaza, am descoperit ca laptopurile sunt intr un card.item.card-standard. si am luat campul data-name
- eventual am luat elementul html  din `id="specification-section"` din tabelul de specificatii de pe emag.Pentur asta a trebuit sa parcurg si linkurile, si playwrightul sa intre pe fiecare link
- Mai intai ia laptopurile apoi intra separata pe fiecare si ia datele
- parsarea de pagini se face doar dupa elementul aria-label="Next". Adica scraper ul meu doar merge pe Next pana nu mai exista alta pagina

### Partea de RAG WIP
- Sistemul, doar da un prompt customizat catre gemini, in care sunt introduse toate laptopurile mele + promptul pe care il pune userul, astfel el incearca sa ia o decizie. datele si intrebarea nu sunt vectorizate, la un numar foarte mare de date nu ar functiona bine.

