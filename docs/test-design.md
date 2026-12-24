# Dizajn i nezavisna provjera testova

Fikstura `store` za svaki test uspostavlja nezavisno skladište sa 100 monitora i 5 tastatura. Testovi web interfejsa koriste novu instancu Flask aplikacije. Nazivi testova opisuju operaciju, slučaj i očekivani ishod. Test otkazivanja nakon djelimične isporuke slijedi obrazac pripreme, izvršavanja i provjere (AAA).

Za zalihu od 100 jedinica provjerene su količine rezervacije 1, 99, 100 i 101. Testovi prijema obuhvataju nevažeće ulaze −1, 0, logičku vrijednost i razlomljeni broj. Početna zaliha i prag dopune mogu biti 0. Količina u stavci narudžbe mora biti pozitivna. Prvobitni testovi provjeravali su otkazivanje i djelimičnu isporuku odvojeno. Njihov slijed obuhvaćen je regresijskim testom uz ispravku.

## Radni list za nezavisnu provjeru

Za svaki slučaj potrebno je samostalno izračunati očekivano stanje i uporediti ga sa stanjem nakon izvršavanja. Uz opažanje se bilježe datum, inicijali, revizija i dokaz izvršavanja.

| ID | Preduslov i radnja | Kriterij | Opažanje i dokaz |
|---|---|---|---|
| T1 | MON = 100. Naručiti 30, rezervisati, isporučiti 20 i otkazati ostatak. | Raspoloživo 80, rezervisano 0, fizičko 80. U stavci je evidentirano 20 isporučenih i 10 otkazanih jedinica. | |
| T2 | MON = 100, KEY = 5. U istoj narudžbi pokušati rezervisati MON = 2 i KEY = 6. | Obje zalihe ostaju iste, a narudžba je u stanju `Created`. | |
| T3 | Isporučiti 4, vratiti 1 pa pokušati vratiti još 4. | Drugi povrat se odbija. Ukupno je vraćena 1 jedinica. | |
| T4 | Na raspolaganju je 5 jedinica. Rezervisati svih 5 pa drugom narudžbom pokušati rezervisati još 1. | Prva rezervacija uspijeva, druga se odbija. Fizička zaliha iznosi 5. | |

Za dodatni slučaj kombinovati ranije otkazane i vraćene stavke te obrazložiti očekivano stanje prije izvršavanja.
