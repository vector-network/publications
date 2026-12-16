# The Timing of Drug Shortage Reporting in Canada

Vector Research · VR-2026-001 · 16 December 2026 · [Version 1.0.1](https://github.com/vector-network/publications/releases/tag/canada-drug-shortage-reporting-v1.0.1)

[Interactive report](https://vectorai.au/research/canada-drug-shortage-reporting/) · [Policy brief](https://vectorai.au/research/canada-drug-shortage-reporting/Policy-brief.pdf) · [Full report](https://vectorai.au/research/canada-drug-shortage-reporting/Canada-report.pdf) · [Technical appendix](https://vectorai.au/research/canada-drug-shortage-reporting/Technical-appendix.pdf)

[Download just this project](https://github.com/vector-network/publications/releases/download/canada-drug-shortage-reporting-v1.0.1/canada-report.zip) · [Calculation files only](https://github.com/vector-network/publications/releases/download/canada-drug-shortage-reporting-v1.0.1/checks.zip)

## What we found

In 17,284 of 23,376 Canadian drug shortage reports (73.9%), the creation date fell within seven days of the recorded start, including the start date itself. We chose that window after examining the distribution. It is a descriptive measure, not a legal deadline.

| Creation relative to recorded onset | Reports | Share |
|---|---:|---:|
| Before | 4,243 | 18.2% |
| Same day | 6,227 | 26.6% |
| After | 12,906 | 55.2% |

The median was one day after recorded onset. The mean was 4.7 days before it. Intervals ranged from 2,121 days before to 2,192 days after. Long intervals in both directions make the choice of summary important.

## What the dates mean

We used [Health Product Shortages Canada](https://healthproductshortages.ca/search?perform=0) data extracted on 15 December 2026. Of 25,217 records remaining after the date and status screens, 1,841 lacked an actual start date. We subtracted the recorded start date from the creation date in UTC. The first and last years are partial.

A report can start as an anticipated shortage. The dates in a later export can reflect updates. The dates cannot establish when a pharmacy first heard, whether a reporting obligation was met or whether patients went without treatment. See [Health Canada’s guidance](https://www.canada.ca/en/public-health/services/publications/drugs-health-products/reporting-drug-shortages-discontinuations.html) for the distinction between anticipation and awareness.

Our first date check matched 46 of 50 records, below the required 48. We corrected the time-zone convention and matched 50 of 50 in a separate sample. The second result does not erase the first.

Vector Research used AI to prepare the data, analyse the records, check the calculations and write this report. The work has not undergone independent human review or peer review.

## Check the arithmetic

Extract either ZIP and run `python analysis/check_aggregates.py` from the extracted folder with Python 3.11 or later. The script needs no packages or internet connection. It reads [annual counts](analysis/annual-counts.csv) and [timing bands](analysis/timing-bands.csv). The annual partial-year flag is 1 for 2017 and 2026.

To check the seven-day result by hand, add 949 reports one to seven days before onset, 6,227 on that date and 10,108 one to seven days afterwards. Divide by 23,376.

These checks reconcile published aggregates. They cannot independently verify record selection, the mean, duration or overlap. The historical exports, record histories and free text are excluded.

## Citation and corrections

If you reference these findings, please credit Vector Research and link to the [original study](https://vectorai.au/research/canada-drug-shortage-reporting/).

Vector Research (16 December 2026). The Timing of Drug Shortage Reporting in Canada. VR-2026-001, version 1.0.1. https://vectorai.au/research/canada-drug-shortage-reporting/

For corrections, email hello@vectorai.au with the version, page and supporting evidence. Omit personal, clinical and confidential information. See [version history](CHANGELOG.md).
