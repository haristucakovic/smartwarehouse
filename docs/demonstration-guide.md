# Demonstracija do 12 minuta

| Vrijeme | Radnja | Dokaz |
|---|---|---|
| 0:00–1:00 | Predstaviti temu 16, pitanje i 30 commitova. | `git log --reverse --oneline bisect-bad` |
| 1:00–3:00 | Na stabilnoj verziji resetovati demo, otvoriti Orders → Create order, upisati 30 za MON-24. Otvoriti narudžbu, Reserve stock, Ship selected units sa 20, zatim Cancel open quantities. | Order WO-0004, fizičko 80, isporučeno 20 i otkazano 10. |
| 3:00–5:00 | Pokazati defektnu verziju i pokrenuti reprodukciju. | Fizičko 100 na slici defective-cancellation.png. U terminal.log otvoriti prvi loš commit i njegov diff. |
| 5:00–6:15 | Uporediti broj provjera i cijenu rasporeda greške. | Tabela u results.md. |
| 6:15–8:00 | Pokazati GitHub PR #1 i zaštitu main. | Neuspješna i uspješna provjera, BLOCKED i CLEAN. |
| 8:00–10:00 | Pokazati konflikt pri prijemu robe i kriterije prihvatanja. | Obje grane, merge.log, prompt i dostupni rezultati zasebne AI sesije. |
| 10:00–11:30 | Pokazati stvarni diff za Code Review i kontrolne nalaze. | Jasno označiti koji nalazi potiču iz nezavisnog odgovora ako je prikupljen. |
| 11:30–12:00 | Navesti ograničenja mjerenja i ko je provjerio koju tvrdnju. | Evidencija doprinosa i materijali u experiments/. |

Za poređenje obje verzije uživo, iz korijena stabilne verzije otvoriti drugi terminal i pokrenuti:

```sh
git worktree add --detach ../warehouse-bad bisect-bad
project=$(pwd)
cd ../warehouse-bad
"$project/.venv/bin/python" -m flask --app app run --port 5001
```

Ponoviti iste radnje na portu 5001. Oba procesa imaju odvojene zalihe. Na prezentaciji koristiti prethodno sačuvane slike ako je mreža spora.

## Materijali za predaju

Za izvještaj od 5–8 stranica predloženi raspored je jedna stranica za cilj, poslovni model i invarijante, dvije za hipotezu, test i Bisect, po jedna za CI i konflikt, te jedna ili dvije za AI recenziju, ograničenja i doprinose. Uvrstiti URL repozitorija i referencu na konkretne revizije. Studenti dovršavaju tekst, izvoze konačni PDF i uvježbavaju vlastitu prezentaciju.

| Član tima | Konkretan zadatak | Artefakt ili commit/PR | Šta je nezavisno provjereno | Datum |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |

Popuniti tabelu samo stvarnim radom tri člana. Jedan Git identitet ne dokazuje raspodjelu studentskog rada.
