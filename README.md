# Mongolian High tracks, cooling and cold surges in Taipei

**Chun-Yu Chang**

**Do more southward-moving highs mean more cold surges in Taipei?** In 42 winters from 1979/80 through 2020/21, the mean number of Southward highs per winter rose from 2.09 to 3.53 between the two study periods. Independent cold surge onsets fell from 5.04 to 3.32 per winter. The two counts showed little linear association from winter to winter (r = −0.180, p = 0.255).

[Read the 95-page supplement](supplement/Supplementary_Material.pdf) · [Explore 60 figures](supplement/Figure_Index.md) · [逐圖中文解讀](supplement/All_Figures_Interpretation_zh.md) · [Data dictionary](data/README.md) · [Methods and reproduction](docs/README.md)

## How the temperature changed

We aligned Taipei observations with 269 regional pressure-system peaks at six-hour intervals. The Southward group reached a mean anomaly of −3.48°C at +30 hours. The Omission group, which includes southbound tracks ending west of 110°E, reached −3.07°C at +36 hours.

![Figure S20. Temperature anomalies for each track group with pointwise 95% winter bootstrap intervals](supplement/figures/S20.png)

## How often cooling coincided with a new cold surge

A decrease in mean observed temperature qualified as cooling. A new surge required a separate daily minimum temperature criterion and an onset within two days before to five days after the local peak date. Trigger and retreat rules follow the [modified definition](docs/stage7_supplement_methods_and_results.md).

| Track group | Highs | Highs with cooling | Highs with a new surge onset |
| --- | ---: | ---: | ---: |
| Southward | 115 | 101 (87.83%) | 48 (41.74%) |
| Eastward | 27 | 15 (55.56%) | 10 (37.04%) |
| Stationary | 83 | 47 (56.63%) | 36 (43.37%) |
| Omission | 44 | 37 (84.09%) | 17 (38.64%) |
| Total | 269 | 200 | 111 |

[Track group and cooling](results/stage11_chi_square.csv) were associated (Cramér’s V = 0.344, Holm-adjusted p < 0.001). Evidence for an association with new surge onset was weak (V = 0.043, adjusted p = 0.9216). Shared dates and overlapping windows limit the independence of these observations.

## Changes between 1979–2001 and 2002–2020

Winter years refer to December of the starting year. Early and late periods contain 23 and 19 winters. All 179 independent December–February onsets count toward winter totals, including those without a matching high. These comparisons describe associations at a single station. They do not identify the cause of changes in cold surge frequency.

![Figure S45. Period means and contrasts for four winter counts](supplement/figures/S45.png)

[Winter counts](data/processed/annual_winter_statistics.csv) · [Period comparisons](results/stage12_welch_ttest.csv) · [Background temperature model](results/stage12s_logistic_regression.csv)

## Reproduce the analysis

From a fresh checkout with Python 3.9, run the following commands in the repository root on macOS or Linux.

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify.py
.venv/bin/python reproduce.py
~~~

The first script checks the archived files. The second starts from processed observations and track data, decompresses the hourly series, rebuilds the analyses in a new reproduction directory and compares eight statistical tables with the reference outputs. The run requires no download after installing dependencies. See the [workflow guide](docs/README.md) for scope, raw inputs and limitations.

## Sources and reuse

Station observations come from Taiwan’s Central Weather Administration [CODiS](https://codis.cwa.gov.tw/StationData). Track classification follows [Chang and Ko (2026)](https://doi.org/10.53106/025400022026115401002). Cold surge criteria adapt [Lu and Lee (2009)](https://mopl.as.ntu.edu.tw/web/ASJ/37/37-1-1.pdf). See [source and rights notes](NOTICE.md) for attribution and limitations.
