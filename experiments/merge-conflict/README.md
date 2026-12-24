# Sukob pri prijemu robe

Dvije grane polaze od oznake `stable-corrected` i mijenjaju postupak ažuriranja zalihe. Grana `feature/receiving-validation` odbija pojedinačni prijem iznad 250 fizičkih jedinica. Grana `feature/receiving-calculation` pretvara pakovanja u pojedinačne jedinice i zadržava poziv s dva argumenta. Prihvatni testovi pokrivaju oba zahtjeva i njihovu kombinaciju. Baza i vrhovi grana navedeni su redom u popisu revizija. [Revizije](revisions.txt) · [Prihvatni testovi](acceptance.py)

Na eksperimentalnom commitu spajanja `6bc7f55` prošlo je svih 50 testova. [Evaluacija i provjera objavljenog rješenja](evaluation.md)

## Reprodukcija konflikta

Komande se izvršavaju iz korijena klona s pripremljenim virtualnim okruženjem.

```sh
git fetch --all --tags
project=$(pwd)
git worktree add --detach ../warehouse-merge origin/feature/receiving-validation
cd ../warehouse-merge
git merge --no-ff origin/feature/receiving-calculation
git status --short
cat warehouse/service.py
```

Očekivani izlazni kod spajanja je 1, uz oznaku `UU` za konflikt u `warehouse/service.py`. [Sačuvani konflikt](conflicted.py.txt) · [Zapis reprodukcije](reproduction.log)

Za ponavljanje AI eksperimenta koristi se svježa sesija kojoj se dostavlja samo `prompt.md`. Odgovor se bilježi u izvornom obliku, uz datum, alat i oznaku modela ako je dostupna. U eksperimentalnom radnom stablu zamjenjuje se konfliktna metoda. Prvo mjerenje koristi izvorno rješenje uz uklanjanje samo vanjskih oznaka bloka koda. Svaka naknadna intervencija evidentira se zasebno. [Prompt](prompt.md) · [Originalni odgovor](raw-response.txt)

```sh
"$project/.venv/bin/python" -m pytest -c pytest.ini -q tests "$project/experiments/merge-conflict/acceptance.py"
```

Pri evaluaciji se bilježi ishod testova i čuva diff. Provjeravaju se konverzija pakovanja, gornja granica prijema, kompatibilnost postojećeg poziva i ponašanje pri nevažećem unosu. Za prekid reprodukcije prije commita služi `git merge --abort` u eksperimentalnom radnom stablu.
