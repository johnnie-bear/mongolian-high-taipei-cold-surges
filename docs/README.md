# Research workflow

The numbered research notes are in Traditional Chinese. Some earlier notes describe alternatives retained for comparison. The links below identify the final definitions.

| Step | Input and decision | Documentation |
|---|---|---|
| 05–06 | Official daily minima, continuous calendar differences, common November–March quantiles | [Preprocessing](stage6_methods_and_results.md) |
| 07 | Screen low temperatures and revise retreat | [Modified Rule B](stage7_supplement_methods_and_results.md) |
| 08 | Local calendar matching, inclusive days −2 through +5 | [Matching](stage8_methods_and_results.md) |
| 09 | Align 57 observations per high, estimate same-hour anomalies and resample winters | [Composites](stage9_methods_and_results.md) |
| 10 | Estimate paired cooling magnitudes and compare group means | [Cooling](stage10_methods_and_results.md) |
| 11 | Compare two binary outcomes across four track types | [Association](stage11_methods_and_results.md) |
| 12 | Analyze 42 annual counts and conditions around 115 Southward highs | [Annual statistics](stage12_methods_and_results.md) and [background model](stage12_supplement_methods_and_results.md) |

## What the offline run does

Run the commands in the [project README](../README.md) from the repository root. The development environment used Python 3.9.6. The package versions are pinned in requirements.txt. Winter bootstrap calculations use 10,000 draws with seed 42. The scripts rely on assertions. Keep optimization off.

The runner starts with the station daily, hourly and six-hourly series, the high catalog, precomputed track duration and Stage 6 time alignment. It creates a fresh reproduction/ directory and refuses to overwrite an existing one. Rename a previous run before starting another. It compares CSV values with absolute tolerance 1e-9 and relative tolerance 1e-8, with exact checks for text. Plot metadata and font metrics can differ between systems.

Archived stage checksums cover the files from the original run. Validators 11g, 12h and 12m expect the original byte sequences, including PDF metadata. Run them only in a disposable copy of the archived tree, since 11g also writes a summary table. These checks are separate from the numeric comparison of regenerated results.

## What requires additional inputs

The offline run skips the raw-data import and validators 06b, 08c and 10f. Script 01 and track duration script 08 need the original high case files and index in data/raw/mongolian_high/. The upstream ERA5 event selection is outside this repository. Scripts 02 through 04 document acquisition and preprocessing of CODiS monthly reports. The optional browser workflow requires Chrome, Playwright and access to the public service. Check current service conditions before using it. Original monthly reports and browser logs are excluded. See the [station quality report](../results/stage5_supplement_quality.md).

## Supplement

The [PDF](../supplement/Supplementary_Material.pdf) and [editable Word document](../supplement/Supplementary_Material.docx) preserve the original report. The [index CSV](../supplement/Figure_Index.csv) contains one record per published figure. Paths in its source columns start at the repository root. The Chinese guide uses relative image links.

To regenerate the editable document from archived tables and figure images, use a separate Python 3.12 environment with the packages in supplement/requirements.txt. The default author is Chun-Yu Chang. To override it, set AUTHOR. Run python supplement/scripts/build.py from the repository root. This creates supplement/Rebuilt.docx and refuses to overwrite it. Update the three Word directories after editing or changing fonts. Export the reviewed document to PDF if needed. The cached page numbers refer to the supplied 95-page PDF.
