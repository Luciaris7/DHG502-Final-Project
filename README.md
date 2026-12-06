# Remonstrance and Punishable Speech in the Qing Veritable Records

DHG502 final project by James, Tony, and Wenqian. The study asks how the court chronicle represented acceptable criticism and punishable speech under Yongzheng (1723–1735) and Qianlong (1736–1795), with six ten-year intervals within Qianlong. It examines the Chinese edition of a multilingual Qing imperial compilation using exact-string frequencies, character-window collocations, and source-linked close reading.

The report is available at [report/DHG502_Final_Report.pdf](report/DHG502_Final_Report.pdf). The main quantitative finding is the early prominence of 言路 in Qianlong and the emergence of 逆詞 from years 11–20. [CONTRIBUTORS.md](CONTRIBUTORS.md) lists the group’s documented contributions. [AI-USE.md](AI-USE.md) discloses the AI assistance.

## Reproduce the results

Use Python 3.11 or later. From the repository root, run:

```sh
python -m pip install -r requirements.txt
python src/fetch.py
python src/analyze.py
python src/evidence.py
python src/plot.py
python src/verify.py
python src/create_report.py
```

The first command installs SciPy for interval estimates, Matplotlib for figures, and python-docx for the editable report. The checked-in source manifest contains upstream URLs at an exact commit, byte sizes, and SHA-256 digests. The fetch script obtains both transcriptions or verifies copies already present in `data/raw`. The historical source texts are public-domain works. The repository uses upstream access for the full digital transcriptions and the case-archive preview. The preview is used only to locate dossiers for two selected cases. No login or archive download is needed to reproduce the corpus results.

The final command creates the editable DOCX from `report/report_text.md`, the tables, and the figures. To regenerate the PDF, install Times New Roman and Noto Serif CJK TC, then open the DOCX in Word or use `libreoffice --headless --convert-to pdf --outdir report report/DHG502_Final_Report.docx`. The supplied PDF embeds both fonts. The report text uses Times New Roman at 12 pt with double spacing. Chinese characters use a CJK typeface.

## Data and outputs

| File | Contents |
|---|---|
| `source_manifest.csv` | Raw file hashes, URLs, transcription sizes, and duplicated block positions |
| `volume_index.csv` | Parsed structural blocks with printed juan labels and source lines |
| `date_flags.csv` | Line-initial calendar headings that fail the cyclical-year check |
| `entries.csv` | Analysis entry identifiers, dating envelope, juan, source line, genre flag, and Han character counts |
| `frequencies.csv` | Occurrence counts, character denominators, rates, and exact 95% Poisson intervals by period, reign, and edict subset |
| `frequencies_entry.csv` | Distinct matching entries, entry denominators, prevalence per 100 entries, and 95% Wilson intervals |
| `collocations.csv` | Occurrence- and entry-level context counts, denominators, rates, and background-based lift for selected markers |
| `concordances.csv` | KWICs for the six focal speech vocabulary items, using the original transcription and zero-based character offsets into LF-normalized source |
| `case_evidence.csv` | Checked historical passages and accession examples, with printed juan, source lines, and dossier locators where available |
| `summary.json` | Corpus size by reign and period |

All listed tables are under `data/processed`. An entry is a transcription unit, which can reproduce or summarize more than one historical document. Entry IDs encode reign, structural block ordinal, and one-based source line. The block ordinal may differ from the printed juan number because of lost, mistyped, or repeated headers. A date envelope records the last valid full date heading available at the start of the entry. An entry can continue into a date marked only by a month or day. Use its locator to check dates at higher precision. Censored or unrepresented voices, genre mix, and editorial repetition limit interpretation.

The analysis includes 9,400 Yongzheng and 83,646 Qianlong entries. Both 10- and 20-character collocation windows are available. The all-entry and explicit-edict frequency runs use the same calendar and exact term rules. Counts of selected strings can overlap. The two-character association scores describe local concentration and carry no inference about the incidence of prosecutions.

Figure 3 indexes the two measures separately within each term. The reference decade is years 1–10 for 言路 and years 11–20 for 逆詞. The latter has zero matches in years 1–10. All entry-level figures, statistical intervals, and tables use the same dated transcription units.
