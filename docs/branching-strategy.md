# Strategija grananja i zaštita glavne grane

Historija do oznake `bisect-bad` linearna je radi eksperimenta s Git Bisectom. Nakon ispravke primijenjen je rad na kratkotrajnim granama i pregled izmjena kroz zahtjeve za spajanje (PR). Funkcionalne grane polaze od grane `main`, a uslov za spajanje je uspješna CI provjera. Eksperimentalne grane i oznake čuvaju revizije potrebne za reprodukciju.

| Grana ili oznaka | Namjena |
|---|---|
| `main` | Stabilna aplikacija s ispravkom regresije i CI provjerom |
| `bisect-good`, `bisect-bad`, `stable-corrected` | Referentne revizije prije regresije, na kraju defektne historije i poslije ispravke |
| `feature/receiving-validation`, `feature/receiving-calculation` | Nezavisne izmjene validacije prijema i preračunavanja pakovanja |
| `experiment/merge-conflict` | Eksperimentalno spajanje s primijenjenim AI rješenjem |
| `experiment/ai-review`, `experiment/ai-review-fix` | Izvorna i ispravljena revizija za recenziju grupnog prijema |
| `demo/required-check` | Neuspješna i uspješna revizija demonstracijskog PR-a #1 |
| `feature/research-evidence` | Dokumentacija i istraživački dokazi |

Repozitorij je javno dostupan. Na grani `main` zaštita zahtijeva PR i ažurnu, uspješnu provjeru `Warehouse tests`. Pravila vrijede i za administratore. Prisilni upis i brisanje grane su zabranjeni. Postavke su dokumentovane GitHub API zapisom. [Repozitorij](https://github.com/haristucakovic/smartwarehouse) · [Zapis postavki zaštite](../experiments/ci/protection.json)

CI se pokreće pri upisu na `main` i pri izmjenama PR-a usmjerenog prema toj grani. Posao instalira zavisnosti iz `requirements.txt`, pokreće Pytest s mjerenjem pokrivenosti grana i generiše JUnit i coverage XML. Korak s uslovom `always()` pohranjuje dostupne izvještaje i kada testovi ne prođu. U tom slučaju posao završava neuspjehom.

## Provjera na GitHubu

```sh
gh api repos/haristucakovic/smartwarehouse/branches/main/protection
gh pr view 1 --repo haristucakovic/smartwarehouse --json headRefOid,mergeStateStatus,statusCheckRollup
gh run view 48820062358 --repo haristucakovic/smartwarehouse --log-failed
gh run view 48820251283 --repo haristucakovic/smartwarehouse
```
