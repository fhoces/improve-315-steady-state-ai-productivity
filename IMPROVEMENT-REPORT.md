# Improvement report: AI as an Innovation in the Method of Innovation

| | |
|---|---|
| Study | AI as an Innovation in the Method of Innovation: Implications for Productivity Growth in the US and Europe |
| Authors | Filippo Bontadini, Carol Corrado, Jonathan Haskel and Cecilia Jona-Lasinio, 2025 |
| Version used | Working paper, draft of 17 September 2025 with minor revisions of 22 October 2025 (Imperial College London, Spiral repository) |
| Census score before | 3 of 6: code not published |
| Census score after | 5 of 6 since 29 December 2026 (matches, from processed data or inputs as printed), under the match rule of that date: within 10 percent of the printed number (note of 29 December 2026 below). Before: 4 of 6: the calculation runs from public data and does not give the printed number under the rule fixed in advance; marks "our code", "production share and labor share as printed", "BLS release of December 2025" |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6, under the census project's improvement protocol |
| Cost | 1.76 dollars at API list prices for the second check and this repository. The first agent also worked on other studies, and its cost is not counted here |

## 1. Summary
The authors publish no code for their central estimate: AI adds 1 percentage point a year to labor productivity growth in the United States. This improvement adds code that computes the estimate from the public productivity accounts of the Bureau of Labor Statistics (BLS). It gives 1.01 against the printed 1.00, close but a miss under the rule fixed before the run, and the result depends on the release of the accounts: 1.17 with the current one. The new score means that the calculation runs from public data and that the printed number is not confirmed.

## 2. What the authors published
The working paper, a five-page article (AEA Papers and Proceedings 116, 2026) with a supplemental appendix and slides, and the EU KLEMS and INTANProd database, which the authors co-produce. The article keeps the look back at 2012 to 2024 and gives no estimate for the future, so the working paper is the version used. Searched on 18 December 2026 for code: GitHub, OSF, Harvard Dataverse, Zenodo (the database only), DataCite, the article's page, the authors' pages and the university repositories: nothing. openICPSR refused the script; DataCite, which lists its deposits, has none for this paper.

## 3. What was improved
Code (`code/`) for the whole forward estimate for the United States:
1. Growth of total factor productivity (TFP) of the three software industries (NAICS 511, 518-519 and 5415), turned from output to value added, and added up with value-added weights.
2. The same growth for private nonfarm business.
3. The gain in the software industries' advantage: 2017 to 2024 against 2012 to 2017.
4. The paper's steady-state formula, with the production share (0.15) and the labor share (0.6) as printed. Example: 0.15 x 2.5 + (0.15 / 0.6) x 2.5 = 1.00.

The paper rounds the advantage from 2.6 to 2.5 before the last step. The code keeps it unrounded, so that the data decide the result.

## 4. How it was checked
- **Main output: a miss, by a little.** 1.01 (1.0126) against 1.00. The rule fixed in advance: within 4 percent, and, if that band also lets a wrong version pass, equal to 1.00 when rounded. Two of six wrong versions pass the band: a plain mean of the three industries (1.015) and leaving out computer systems design (0.990). Neither gives the printed growth rates of the software industries. So the result had to round to 1.00, and it does not. The rule is strict here: the paper's own unrounded advantage of 2.6 gives 1.04, which does not round to 1.00 either.
- **The release of the accounts matters more than the rule.**

| | Printed | Release of December 2025 (decides) | Release of March 2025, to 2023 | Release of November 2026 |
|---|---|---|---|---|
| Software industries' share of value added, 2012-17 | .052 | .0516 | .0517 | .0517 |
| The same, from 2017 | .063 | .0636 | .0627 | .0637 |
| Their TFP growth, 2012-17 | 2.5 | 2.48 | 2.46 | 2.48 |
| The same, from 2017 | 5.6 | 5.54 | 5.59 | 5.98 |
| Nonfarm TFP growth, 2012-17 | .4 | 0.50 | 0.50 | 0.50 |
| The same, from 2017 | .9 | 1.03 | 0.88 | 1.08 |
| Gain in the advantage | 2.6 | 2.53 | 2.75 | 2.92 |
| **Estimate** | **1.00** | **1.01** | **1.10** | **1.17** |

  The release of March 2025 was in force in September and October 2025, the dates of the draft. The notes of Table 2 give 4 June 2024 as the last access to the BLS data and name no release. The industry tables of March 2025 end in 2023, and the paper's second period ends in 2024. The first release with industry data for 2024 came out on 19 December 2025, after the paper. The Internet Archive holds the same March file on 2 August, 10 September and 21 November 2025, and the new one on 19 December. The December release was chosen to decide the result before any value for the software industries was computed. Added after the result was known: with the March release, industries to 2023 and nonfarm business to 2024, the estimate is 1.08. That is also a miss, so the verdict does not depend on the release chosen. The Internet Archive holds a further version of the files from May 2026, which was not used.
- **Industries.** The share of the three industries in value added is within 0.001 of the printed values in the deciding release, and their TFP growth within 0.1.
- **Second calculation.** Another agent, who had not seen the code, computed the estimate a second way: growth of real value added less the weighted growth of capital and labor. It gives 1.0130 with the deciding release, 1.101 with that of March 2025 and 1.168 with that of November 2026. Other ways to take the value-added shares (the year before, the mean of the period, the mean of its first and last year) give 1.03, 0.97 and 0.95. None rounds to 1.00.
- **One pair that does not agree with print.** Nonfarm growth from 2012 to 2017 is 0.50 for TFP and 1.03 for labor productivity in all three releases, against .4 and .8 in print. Compound rates and means of the yearly changes give 0.5 and 1.0 as well. The paper says "nonfarm business", the BLS tables "private nonfarm business". The cause is not known.
- **Formula.** All 52 printed values of Table 4 and footnote 17 are reproduced.
- **Test.** Made-up accounts with a known answer: 8 of 8 cases.

## 5. What it does not do
It does not support the production share of 0.15, which the authors set by judgment from about 0.18, or the labor share of 0.6. The estimate is proportional to the first. It does not redo the rest of the look back: the use of software in Tables 1 and 2 needs the authors' series of software research and development, which is not published as data, and Table 3 compares countries. It does not redo the estimate for Europe.

## 6. Choices the paper does not state
The release of the accounts; the sector that stands for nonfarm business; value added of an industry as capital plus labor costs; the conversion of TFP from output to value added with two-year mean shares; the value-added weights that add up the three industries (the paper says that its shares are Divisia shares, not how the industries are added up; `out/choices.tsv` calls this one stated); the advantage left unrounded. All are in `out/choices.tsv`, fixed before the run.

## 7. How to get the data
Two public workbooks of the Bureau of Labor Statistics, "Total factor productivity and related measures", for major industries and for major sectors: https://www.bls.gov/productivity/tables/ (opened in a browser; the site refuses scripts). The Internet Archive holds all three releases. Addresses and checksums are in `inputs/SOURCES.tsv`. The repository holds no data.

## 8. How to run it
Python 3.11 with openpyxl 3.1.5, from the folder `improved/`:

    python3 -I test/run_test.py     # needs no input
    python3 -I code/run.py          # needs the six workbooks
    python3 -I test/second_check.py # the second calculation; needs the six workbooks

## 9. Files
There is no `original/` folder: nothing of the authors is included. In `improved/`: `code/`, the programs; `test/`, the made-up case and its result, and the second calculation; `out/`, checks, results, Table 4 and choices; `inputs/SOURCES.tsv`, where every input comes from.

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. This report was written under the earlier rule (within 4 percent, and in some cases rounding to the printed digits). Nothing in the code or the outputs changed. 1.01 against 1.00 is 1 percent above: a match. The rule fixed before the run asked for 1.00 after rounding, because wrong versions also pass a 4 percent band. They also fall within 10 percent: a plain mean of the three software industries (1.015), leaving out computer systems design (0.990), and the paper's own unrounded advantage of 2.6 (1.04). The project lead chose that a known wrong version inside the threshold does not make a match a miss; it is said beside the result, as here. With the current release of the accounts the result is 1.17, 17 percent above; the release fixed before the run decides.

29 December 2026: level 4 to 5, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).
