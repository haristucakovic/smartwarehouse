# Smart Warehouse

Sistem za evidenciju zaliha i obradu narudžbi. Istraživački projekat iz Verifikacije i validacije softvera na ETF-u u Sarajevu, tema 16.

Domenska logika koristi memoriju jednog procesa. Flask prikazuje isti model kroz HTML obrasce.

## Pokretanje

Iz korijena repozitorija, uz Python 3.12 ili noviji i Git:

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
