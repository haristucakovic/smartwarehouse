# Nezavisni Code Review

Eksperiment poredi originalni prijem po manifestu na grani experiment/ai-review sa ispravkom na grani experiment/ai-review-fix. Tačan ulaz za Temporary Chat je prompt.md, a ranije zapisani referentni nalazi i testovi su ground-truth.md i acceptance.py. [Evaluacija s rezultatima i originalnim odgovorom](evaluation.md)

Za ponavljanje iz korijena dokumentacijske grane, uz pripremljeno virtualno okruženje:

```sh
git fetch --all
git worktree add --detach ../warehouse-review-before 442cb332ce43127088775ffb12cf9af594186f48
git worktree add --detach ../warehouse-review-after d74a11f6a6868b9e1034bd48dfd7ab921ad10980
.venv/bin/python experiments/ai-review/measure.py ../warehouse-review-before .local/review-repeat-before
.venv/bin/python experiments/ai-review/measure.py ../warehouse-review-after .local/review-repeat-after
(cd experiments/ai-review && sha256sum -c originals.sha256)
```

Skripta zahtijeva novo odredište za svako mjerenje. Za svaku grupu pohranjuje terminalski izlaz sa stvarnim izlaznim kodom i JUnit XML. Očekivani padovi testova na originalnoj reviziji ulaze u izvještaj. Greške infrastrukture prekidaju mjerenje.
