# Evaluacija nezavisnog rješenja za prijem robe

**Ishod, 11. decembar 2026.** Obje funkcionalnosti su očuvane u prvom testiranom odgovoru. Prošlo je 41/41 redovnih i 9/9 unaprijed pripremljenih prihvatnih testova. Nijedan test nije pao niti je preskočen. Ručnih korekcija koda bilo je 0. Zaključak se odnosi na ovaj odgovor i opisane ulaze.

## Porijeklo i primjena

Tim je dostavio odgovor iz ChatGPT Temporary Chata i navodi da je sesija pokrenuta bez prethodnog konteksta projekta. Snimak prikazuje tekst zadatka i vraćenu metodu. Verzija modela nije utvrđena. Sirovi odgovor čuva dostavljeni Markdown blok. U izvorni kod preneseni su bajtovi između vanjskih oznaka bloka, uključujući uvlačenje. Prvo izvršavanje testova uslijedilo je odmah poslije te zamjene. [Prompt](prompt.md) · [Odgovor](raw-response.txt) · [Snimak](ai-session.png)

Izvorni fajl ai-merge-response.webp sadrži PNG sliku dimenzija 1183 × 1127. Sačuvan je kao ai-session.png bez konverzije. SHA-256 obje datoteke je `b3b06cb710991b64ec766d4494c02a179016015d50bb35efa178679563a0a357`.

| Git referenca | Revizija |
|---|---|
| Zajednička baza | `e631800d24eff8789c0212d910766aa49982bedd` |
| Validacija, prvi roditelj | `0ef14a972246af084f6fd1bf48b5c3a90c4e2d34` |
| Računanje, drugi roditelj | `2ec395e8b0ae0bc74cbfbc0e5d8ace34968f1a45` |
| Rezultat eksperimentalnog spajanja | `6bc7f55740aab4ae6fa7abcd9bc98602656ffae2` |

Ponovljeni Git merge vratio je kod 1 i označio warehouse/service.py kao UU. Fajl s markerima bio je bajtno identičan ranije sačuvanom primjerku. Jedina ručno prenesena promjena pri rješavanju konflikta bila je dostavljena metoda. Test pakovanja preuzet je automatskim spajanjem druge grane. Provjeren je identičan sadržaj redovnih testova u odnosu na roditeljske grane i isti Git blob prihvatnog testa prije i poslije eksperimenta (`d24a28496a44c92980b789e92cc40fc2b9a6a788`). [Reprodukcija](reproduction.log) · [Konflikt](conflicted.py.txt) · [Diff rješenja](resolution.diff)

## Izvršavanje

| Skup | Prošlo | Palo | Preskočeno |
|---|---:|---:|---:|
| Redovni Pytest, uključujući testove obje grane | 41 | 0 | 0 |
| Nezavisni prihvatni Pytest | 9 | 0 | 0 |
| **Ukupno Pytest** | **50** | **0** | **0** |

Lokalno okruženje koristilo je Python 3.14.10 i pytest 9.2.0. U terminalskom zapisu oznaka `<project>` zamjenjuje apsolutnu lokalnu putanju. Devet dopunskih provjera stanja izvršeno je poslije Pytest suite i vodi se odvojeno. [Izlaz po testu](resolved-tests.log) · [Dopunske provjere stanja](stock-checks.log)

| Predmet | Opaženo ponašanje |
|---|---|
| Konverzija pakovanja | Dva pakovanja po 12 povećala su raspoloživu i fizičku zalihu za 24 jedinice. |
| Granica prijema | 3 × 83 = 249 i 25 × 10 = 250 su prihvaćeni. Prijemi od 251 i 21 × 12 = 252 odbijeni su uz ValueError. Limit se primjenjuje na pojedinačni prijem nakon konverzije. |
| Postojeći pozivi | Poziv `receive("MON", 5)` povećao je zalihu za pet jedinica. |
| Validacija | Nula, negativne i razlomljene količine, logičke vrijednosti i nepoznat SKU izazvali su ValueError u provjerenim slučajevima. |
| Invarijante | U dopunskim provjerama početno stanje je bilo 7 dostupnih, 3 rezervisane i 10 fizičkih jedinica. Nakon važećeg prijema od 250 stanje je bilo 257/3/260. Odbijeni prijemi zadržali su 7/3/10. |
| Novi kvarovi | Nijedan od izvršenih testova i dopunskih provjera nije otkrio novi kvar. |

## Ponovno izvršavanje na objavljenom rješenju

Iz korijena dokumentacijske grane, uz pripremljeno virtualno okruženje:

```sh
project=$(pwd)
git fetch origin experiment/merge-conflict
git worktree add --detach ../warehouse-ai-verified 6bc7f55740aab4ae6fa7abcd9bc98602656ffae2
cd ../warehouse-ai-verified
"$project/.venv/bin/python" -m pytest -c pytest.ini -v tests
"$project/.venv/bin/python" -m pytest -c pytest.ini -v "$project/experiments/merge-conflict/acceptance.py"
```
