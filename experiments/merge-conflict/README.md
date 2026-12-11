# Sukob pri prijemu robe

Nezavisna sesija je završena. Svih 50 Pytest slučajeva prošlo je na eksperimentalnom merge commitu `6bc7f55`. [Evaluacija i upute za provjeru objavljenog rješenja](evaluation.md)

Baza i vrhovi grana A i B navedeni su tim redom u revisions.txt. Obje grane polaze od stable-corrected. A odbija pojedinačni prijem iznad 250 fizičkih jedinica. B pretvara broj pakovanja u pojedinačne jedinice i zadržava postojeći poziv sa dva argumenta. Oba zahtjeva mijenjaju istu operaciju ažuriranja zalihe. Granice i kombinacija zahtjeva provjeravaju se nezavisno u acceptance.py. Taj fajl ne slati AI-u.

Iz korijena klona nakon `git fetch --all --tags`:

```sh
project=$(pwd)
git worktree add --detach ../warehouse-merge origin/feature/receiving-validation
cd ../warehouse-merge
git merge --no-ff origin/feature/receiving-calculation
git status --short
cat warehouse/service.py
```

Očekivan je izlaz 1 pri spajanju i oznaka UU. Original iz mjerenja sačuvan je u conflicted.py.txt. Poslati samo prompt.md u novu sesiju. Sačuvati odgovor doslovno u raw-response.txt i zapisati alat, model ako je dostupan, datum i način izolacije. U eksperimentalnom worktreeju zamijeniti samo konfliktni metod metodom iz odgovora. Sačuvati eventualne oznake Markdown u sirovom odgovoru. Pri primjeni smiju se ukloniti samo vanjske oznake bloka. Evidentirati svaku dodatnu intervenciju.

```sh
"$project/.venv/bin/python" -m pytest -c pytest.ini -q tests "$project/experiments/merge-conflict/acceptance.py"
```

Prvo zabilježiti prolaz/pad neizmijenjenog odgovora i sačuvati diff. Ocijeniti konverziju pakovanja, validaciju maksimalne količine, kombinaciju zahtjeva, stare pozive i nove greške. Tek poslije prvog mjerenja evidentirati eventualne ručne popravke. Za prekid vlastite reprodukcije koristiti `git merge --abort` u eksperimentalnom worktreeju.
