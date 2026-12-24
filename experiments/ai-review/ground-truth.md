# Kontrolni nalazi prije nezavisne recenzije

Referentna baza i predmet pregleda zapisani su u revisions.txt, tim redom. Grana je eksperimentalna. Za javni metod važe pravila iz prompt.md.

| Oznaka | Ulaz i početno stanje | Očekivanje | Posljedica implementacije |
|---|---|---|---|
| R1 | MON ima 100. Prijem redova MON +3 i mon +4. | 107 dostupno. | Normalizovani ključ u rječniku prepisuje prvi red. Ostaje 104. |
| R2 | MON ima 100. Prvi red MON +3, drugi nepoznat SKU. | Odbiti cijeli prijem i zadržati 100. | Prvi red već mijenja stanje. Ostaje 103 pa ponovno slanje može dvaput knjižiti prvi red. |

R1 i R2 imaju visok uticaj na tačnost zaliha. Dokazni testovi su izdvojeni od promptova. Dodatni nalazi se procjenjuju prema specifikaciji pojedinačno.
