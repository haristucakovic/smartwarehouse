# Demonstracija do 12 minuta

| Vrijeme | Radnja | Dokaz |
|---|---|---|
| 0:00–1:00 | Predstaviti temu 16, pitanje i 30 commitova. | `git log --reverse --oneline bisect-bad` |
| 1:00–3:00 | Na stabilnoj verziji učitati početne demonstracijske podatke. U Orders → Create order unijeti 30 jedinica za MON-24. Odabrati Reserve stock, isporučiti 20 putem Ship selected units i otkazati ostatak putem Cancel open quantities. | Narudžba WO-0004. Fizička zaliha 80, isporučeno 20, otkazano 10. |
| 3:00–5:00 | Pokazati defektnu verziju i pokrenuti reprodukciju. | Fizička zaliha 100 na snimku defektne revizije. Prikazati prvi defektni commit i njegov diff. |
| 5:00–6:15 | Uporediti broj izvršavanja testa i objasniti uticaj položaja defekta u historiji. | Tabela u results.md. |
| 6:15–8:00 | Pokazati GitHub PR #1 i zaštitu main. | Neuspješna i uspješna provjera, BLOCKED i CLEAN. |
| 8:00–10:00 | Pokazati konflikt pri prijemu robe i kriterije prihvatanja. | Ulazne grane, zapis konflikta, prompt i rezultati ispitivanja AI rješenja. |
| 10:00–11:30 | Predstaviti diff, dva referentna defekta i nalaze nezavisne AI recenzije. | Poređenje nalaza F1–F5 i rezultata prije i poslije ispravke. |
| 11:30–12:00 | Navesti ograničenja mjerenja i ko je provjerio koju tvrdnju. | Evidencija doprinosa i materijali u experiments/. |

Za poređenje obje verzije uživo pokreće se drugi proces iz radnog stabla revizije `bisect-bad`. Komande se izvršavaju iz korijena stabilne verzije.

```sh
git worktree add --detach ../warehouse-bad bisect-bad
project=$(pwd)
cd ../warehouse-bad
"$project/.venv/bin/python" -m flask --app app run --port 5001
```

Ponoviti iste radnje na portu 5001. Oba procesa imaju odvojene zalihe. Na prezentaciji koristiti prethodno sačuvane slike ako je mreža spora.

## Materijali za predaju

Za izvještaj od 5–8 stranica predloženi raspored je jedna stranica za cilj, poslovni model i invarijante, dvije za hipotezu, test i Bisect, po jedna za CI i konflikt, te jedna ili dvije za AI recenziju, ograničenja i doprinose. Uvrstiti URL repozitorija i referencu na konkretne revizije. Konačni izvještaj predaje se u PDF-u.

| Član tima | Konkretan zadatak | Artefakt ili commit/PR | Šta je nezavisno provjereno | Datum |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

U tabelu se unose provjerljivi doprinosi svakog od tri člana.
