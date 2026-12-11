# Glavna grana i zaštita

Početna historija na main je linearna zbog kontrolisanog eksperimenta. Nakon popravke rad prelazi na kratke grane i male PR-ove. Funkcionalna grana nastaje od posljednjeg main, lokalno izvršava testove i brzo se vraća u glavni tok kroz pregled i obavezni zeleni CI. Ne postoji dugotrajna razvojna grana. Eksperimentalne reference ostaju sačuvane radi reprodukcije.

| Grana ili oznaka | Namjena |
|---|---|
| main | Stabilna aplikacija sa ispravkom i CI |
| bisect-good, bisect-bad, stable-corrected | Nepromjenjive referentne tačke |
| feature/receiving-validation, feature/receiving-calculation | Zasebni zahtjevi za zajednički metod |
| experiment/merge-conflict | Integracijska grana za pokušaj spajanja |
| experiment/ai-review | Nespajani prijem po manifestu s kontrolnim defektima |
| demo/required-check | Crvena i zelena revizija PR-a #1 |
| feature/research-evidence | Dokazi i materijali za završni izvještaj |

Repozitorij je javan uz izričito odobrenje korisnika. GitHub je odbio upis workflowa preko HTTPS tokena bez workflow ovlaštenja. Za objavu je upotrijebljen postojeći autorizovani SSH pristup istom repozitoriju. Početna objava prethodila je uvođenju zaštite. Podešavanje je potvrđeno čitanjem API-ja. Zaštita nije zaobiđena pri demonstraciji.

```sh
gh api repos/haristucakovic/smartwarehouse/branches/main/protection
gh pr view 1 --repo haristucakovic/smartwarehouse --json headRefOid,mergeStateStatus,statusCheckRollup
gh run view 48820062358 --repo haristucakovic/smartwarehouse --log-failed
gh run view 48820251283 --repo haristucakovic/smartwarehouse
```

CI za svaki push na main i PR prema main instalira zaključane zavisnosti, izvršava testove uz branch coverage i kreira JUnit i coverage XML. Korak za arhiviranje koristi always() i čuva raspoložive izvještaje i kada test ne prođe. Neuspješan pytest vraća neuspjeh cijelog posla. Rekonstrukcija postavki za drugi repozitorij je moguća kroz Settings → Branches → pravilo za main, obavezni PR, obavezne ažurne provjere Warehouse tests, primjena na administratore, zabranjeni force push i brisanje grane.
