# Evidencija za odbranu

| Stavka | Dokaz |
|---|---|
| Historija i krajnje revizije | Oznake `bisect-good` i `bisect-bad`, 30 linearnih commitova do `bisect-bad`. |
| Bisect i sekvencijalna pretraga | [Terminalski zapis](../experiments/bisect/measured/terminal.log), [Git Bisect zapis](../experiments/bisect/measured/bisect.log) i [diff prvog defektnog commita](../experiments/bisect/measured/first-bad.diff). |
| Regresijski test | [Pad testa prije ispravke](../experiments/bisect/regression-before.log) i [test u stabilnoj verziji](../tests/test_shipments.py). |
| Lokalni testovi i pokrivenost | [Pytest zapis, JUnit i izvještaji o pokrivenosti](../experiments/verification/). |
| Interfejs i fizička zaliha prije i poslije ispravke | Šest snimaka lokalne aplikacije, uključujući stanja 100 i 80 jedinica nakon otkaza. [Snimci](../experiments/screenshots/) |
| CI i zaštita grane `main` | [Postavke i ishodi PR-a](../experiments/ci/), [neuspješna provjera](../experiments/screenshots/github-failed.png) i [uspješna provjera](../experiments/screenshots/github-passed.png). |
| Nezavisno AI rješavanje konflikta | Izvorni markeri, prompt, originalni odgovor, snimak, diff i rezultati testova. [Dokazi](../experiments/merge-conflict/) |
| Nezavisna AI recenzija koda | Izvorni diff, prompt, originalni odgovor, snimci i izvještaji prije i poslije ispravke. [Dokazi](../experiments/ai-review/) |
| Studentske provjere i doprinosi | [Radni list](test-design.md) i [tabela doprinosa](demonstration-guide.md#materijali-za-predaju). |

Snimci aplikacije nastali su u Chromiumu pri radu lokalnog Flask servera. Za poređenje stanja nakon otkaza korišteni su isti obrasci i slijed operacija na dvije revizije. GitHub snimci prikazuju dva izvršavanja CI provjere. API zapisi bilježe stanje PR-a u trenutku provjere.

Za prikaz zaštite grane tokom odbrane može se otvoriti pravilo za `main` u GitHub postavkama. Terminalski prikaz Bisecta treba obuhvatiti identifikator prvog defektnog commita i izlaz testa. Pri prikazu konflikta potrebno je obuhvatiti obje izmjene i Git markere oko metode `receive`.
