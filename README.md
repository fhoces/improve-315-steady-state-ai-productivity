# Improvement of "AI as an Innovation in the Method of Innovation: Implications for Productivity Growth in the US and Europe" (Bontadini, Corrado, Haskel and Jona-Lasinio)

Working paper, draft of 17 September 2025 with minor revisions of 22 October 2025.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

**Level since 29 December 2026: 5 of 6.** The census project's match rule changed that day to within 10 percent of the printed number, with no rounding condition; see the note of that date at the end of the report. 29 December 2026: level 4 to 5, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper
by the census project, that computes the central estimate for the United States from the public productivity accounts of the Bureau of Labor
Statistics. It gives 1.01 against the printed 1.00, a miss under the rule fixed before the run. Everything is in `improved/`. The repository
holds none of the authors' materials and no input data.

## Where to get the original materials

- **The paper**: https://spiral.imperial.ac.uk/entities/publication/f66549cd-0b85-4479-a44f-fbcdd99b9da5. The authors published no code for it.
  Section 2 of the report lists the places searched.
- **The short version** (AEA Papers and Proceedings 116, 2026), with its supplemental appendix and slides:
  https://www.aeaweb.org/articles?id=10.1257/pandp.20261036.
- **The productivity accounts** (public): https://www.bls.gov/productivity/tables/. Three releases are used. The addresses of the exact files, also
  in the Internet Archive, and their checksums are in `improved/inputs/SOURCES.tsv`.

## Running

Python 3.11 with openpyxl 3.1.5. From `improved/`, with the six workbooks in `inputs/` (`improved/README.md` gives the folder names):

    python3 -I test/run_test.py       # made-up accounts; needs no input
    python3 -I code/run.py            # the whole calculation
    python3 -I test/second_check.py   # a second calculation that shares no code with the first
