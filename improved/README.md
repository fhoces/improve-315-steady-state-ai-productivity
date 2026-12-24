# Code: the central estimate for the United States, from the BLS productivity accounts

The report is in [IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md). Python 3.11 with openpyxl. No data are included.

Save the two workbooks of each release under these names. The Bureau of Labor Statistics replaces the files at each release. The Internet Archive
holds all three releases. The exact addresses and the sha256 of each file are in `inputs/SOURCES.tsv`.

| Folder | Release | Use |
|---|---|---|
| `inputs/r2025b/` | 19 December 2025 | decides the result: the first release with industry data for 2024 |
| `inputs/r2025mar/` | 21 March 2025 | comparison: the release in force at the dates of the draft (September and October 2025); industries to 2023 |
| `inputs/r2026nov/` | 20 November 2026 | comparison: the current release |

In each folder: `major-industry-total-factor-productivity-klems.xlsx` and `total-factor-productivity-major-sectors.xlsx`.

    python3 -I test/run_test.py     # made-up accounts with a known answer; needs no input
    python3 -I code/run.py          # everything; writes out/checks.txt, out/results.csv and out/table4.csv
    python3 -I test/second_check.py # a second calculation that shares no code with the first; writes out/second_check.txt

- `code/steady_state.py`: the formula of the paper, Table 4 and footnote 17.
- `code/run.py`: reads the accounts, computes the growth rates, the advantage and the estimate, and tests the match rule.
- `out/choices.tsv`: every choice, fixed before the run; `out/frozen_at.txt`: when, and what had been seen.
