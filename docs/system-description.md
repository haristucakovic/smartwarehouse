# Sistem i poslovna pravila

Smart Warehouse je sistem na kojem se ispituje upravljanje verzijama u okviru teme 16 na ETF-u u Sarajevu. Podaci se čuvaju u memoriji jednog Python procesa. Flask rukuje HTTP zahtjevima i obrascima, Jinja2 generiše HTML, a `Warehouse` provodi poslovna pravila. Svaki primjerak aplikacije ima zasebno skladište. HTTP operacije nad skladištem izvršavaju se uz zaključavanje. Ponovno pokretanje procesa i opcija za reset vraćaju isto početno demonstracijsko stanje.

`Product` čuva SKU, naziv, kategoriju i opcionalni prag dopune. SKU se normalizuje uklanjanjem okolnih razmaka i pretvaranjem u velika slova. `Inventory` vodi raspoloživu i rezervisanu količinu. Fizičko stanje je njihov zbir. Prag se poredi s raspoloživom količinom, uključujući jednakost. Narudžba ima redni broj, prioritet, historiju i stavke sa količinama.

| Operacija za q jedinica | Raspoloživo | Rezervisano | Fizičko |
|---|---:|---:|---:|
| Prijem ili povrat | +q | 0 | +q |
| Rezervacija | −q | +q | 0 |
| Isporuka | 0 | −q | −q |
| Otkaz rezervisanog ostatka | +q | −q | 0 |

Nova narudžba čeka rezervaciju. Iz stanja Created moguće je rezervisati sve stavke ili ih otkazati bez promjene zalihe. Iz Reserved moguće je isporučiti dio, sve ili otkazati ostatak. Iz Partially shipped moguće je nastaviti isporuku ili otkazati ostatak. Povrat se evidentira nakon zatvaranja isporuke, iz Shipped, Partially cancelled ili Partially returned. Kumulativni povrat je ograničen isporučenom količinom. Returned označava povrat svih stvarno isporučenih jedinica. Količina shipped ostaje historijski podatak.

Prije izmjene više artikala servis provjerava sve stavke. Aktivne narudžbe visokog prioriteta prikazuju se prije narudžbi normalnog prioriteta. Unutar istog prioriteta vrijedi redoslijed kreiranja. Završene narudžbe nemaju otvoren zahtjev za isporuku, a povrat i dalje može biti moguć.

Izvorni kod je u `warehouse/` i `app.py`. Predlošci su u `templates/`, stilovi u `static/`, a redovni testovi u `tests/`. Za aplikaciju nisu potrebni trajna baza podataka ni mrežna usluga.
