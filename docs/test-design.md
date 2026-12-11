# Dizajn i nezavisna provjera testova

Testovi iz tests/ nastali su uz pomoć AI-a. Fixture store pri svakom testu registruje 100 monitora i 5 tastatura. Web fixture pravi novu Flask aplikaciju. Redoslijed izvođenja ne utiče na rezultat. Raspored pripreme, izvršenja i provjere (AAA) vidi se npr. u testu otkaza nakon djelimične isporuke. Imena povezuju operaciju, scenario i očekivani rezultat.

Za količinu rezervacije od 100 testovi pokrivaju 1, 99, 100 i 101. Za prijem su obuhvaćene nevažeće klase −1, 0, bool i razlomljeni broj. Početna zaliha i prag smiju biti 0. Broj jedinica u stavci mora biti veći od 0. Obični otkaz i djelimična isporuka prvobitno su se provjeravali odvojeno. Njihov slijed nije bio pokriven do commita s popravkom.

## Radni list za tim

Ove specifikacije predložio je AI. Student samostalno izračunava međuiskaze, provjerava očekivanje i bilježi datum, inicijale, reviziju i dokaz izvršenja. Prazna polja ostaju timu.

| ID | Preduslov i radnja | Predloženi kriterij | Studentska provjera i dokaz |
|---|---|---|---|
| T1 | MON=100. Naručiti 30, rezervisati, isporučiti 20, otkazati ostatak. | Raspoloživo 80, rezervisano 0, fizičko 80. Stavka isporučeno 20 i otkazano 10. | |
| T2 | MON=100, KEY=5. Rezervisati MON=2 i KEY=6 u istom nalogu. | Obje zalihe ostaju iste, status Created. | |
| T3 | Isporučiti 4, vratiti 1 pa pokušati vratiti još 4. | Drugi povrat se odbija, kumulativno vraćena 1. | |
| T4 | Na raspolaganju je 5. Rezervisati 5, pa drugom narudžbom pokušati rezervisati 1. | Prva rezervacija uspije, druga je odbijena. Fizičko ostaje 5. | |

Za drugi nezavisni primjer student bira svoju kombinaciju ranije otkazanih i vraćenih stavki. Bilježi vlastito obrazloženje prije pokretanja.
