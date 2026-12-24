# Metoda i izmjereni rezultati

Istraživačko pitanje je koliko pokretanja determinističkog testa zahtijeva pronalaženje prve revizije s poznatim defektom u linearnoj historiji. Prvih 30 commitova nastalo je inkrementalno. Ispravan otkaz je dostupan od commita 10. Kontrolisana izmjena u commitu 13 pri otkazivanju vraća na zalihu cijelu naručenu količinu, uključujući već isporučene jedinice. Redovni testovi prije i poslije te izmjene prolaze. Isti defekt ostaje do kraja commita 30.

| Referenca | Revizija | Uloga |
|---|---|---|
| bisect-good | 21f93f2 | Prva implementacija ispravnog otkaza |
| Prvi defektni commit | 5dd4ae2 | Promijenjeno knjiženje povrata na dostupnu zalihu |
| bisect-bad | 55a6fe4 | Kraj linearne historije, 38 tadašnjih testova prolazi |
| stable-corrected | e631800 | Popravka i specifični regresijski test |

Isti redoslijed za MON pokreće se na svakoj reviziji. Početno je 100, rezerviše se 30, isporučuje 20, otkazuje ostatak. Prije otkaza očekuje se 70 dostupnih, 10 rezervisanih i 80 fizičkih jedinica. Nakon otkaza obje krajnje revizije prikazuju 20 isporučenih i 10 otkazanih jedinica. Raspoloživa, rezervisana i fizička količina iznose 80/0/80 na ispravnoj i 100/0/100 na defektnoj reviziji. Fizička količina u oba slučaja odgovara zbiru raspoložive i rezervisane količine. Grešku otkriva poređenje s očekivanom fizičkom količinom poslije isporuke.

Skripta pravi privremeni klon, smješta kopiju sonde izvan njega i koristi isti interpreter za sve revizije. Ishod 0 označava očekivane vrijednosti, 1 prepoznatu grešku, a 125 neispitljivu reviziju. Krajnje tačke provjerene su zasebno. Mjerenje počinje prije komandi za postavljanje Bisecta, odnosno prije dohvata redoslijeda za sekvencijalnu pretragu. Obuhvata Git operacije i pokretanje sonde do pronalaska greške. Priprema klona, krajnje provjere i naknadni reset nisu uključeni.

| Pretraga na istih 20 kandidata | Izvršenja sonde | Vrijeme |
|---|---:|---:|
| Git Bisect | 5 | 0,230516 s |
| Sekvencijalno od najstarije revizije | 3 | 0,124241 s |

Dvije provjere krajnjih tačaka zajedničke su i izostavljene iz brojeva izvršenja u tabeli. Obje pretrage identifikovale su commit `5dd4ae2`. Sekvencijalna pretraga ima najgori slučaj O(n), a binarna O(log n) uz stabilan test i jedan prelaz iz ispravnog u neispravno ponašanje. Ovdje je defekt treći kandidat. To objašnjava prednost sekvencijalne pretrage u ovom mjerenju. Vrijeme zavisi od okruženja, trajanja testa i izbora raspona. Rezultati vrijede za posmatranu historiju i jedan defekt.

## Testovi i CI

Na reviziji `945ce1c` izvršeno je 39 testova na Linuxu uz Python 3.14.10, pytest 9.2.0, pytest-cov 7.1.0 i Git 2.56.1. Pokriveno je 244/264 izvršivih linija (92,42%) i 58/70 grana (82,86%). Kombinovana mjera iznosi 90,42%. [Izvještaji o testovima i pokrivenosti](../experiments/verification/)

Na reviziji `ad72c46` demonstracijskog PR-a #1 aplikacija je odbijala rezervaciju tačno raspoložive količine. GitHub je prijavio 1 neuspješan i 38 uspješnih testova te stanje BLOCKED. Ispravka `26ab641` dopušta rezervaciju posljednje jedinice i dodaje test sljedeće narudžbe. Nakon ispravke i dodavanja testa prošlo je svih 40 testova, a PR je prešao u stanje `CLEAN`. Zaštita zahtijeva PR i ažurnu provjeru `Warehouse tests`, vrijedi i za administratore i zabranjuje prisilni upis. Obavezni broj ljudskih odobrenja je 0. [Postavke i ishodi CI provjere](../experiments/ci/)

## Reprodukcija

```sh
git fetch --tags
.venv/bin/python experiments/bisect/reproduce.py .local/bisect-repeat
git show 5dd4ae2 -- warehouse/service.py
```

Za svako ponavljanje koristiti novo izlazno odredište. [Identifikatori revizija, terminalski zapis i diff](../experiments/bisect/measured/)

Naknadna provjera svake pojedinačne revizije od commita 10 do 30 potvrdila je tri ispravna i zatim 18 uzastopnih defektnih stanja. Zapis je u experiments/bisect/full-range.log. Ova provjera je dodatna i ne ulazi u ranije navedena mjerenja. Za buduće reprodukcije klasifikator uz izlazni kod traži završnu oznaku sonde. Pad komande ili prazan rezultat bez te oznake vraća 125. Ponovljena pretraga s ovim provjerama ponovo je pronašla isti prvi loš commit.

## Nezavisno AI rješavanje konflikta

Grane za validaciju prijema i preračunavanje pakovanja mijenjale su metodu `receive` i izazvale konflikt pri spajanju. Prvo AI rješenje očuvalo je obje funkcionalnosti te postojeći poziv s dva argumenta. Na reviziji `6bc7f55` prošao je 41 redovni i 9 prihvatnih testova. Dopunske provjere potvrdile su primjenu granice od 250 jedinica nakon preračunavanja pakovanja i očuvanje rezervacija. [Evaluacija i dokazi](../experiments/merge-conflict/evaluation.md)

## Nezavisna AI recenzija grupnog prijema

U evaluaciji od 11. decembra 2026. pet prijavljenih ponašanja reproducirano je na reviziji `442cb33`. F1, F2 i F5 proizlaze iz prepisivanja redova za isti normalizovani SKU (R1). U slučaju F5 prepisivanje prikriva neispravnu količinu. F3 i F4 proizlaze iz knjiženja prve stavke prije završetka svih provjera (R2). Za dva unaprijed definisana uzroka izmjereni su TP=2, FP=0 i FN=0. Precision i recall su 100%, a F1-score je 1,00.

Iste tri grupe imale su 45 prolaznih i 20 neuspješnih testova prije ispravke, odnosno 65 prolaznih i 0 neuspješnih poslije. Svih 40 redovnih testova prolazilo je i uz defekt. Razliku su otkrila oba nezavisna kontrolna testa i 18 od 23 dodatna slučaja. Rezervacije monitora i tastatura očuvane su u obje verzije. Ispravka `d74a11f` ispitana je na zasebnoj grani nakon vraćanja prijeloma i uvlačenja u izvezenom bloku koda. Mjerenje je ograničeno na jednu recenziju i dva kontrolna uzroka. [Evaluacija, dokazi i izvještaji](../experiments/ai-review/evaluation.md)
