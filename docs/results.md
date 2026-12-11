# Metoda i izmjereni rezultati

Istraživačko pitanje je koliko pokretanja determinističkog testa zahtijeva lociranje prve pojave poznate greške u linearnoj historiji. Prvih 30 commitova nastalo je inkrementalno. Ispravan otkaz je dostupan od commita 10. Kontrolisana izmjena u commitu 13 vraća originalnu naručenu količinu pri otkazu rezervisanog ostatka. Redovni testovi prije i poslije te izmjene prolaze. Isti defekt ostaje do kraja commita 30.

| Referenca | Revizija | Uloga |
|---|---|---|
| bisect-good | 21f93f2 | Prva implementacija ispravnog otkaza |
| prvi bad | 5dd4ae2 | Promijenjeno knjiženje povrata na dostupnu zalihu |
| bisect-bad | 55a6fe4 | Kraj linearne historije, 38 tadašnjih testova prolazi |
| stable-corrected | e631800 | Popravka i specifični regresijski test |

Isti redoslijed za MON pokreće se na svakoj reviziji. Početno je 100, rezerviše se 30, isporučuje 20, otkazuje ostatak. Prije otkaza očekuje se 70 dostupnih, 10 rezervisanih i 80 fizičkih jedinica. Nakon otkaza oba kraja daju 20 isporučenih i 10 otkazanih. Ispravni kraj daje 80/0/80, a defektni 100/0/100 za dostupno/rezervisano/fizičko. Sam zbir inventarnih kolona ostaje konzistentan u oba slučaja. Grešku otkriva poređenje s očekivanom fizičkom količinom poslije isporuke.

Skripta pravi privremeni klon, smješta kopiju sonde izvan njega i koristi isti interpreter za sve revizije. Ishod 0 označava očekivane vrijednosti, 1 prepoznatu grešku, a 125 neispitljivu reviziju. Krajnje tačke provjerene su zasebno. Mjerenje počinje prije komandi za postavljanje Bisecta, odnosno prije dohvata redoslijeda za sekvencijalnu pretragu. Obuhvata Git operacije i pokretanje sonde do pronalaska greške. Priprema klona, krajnje provjere i naknadni reset nisu uključeni.

| Pretraga na istih 20 kandidata | Izvršenja sonde | Vrijeme |
|---|---:|---:|
| Git Bisect | 5 | 0,230516 s |
| Sekvencijalno od najstarije revizije | 3 | 0,124241 s |

Dvije provjere krajnjih tačaka zajedničke su i izostavljene iz brojeva izvršenja u tabeli. Oba postupka našla su isti commit. Sekvencijalna pretraga ima najgori slučaj O(n), a binarna O(log n) uz stabilan test i jedan prelaz iz ispravnog u neispravno ponašanje. Ovdje je defekt treći kandidat. To objašnjava prednost sekvencijalne pretrage u ovom mjerenju. Vrijeme zavisi od sistema, keša, cijene testa i izbora granica. Jedno mjerenje i jedan defekt ne daju osnov za statističku generalizaciju.

## Testovi i CI

Na bazi 945ce1c izvršeno je 39 testova pod Linuxom, Python 3.14.10, pytest 9.2.0, pytest-cov 7.1.0, Git 2.56.1. Pokriveno je 244/264 izvršivih linija (92,42%) i 58/70 grana (82,86%). Kombinovana mjera iznosi 90,42%. Pokrivenost mjeri izvršavanje, dok kvalitet provjere zavisi od tvrdnji u testu. Zadatak ne propisuje minimalni procenat. Izvještaji su u experiments/verification/. Lokalna putanja i naziv računara u XML-u zamijenjeni su relativnom putanjom i oznakom local. U zapisu Bisecta skriveni su identitet autora i apsolutna putanja projekta.

PR #1 je na ad72c46 odbio rezervaciju tačno raspoložive količine. GitHub je prijavio 1 neuspješan i 38 uspješnih testova te stanje BLOCKED. Ispravka 26ab641 dopušta rezervaciju posljednje jedinice i dodaje test sljedeće narudžbe. Provjera je uspješna, stanje CLEAN. PR uključuje dodatni test pa na njemu prolazi 40 testova. Zaštita zahtijeva PR i ažuran Warehouse tests, primjenjuje se i na administratore i isključuje force push. Obavezni broj ljudskih odobrenja je 0. Snimci i odgovori API-ja sačuvani su u experiments/screenshots/ i experiments/ci/.

## Reprodukcija

```sh
git fetch --tags
.venv/bin/python experiments/bisect/reproduce.py .local/bisect-repeat
git show 5dd4ae2 -- warehouse/service.py
```

Za svako ponavljanje koristiti novo izlazno odredište. Puni hashevi, redoslijed, izlaz komandi i stvarni diff su u experiments/bisect/measured/.

Naknadna provjera svake pojedinačne revizije od commita 10 do 30 potvrdila je tri ispravna i zatim 18 uzastopnih defektnih stanja. Zapis je u experiments/bisect/full-range.log. Ova provjera je dodatna i ne ulazi u ranije navedena mjerenja. Za buduće reprodukcije klasifikator uz izlazni kod traži završnu oznaku sonde. Pad komande ili prazan rezultat bez te oznake vraća 125. Ponovljena pretraga s ovim provjerama ponovo je pronašla isti prvi loš commit.
