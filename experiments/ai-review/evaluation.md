# Evaluacija nezavisne AI recenzije metode Warehouse.receive_batch

AI recenzijom prepoznata su oba unaprijed definisana defekta. Svih pet opisanih scenarija reproducirano je na izvornoj reviziji. Nakon primjene predložene ispravke prošlo je svih 65 testova.

## Metodologija

Evaluacija je provedena 11. decembra 2026. Za recenziju je korišten novi ChatGPT Temporary Chat bez prethodnog konteksta projekta. Ulaz je sadržavao opis zahtjeva i originalni diff. Sačuvani odgovor opisuje statičku analizu bez pristupa ostatku repozitorija, konsultovanja vanjskih izvora i izvršavanja testova. Tačna oznaka modela i vrijeme odgovora nisu potvrđeni. Referentni defekti i kontrolni testovi pripremljeni su prije recenzije i nisu bili dio prompta. [Prompt s originalnim diffom](prompt.md) · [Kontrolni nalazi](ground-truth.md)

Originalni odgovor sačuvan je bez izmjena, zajedno sa šest snimaka ekrana koji obuhvataju nalaze F1–F5 i zaključak recenzije. Integritet datoteka provjeren je pomoću SHA-256. Snimci su pohranjeni u izvornom PNG formatu. [Originalni odgovor](raw-response.txt) · [Šest snimaka](screenshots/) · [SHA-256](originals.sha256)

## Rezultati recenzije

Svaki testni slučaj započinje novom narudžbom s 20 rezervisanih monitora i dvije rezervisane tastature. Početne dostupne količine iznose MON = 100 i KEY = 5. Tabela prikazuje ishod operacije i dostupnu količinu monitora prije i poslije ispravke.

| Nalaz | Manifest u redoslijedu prijema | Original 442cb33 | Ispravka d74a11f | Veza s kontrolnim nalazom |
|---|---|---|---|---|
| F1 | MON +10, MON +20 | Prihvaćen, 120 | Prihvaćen, 130 | R1. Drugi red prepisuje prvi. |
| F2 | „mon” +10, „ MON ” +5, „Mon” +2 | Prihvaćen, 102 | Prihvaćen, 117 | R1. Različiti zapisi daju isti normalizovani ključ. |
| F3 | MON +10, UNKNOWN +2 | ValueError, 110 | ValueError, 100 | R2. Nepoznat SKU dolazi nakon već proknjiženog reda. |
| F4 | MON +10, KEY 0 | ValueError, 110 | ValueError, 100 | R2. Istu grešku atomarnosti aktivira nevažeća količina. |
| F5 | MON −5, MON +10 | Prihvaćen, 110 | ValueError, 100 | R1. Prepisivanje uklanja nevažeći red prije validacije. |

U F1, F2 i F5 isti normalizovani ključ prepisuje prethodnu stavku (R1). U F5 prepisivanje uklanja i razlog za odbijanje manifesta. F3 i F4 pokazuju djelimično knjiženje prije neuspjele validacije SKU-a, odnosno količine (R2). Nezavisni kontrolni testovi na originalnoj reviziji utvrdili su 104 umjesto 107 za R1 te 103 umjesto 100 za R2. [Izvorni kontrolni testovi](acceptance.py) · [Izlaz prije ispravke](runs/before/control.log) · [Izlaz poslije ispravke](runs/after/control.log)

## Metrike recenzije

Jedinica bodovanja je jedinstveni referentni defekt. Svaki od uzroka R1 i R2 broji se jednom. Oba referentna defekta su prepoznata (TP = 2), bez propuštenih (FN = 0) ili lažno pozitivnih nalaza (FP = 0).

| Metrika | Izračun | Rezultat |
|---|---|---:|
| Precision | TP / (TP + FP) = 2 / 2 | 100% |
| Recall | TP / (TP + FN) = 2 / 2 | 100% |
| F1-score | 2TP / (2TP + FP + FN) = 4 / 4 | 1,00 |

Testiranjem je potvrđeno svih pet nalaza F1–F5. Recenzija je obuhvatila i prikrivenu nevažeću stavku (F5), odbijanje zbog količine (F4) i različite zapise SKU-a (F2). Konkurentno izvršavanje, kvarovi pri upisu i oblik neispravnih ulaznih podataka nisu potvrđeni defekti i nisu uključeni u metrike. Rezultati opisuju jednu recenziju s dva poznata uzroka.

## Testovi i rezervacije

| Skup testova | Prije uspješno | Prije neuspješno | Poslije uspješno | Poslije neuspješno |
|---|---:|---:|---:|---:|
| Redovna | 40 | 0 | 40 | 0 |
| Nezavisna kontrolna | 0 | 2 | 2 | 0 |
| Izvedena iz AI recenzije | 5 | 18 | 23 | 0 |
| **Ukupno** | **45** | **20** | **65** | **0** |

Na obje revizije bilo je 0 grešaka izvršavanja i 0 preskočenih testova. Pokrenute su iste tri grupe pod Pythonom 3.14.10 i pytestom 9.2.0. Svaki zapis sadrži izvršenu komandu, tačnu reviziju i izlazni kod. [Terminal i JUnit prije](runs/before/) · [Terminal i JUnit poslije](runs/after/)

Svaki od 23 dodatna slučaja prvo provjerava rezervisane količine, fizičko stanje kao zbir raspoloživog i rezervisanog, cijelu postojeću narudžbu i evidenciju aktivnosti. Ove provjere bile su uspješne na obje revizije. U F1 početno fizičko stanje monitora bilo je 120. Original je prikazao 140, a ispravka 150 nakon stvarnog prijema od 30 jedinica. U oba mjerenja rezervisano je ostalo 20. [Dodatni testovi](review_cases.py) · [Stanja po slučaju prije](runs/before/review.log) · [Stanja po slučaju poslije](runs/after/review.log)

Provjereni su i nula, negativan broj, logičke vrijednosti, razlomljeni broj i tekst kao količina. Na originalu je položaj nevažećeg reda određivao može li biti prepisan ili može li prethodni red već biti proknjižen. Pet dodatnih slučajeva koji su prolazili i prije popravke jesu prazan manifest, različiti ispravni proizvodi, nepoznat prvi SKU i dvije varijante u kojima nevažeća količina ostaje posljednja za isti SKU.

## Ozbiljnost, korisnost i valjanost ispravke

Visoka ozbiljnost je opravdana za oba uzroka u kontekstu integriteta zaliha. F1 i F2 tiho umanjuju evidentirani prijem, F5 prihvata nevažeći dokument, a F3 i F4 prijavljuju odbijanje nakon promjene zalihe. Ponovno slanje posljednja dva manifesta nakon korekcije nosi rizik dvostrukog knjiženja već primljene stavke. Opažena odstupanja opravdavaju zahtjev za ispravkom prije spajanja. Učestalost i finansijska šteta nisu mjereni.

U sačuvanom Markdown odgovoru programski kod nalazi se u jednom redu, zbog čega Python nakon dodjele `validated = []` ostatak tretira kao komentar. Prije izvršavanja obnovljeni su prijelomi redova i uvlačenje prema predloženom algoritmu. Ostali znakovi ostali su nepromijenjeni, bez funkcionalnih korekcija. Uzrok gubitka formatiranja nije utvrđen. [Provjera transkripcije](transcription.log) · [Stvarni diff ispravke](fix.diff)

Ispravka razrješava SKU i validira količinu svake izvorne stavke, pa tek nakon svih uspješnih provjera povećava raspoložive količine. Privremena lista zauzima prostor proporcionalan broju stavki. Valjanost je potvrđena za specificirane ulaze i provjerene greške validacije u jednom procesu. Atomarnost pri konkurentnim pozivima ili nepredviđenom kvaru tokom upisa nije eksperimentalno ispitana.
