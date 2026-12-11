# Evaluacija

Status je pripremljen eksperiment. Nezavisni odgovor još nije zaprimljen. Puni testovi na grani A i na grani B prošli su zasebno sa po 40 prolaznih slučajeva. Spajanje je vratilo izlaz 1 uz konflikt u warehouse/service.py.

| Provjera originalnog AI odgovora | Očekivanje | Stvarno mjerenje |
|---|---|---|
| Validacija jedinica | Najviše 250 jedinica po prijemu | Čeka odgovor |
| Račun pakovanja | Broj pakovanja × veličina pakovanja | Čeka odgovor |
| Složena granica | 25 × 10 prolazi, 21 × 12 se odbija bez promjene | Čeka odgovor |
| Postojeći pozivi i novi kvarovi | Redovni i prihvatni testovi prolaze | Čeka odgovor |
| Ručne korekcije | Zabilježiti tek nakon prvog mjerenja | Čeka odgovor |
