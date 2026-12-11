# Nezavisni Code Review

Promjena uvodi grupni prijem po manifestu. Tačan diff između baze i eksperimentalne grane nalazi se u change.diff. Isti diff je dio samostalnog prompt.md. Redoslijed identifikatora je baza pa vrh grane. Redovni test te grane provjerava ispravan prijem različitih artikala. Kontrolni scenariji i njihovi zabilježeni padovi izdvojeni su u ground-truth.md, acceptance.py i ground-truth-tests.log.

U svježoj sesiji dostaviti samo prompt.md. Doslovan odgovor sačuvati kao raw-response.txt. Zabilježiti alat, model ako je prikazan i datum. Uz svaki nalaz navesti odgovarajuću tvrdnju iz odgovora i provjerljivu posljedicu. I propušteni nalazi i pogrešna upozorenja imaju red u evaluation.md.

```sh
project=$(pwd)
git worktree add --detach ../warehouse-review origin/experiment/ai-review
cd ../warehouse-review
"$project/.venv/bin/python" -m pytest -c pytest.ini -q tests
"$project/.venv/bin/python" -m pytest -c pytest.ini -q "$project/experiments/ai-review/acceptance.py"
```

Na originalnoj eksperimentalnoj reviziji očekuju se dva neuspješna kontrolna testa. Promjena je izdvojena iz glavne aplikacije.
