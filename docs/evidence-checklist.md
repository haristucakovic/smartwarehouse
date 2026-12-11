# Evidencija za odbranu

| Stavka | Sačuvani dokaz ili potrebna radnja |
|---|---|
| Historija i endpointi | Oznake bisect-good i bisect-bad, 30 linearnih commitova do bisect-bad. |
| Bisect i sekvencijalna pretraga | experiments/bisect/measured/terminal.log, bisect.log i first-bad.diff. |
| Test koji izlaže regresiju | experiments/bisect/regression-before.log, test u tests/test_shipments.py, stable-corrected. |
| Lokalni rezultati | experiments/verification/pytest.log, results.xml, line-branch.xml, coverage-branches.json. |
| Pregled, inventar, narudžbe i razlika 80/100 | Šest stvarnih slika lokalnog Flask servera u experiments/screenshots/. |
| Neuspješan/uspješan CI | Slike github-failed.png i github-passed.png, podaci i odlomak stvarnog loga u experiments/ci/. |
| Zaštita main | experiments/ci/protection.json. Za sliku postavki prijaviti se administratorskim nalogom i otvoriti Settings → Branches → main → Edit. Snimiti zahtjev za PR, obavezni status, zabranu zaobilaženja i zabranu force pusha. |
| Terminal Bisect | Za dodatnu sliku pokrenuti reprodukciju iz README-a i u terminalu prikazati redove oko prvog lošeg commita iz novog terminal.log. U istoj slici uključiti hash i izlaz sonde. |
| Oznake konflikta | Otvoriti experiments/merge-conflict/conflicted.py.txt na metodi receive i snimiti oba markera i separator s okolnim kodom. |
| Nezavisni AI eksperimenti | Tačni promptovi i kontrolni podaci su u experiments/merge-conflict/ i experiments/ai-review/. Sirovi odgovor i ishod upisati isključivo po stvarnom pokretanju. |
| Studentski dio | Dopuniti kartice testova, stvarne doprinose, konačni PDF i prezentaciju do 12 minuta. |

Slike aplikacije nastale su u Chromium pregledniku nad stvarnim lokalnim HTTP serverima. Za oba ekrana otkaza upotrijebljeni su isti HTTP obrasci i redoslijed operacija sa portala, na revizijama s različitim servisnim kodom. Slike GitHuba su prikaz dva javna izvršenja workflowa. API zapisi čuvaju stanje PR-a u trenutku provjere.
