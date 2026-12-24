# Nezavisna AI recenzija koda

Eksperiment poredi grupni prijem po manifestu na grani `experiment/ai-review` s ispravkom na grani `experiment/ai-review-fix`. Referentni nalazi i kontrolni testovi zabilježeni su prije nezavisne recenzije. [Prompt](prompt.md) · [Referentni nalazi](ground-truth.md) · [Kontrolni testovi](acceptance.py) [Evaluacija s rezultatima i originalnim odgovorom](evaluation.md)

Komande se izvršavaju iz korijena klona na dokumentacijskoj grani, uz pripremljeno virtualno okruženje.

```sh
git fetch --all
git worktree add --detach ../warehouse-review-before 442cb332ce43127088775ffb12cf9af594186f48
git worktree add --detach ../warehouse-review-after d74a11f6a6868b9e1034bd48dfd7ab921ad10980
.venv/bin/python experiments/ai-review/measure.py ../warehouse-review-before .local/review-repeat-before
.venv/bin/python experiments/ai-review/measure.py ../warehouse-review-after .local/review-repeat-after
(cd experiments/ai-review && sha256sum -c originals.sha256)
```

Za svako mjerenje koristi se novo izlazno odredište. Skripta za svaku grupu pohranjuje terminalski zapis s izlaznim kodom i JUnit izvještaj. Očekivani padovi testova na originalnoj reviziji ulaze u izvještaj. Greške infrastrukture prekidaju mjerenje.
