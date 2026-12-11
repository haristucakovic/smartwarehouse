# Evaluacija nezavisne AI recenzije metode Warehouse.receive_batch

**Ishod.** Svih pet prijavljenih ponašanja reproducirano je na izvornom commitu. Ona pripadaju dvama unaprijed evidentiranim implementacijskim defektima. Nakon primjene predloženog algoritma prošlo je svih 65 testova.

## Sesija i izvorni materijal

Evaluacija je izvršena 11. decembra 2026. Tim navodi da je recenzija provedena u novom ChatGPT Temporary Chatu. Odgovor navodi statički pregled dostavljenog prompta, bez vanjskih izvora, pristupa ostatku repozitorija ili pokretanja testova. Tačna oznaka modela i vrijeme generisanja nisu potvrđeni. Kontrolni nalazi i kontrolni testovi bili su sačuvani odvojeno prije pregleda. [Prompt s originalnim diffom](prompt.md) · [Kontrolni nalazi](ground-truth.md)

Kopija dostavljenog ai-review-response.md je bajtno identična izvorniku, uključujući prefiks i formatiranje. Umjesto najavljene jedinstvene datoteke ai-review-screenshot.png u projektu je zatečeno šest snimaka za F1–F5 i zaključak. Svaki izvorni .webp je zapravo PNG. Kopije su dobile ekstenziju .png, uz identičan sadržaj. [Originalni odgovor](raw-response.txt) · [Šest snimaka](screenshots/) · [SHA-256](originals.sha256)

## Pet manifestacija i dva uzroka

Za svaku provjeru otvorena je nova narudžba i rezervisano je 20 monitora i 2 tastature. Nakon rezervacije početno raspoloživo stanje je MON=100 i KEY=5, kao u recenziji. U tabeli su navedeni ishod poziva i raspoloživi monitori. Svi redovi su pojedinačno provjereni na obje revizije.

| Nalaz | Manifest u redoslijedu prijema | Original 442cb33 | Ispravka d74a11f | Veza s kontrolnim nalazom |
|---|---|---|---|---|
| F1 | MON +10, MON +20 | Prihvaćen, 120 | Prihvaćen, 130 | R1. Drugi red prepisuje prvi. |
| F2 | „mon” +10, „ MON ” +5, „Mon” +2 | Prihvaćen, 102 | Prihvaćen, 117 | R1. Različiti zapisi daju isti normalizovani ključ. |
| F3 | MON +10, UNKNOWN +2 | ValueError, 110 | ValueError, 100 | R2. Nepoznat SKU dolazi nakon već proknjiženog reda. |
| F4 | MON +10, KEY 0 | ValueError, 110 | ValueError, 100 | R2. Istu grešku atomarnosti aktivira nevažeća količina. |
| F5 | MON −5, MON +10 | Prihvaćen, 110 | ValueError, 100 | R1. Prepisivanje uklanja nevažeći red prije validacije. |

R1 se javlja dok se pravi rječnik. Ponavljanje ključa uzrokuje gubitak jedinica u F1 i F2. F5 otkriva dodatnu posljedicu istog postupka: cijeli nevažeći manifest može biti prihvaćen. R2 nastaje kasnije, kada se petlja zaustavi nakon što je već izmijenila zalihu. F3 i F4 vode do istog nepotpunog knjiženja dvama različitim putem provjere. Prvobitni nezavisni testovi također su reproducirali 104 umjesto 107 za R1 te 103 umjesto 100 za R2. [Izvorni kontrolni testovi](acceptance.py) · [Izlaz prije ispravke](runs/before/control.log) · [Izlaz poslije ispravke](runs/after/control.log)

## Metrike recenzije

Jedinica bodovanja je jedinstveni prijavljeni uzrok u odnosu na unaprijed zapisani skup {R1, R2}. Recenzent eksplicitno grupiše pet nalaza u ta dva uzroka. Svaki uzrok se broji samo jednom. Oba su tačno prepoznata (TP=2), nijedan referentni uzrok nije propušten (FN=0), a među prijavljenim uzrocima nema lažno pozitivnog (FP=0).

| Metrika | Izračun | Rezultat |
|---|---|---:|
| Precision | TP / (TP + FP) = 2 / 2 | 100% |
| Recall | TP / (TP + FN) = 2 / 2 | 100% |
| F1-score | 2TP / (2TP + FP + FN) = 4 / 4 | 1,00 |

Na nivou scenarija potvrđeno je 5/5 tvrdnji F1–F5. Dodatna vrijednost recenzije je otkrivanje prikrivene nevažeće stavke u F5, druge putanje odbijanja u F4 te konkretnih primjera s različitim zapisima SKU-a. Ti primjeri ne povećavaju TP. Pitanja o konkurentnosti, padu pri upisu ili obliku neispravnih ulaznih podataka recenzent označava kao otvorena. Ona su izostavljena iz brojanja defekata. Rezultati opisuju jednu recenziju s dva poznata uzroka.

## Testovi i rezervacije

| Lokalna Pytest grupa | Prije prošlo | Prije palo | Poslije prošlo | Poslije palo |
|---|---:|---:|---:|---:|
| Redovna | 40 | 0 | 40 | 0 |
| Nezavisna kontrolna | 0 | 2 | 2 | 0 |
| Izvedena iz AI recenzije | 5 | 18 | 23 | 0 |
| **Ukupno** | **45** | **20** | **65** | **0** |

Na obje revizije bilo je 0 grešaka izvršavanja i 0 preskočenih testova. Pokrenute su iste tri grupe pod Pythonom 3.14.10 i pytestom 9.2.0. Svaki zapis sadrži izvršenu komandu, tačnu reviziju i izlazni kod. Putanje i naziv računara u objavljenim izvještajima su normalizovani. [Terminal i JUnit prije](runs/before/) · [Terminal i JUnit poslije](runs/after/)

Svaki od 23 dodatna slučaja prvo provjerava rezervisane količine, fizičko stanje kao zbir raspoloživog i rezervisanog, cijelu postojeću narudžbu i evidenciju aktivnosti. Ove tvrdnje prošle su i na izvornoj i na popravljenoj verziji. U F1 početno fizičko stanje monitora bilo je 120. Original je prikazao 140, a ispravka 150 nakon stvarnog prijema od 30 jedinica. U oba mjerenja rezervisano je ostalo 20. Razlika je u knjiženju isporučenih jedinica. [Dodatni testovi](review_cases.py) · [Stanja po slučaju prije](runs/before/review.log) · [Stanja po slučaju poslije](runs/after/review.log)

Provjereni su i nula, negativan broj, logičke vrijednosti, razlomljeni broj i tekst kao količina. Na originalu je položaj nevažećeg reda određivao može li biti prepisan ili može li prethodni red već biti proknjižen. Pet dodatnih slučajeva koji su prolazili i prije popravke jesu prazan manifest, različiti ispravni proizvodi, nepoznat prvi SKU i dvije varijante u kojima nevažeća količina ostaje posljednja za isti SKU.

## Ozbiljnost, korisnost i valjanost ispravke

Visoka ozbiljnost je opravdana za oba uzroka u kontekstu integriteta zaliha. F1 i F2 tiho umanjuju evidentirani prijem, F5 prihvata nevažeći dokument, a F3 i F4 prijavljuju odbijanje nakon promjene zalihe. Ponovno slanje posljednja dva manifesta nakon korekcije nosi rizik dvostrukog knjiženja već primljene stavke. Preporuku da se zatraži izmjena podržavaju konkretna pogrešna stanja; učestalost i finansijska šteta nisu mjereni.

Dostavljeni primjer metode je u Markdown datoteci sabijen u jedan red. Python ga parsira kao funkciju čije tijelo sadrži samo dodjelu validated = []; ostatak pripada komentaru. Prije primjene vraćeni su prijelomi redova i uvlačenje prema opisana dva prolaza. Provjeren je isti redoslijed svih znakova osim razmaka i prijeloma. Tačan uzrok gubitka formatiranja nije utvrđen. [Provjera transkripcije](transcription.log) · [Stvarni diff ispravke](fix.diff)

Ispravka razrješava SKU i validira količinu svake izvorne stavke, pa tek nakon svih uspješnih provjera povećava raspoložive količine. Trošak liste raste linearno s brojem stavki. Valjanost je potvrđena za specificirane ulaze i provjerene greške validacije u jednom procesu. Atomarnost pri konkurentnim pozivima ili nepredviđenom kvaru tokom upisa nije eksperimentalno ispitana.
