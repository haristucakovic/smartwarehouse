# Smart Warehouse

Smart Warehouse je sistem za evidenciju zaliha i obradu narudžbi, razvijen u okviru teme 16 iz predmeta Verifikacija i validacija softvera na ETF-u u Sarajevu.

Podaci se čuvaju u memoriji jednog procesa. Flask aplikacija omogućava pristup skladišnom modelu putem HTML obrazaca.

## Pokretanje

Za pokretanje su potrebni Python 3.12 ili noviji i Git. Komande se izvršavaju iz korijena repozitorija.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m flask --app app run
```

Otvoriti http://127.0.0.1:5000. Dugme **Reset demo data** vraća početne proizvode i narudžbe. Ponovno pokretanje procesa također vraća demo stanje.

```sh
.venv/bin/python -m pytest -q
.venv/bin/python -m pytest --cov=warehouse --cov=app --cov-branch --cov-report=term-missing
```

## Eksperimenti i dokazi

```sh
git fetch --all --tags
git log --reverse --oneline bisect-bad
.venv/bin/python experiments/bisect/reproduce.py .local/bisect-repeat
git diff bisect-good bisect-bad -- warehouse/service.py
```

Skripta izvršava pretrage u privremenom klonu. Za svako mjerenje koristi se novo izlazno odredište. Oznake `bisect-good`, `bisect-bad` i `stable-corrected` upućuju na početnu ispravnu reviziju, posljednju defektnu reviziju i reviziju s ispravkom.

- [Opis sistema i poslovna pravila](docs/system-description.md)
- [Dizajn testova i radni list](docs/test-design.md)
- [Metodologija i izmjereni rezultati](docs/results.md)
- [Grane, zaštita i CI](docs/branching-strategy.md)
- [Reprodukcija konflikta](experiments/merge-conflict/README.md) i [Code Review](experiments/ai-review/README.md)
- [Plan demonstracije i tabela doprinosa](docs/demonstration-guide.md)
- [Evidencija dokaza](docs/evidence-checklist.md) i [upotreba AI-a](docs/ai-usage.md)
- [GitHub repozitorij](https://github.com/haristucakovic/smartwarehouse) i [demonstracijski PR](https://github.com/haristucakovic/smartwarehouse/pull/1)

Grane `feature/receiving-validation` i `feature/receiving-calculation` čuvaju nezavisne izmjene prijema robe. `experiment/merge-conflict` čuva ishod eksperimentalnog spajanja. Grane `experiment/ai-review` i `experiment/ai-review-fix` sadrže izvornu i ispravljenu verziju grupnog prijema. Stabilna aplikacija se pokreće s grane `main`.
