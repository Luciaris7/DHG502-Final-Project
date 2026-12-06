# AI use disclosure

**DHG502 Final Project** — *Remonstrance and Punishable Speech in the Qing Veritable Records*, by James, Tony, and Wenqian.

## Tools and roles

OpenAI ChatGPT (Codex) helped locate sources, develop and run the Python pipeline, check numerical results and passage locators, and prepare the report, tables, figures, and repository. It also assisted with source criticism, close reading of selected passages, and drafting and editing the English report. The group’s proposal and the instructor’s feedback guided the research questions and the decade-level comparison.

Wenqian’s disclosure identifies DeepSeek Harness (`deepseek-flash`) as a coding and drafting assistant during a separate revision of the data analysis. That work included entry-level aggregation and collocations, interval estimates, checks on corpus scope and yearly counts, and drafts of the revised analysis, Table 2, and Figure 3. The scripts and outputs below document the implementation shipped with the final project. The [contributor statement](CONTRIBUTORS.md) records each group member’s role.

## AI-assisted data processing

| Step | What AI assistance covered and where to check it |
|---|---|
| Acquire and verify the sources | Codex helped locate the UTF-8 transcriptions of the *Shizong shilu* and *Gaozong shilu* and build [`src/fetch.py`](src/fetch.py). The analyzed text comes from the Daizhige mirror at the commit pinned in [`source_manifest.csv`](data/processed/source_manifest.csv), which records the upstream URLs, byte counts, and SHA-256 digests. The shipped repository provides fetch instructions for the full transcriptions. |
| Build the dated corpus | Codex helped implement the volume parser, entry segmentation, dating, and filters in [`src/analyze.py`](src/analyze.py). The parser splits at recognized *juan* headings and uses valid date headings and line-initial circles as entry boundaries. It checks the sexagenary year against the era and reign year in a recognized date heading, carries forward the last valid date heading, and logs disagreements. It skips exact adjacent duplicate blocks and restricts counts to Yongzheng years 1–13 and Qianlong years 1–60. [`volume_index.csv`](data/processed/volume_index.csv), [`date_flags.csv`](data/processed/date_flags.csv), and [`entries.csv`](data/processed/entries.csv) preserve locators and dating information. |
| Normalize and count terms | Codex helped implement a limited traditional-to-simplified character mapping for searching, including 諫/谏, 謗/谤, and 訕/讪. The script counts exact strings within contiguous Han text and retains original forms in the concordance. It computes rates per 100,000 Han characters and, separately, prevalence per 100 dated entries. The exact 95% Poisson intervals are in [`frequencies.csv`](data/processed/frequencies.csv) and the 95% Wilson intervals are in [`frequencies_entry.csv`](data/processed/frequencies_entry.csv). |
| Measure collocations | The AI-assisted code collects overlapping two-character strings within 10 and 20 Han characters on each side of a target. [`collocations.csv`](data/processed/collocations.csv) reports raw context counts, counts per 100 target occurrences, and the share of target entries with at least one match. It also reports log-base-two lift for selected markers with sufficient matches. The two counting units make repetition within an entry visible. Multiple entries may still refer to the same historical case. |
| Review and present results | Codex helped generate source-linked concordances and check locators for selected case passages with [`src/evidence.py`](src/evidence.py) and [`src/verify.py`](src/verify.py). The figures and report tables are built from the processed CSVs by [`src/plot.py`](src/plot.py) and [`src/create_report.py`](src/create_report.py). Codex assisted with drafting and checking the numerical statements against those tables. |

## Verification

Codex reran the repository pipeline from the checksum-verified sources and compared the regenerated data tables and figures with the published baseline. [`src/verify.py`](src/verify.py) checked the totals, period-level denominators, reported counts, interval calculations, selected collocations, and concordance and evidence locators. The corpus contains 93,046 dated entries across the two reigns. The Yongzheng record contributes 9,400 entries (1,103,314 Han characters) and the Qianlong record contributes 83,646 (11,426,830 Han characters).

The entry-level calculation changes the interpretation of the overall 言路 comparison. Yongzheng and Qianlong have 0.91 and 0.73 occurrences per 100,000 Han characters, respectively, and 0.074 and 0.078 matching entries per 100 dated entries. The report’s argument about change rests on the timing within Qianlong. The first decade contains 43 of the 65 Qianlong entries with 言路, and years 21–30 contain 35 of the 116 entries with 逆詞. These figures describe surviving chronicle entries and the vocabulary preserved in them.

The [README](README.md#reproduce-the-results) gives the commands for reproducing the corpus tables, figures, and editable report from the verified transcriptions.
