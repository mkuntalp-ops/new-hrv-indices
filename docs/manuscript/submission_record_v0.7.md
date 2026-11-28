# Submission record — draft v0.7 (BMJ Open)

Created 2026-11-28. Draft v0.7 is draft v0.6 (submitted version G29 `c42f65c`, record `submission_record_v0.6.md`)
reformatted for BMJ Open (Original research). No analysis, protocol, index definition or saved numerical output
changed; tables and figures come from the same saved aggregate outputs as v0.6. Requirement-by-requirement comparison:
`docs/manuscript/bmjopen_uyum_kontrolu.md`. This record states what the files are; it is not a statement that the
submission is complete (open items at the end).

## Code version

- `67da9d3` (G30, 2026-11-28, on top of `d11a461`): first BMJ Open pass (title, abstract headings, strengths and
  limitations box, ORCID, funding wording, Methods 2.10, author contributions, frozen protocols as supplementary
  files, `--separate-figures`).
- `057db6f76243e9f0763ba983571388d7e1bbb398` (`057db6f`, G31, 2026-11-28, on top of `67da9d3`): BMJ Author Hub pass — numbered Vancouver references (author lists from
  Crossref/DataCite, Harrell 1982 from PubMed), main tables placed at first citation and in-text summary tables
  turned into sentences (`build_music_manuscript.py --bmj`), supplement as a separate file, figures as vector PDF
  (`make_music_r3_figures.py --format pdf`; PNG files unchanged), MeSH keywords, English translations of the frozen
  protocols, protocol PDFs, this record. **The submission files listed below are those of this commit** (pinned in a follow-up commit that changes only this record, `HANDOFF.md`).
- Not pushed: the private repository and the public repository (still the G27 manuscript of `7e3577a`) do not hold
  G30 or G31.

## Environment

As in `submission_record_v0.6.md` (Python 3.12.13, `.venv`, `requirements-lock.txt`; pandoc 3.11; Tectonic 0.17.0
with STIXGeneral; macOS Darwin 27.2.0).

## Commands

```bash
.venv/bin/python scripts/make_music_r3_figures.py --format pdf
.venv/bin/python scripts/build_music_manuscript.py --version v0.7 --date "28 November 2026" --bmj
```

Protocol PDFs (from the frozen Markdown files, which are byte-identical to the frozen digests in `docs/frozen/`):

```bash
cd docs/manuscript/supplementary
for f in protocol_v2_pfc_frozen protocol_v3_otia_frozen protocol_v2_pfc_frozen_EN protocol_v3_otia_frozen_EN; do pandoc -f markdown+lists_without_preceding_blankline $f.md -o $f.pdf --pdf-engine=tectonic -V geometry:margin=2cm -V fontsize=10pt -V mainfont=STIXGeneral -V monofont=Menlo -V papersize=a4; done
```

Checks run on 2026-11-28 before G31: `.venv/bin/python -m pytest -q` → 96 passed; the v0.6 combined Markdown rebuilt with
the modified build script is byte-identical to the committed `music_manuscript_combined_v0.6.md`; the PNG figures are
byte-identical after `--format pdf`; all 26 references are cited in the main text, numbered in order of first citation;
the six main tables are first cited in numerical order; the figure legends contain no colour words.

## Digests of the submission files

**Main document (upload as Word)**

| File | SHA-256 |
|---|---|
| `docs/manuscript/music_manuscript_draft_v0.7.docx` | `aecf60ff55d157b1a18d990ce2e4e0444adb8cb0d38e22a37f5e681dd0607202` |

**Main document, reference copies**

| File | SHA-256 |
|---|---|
| `docs/manuscript/music_manuscript_draft_v0.7.pdf` | `8c26df11072a5b87b63ddc20d13b2f51eff61f621a74bf81972221d54f476b26` |
| `docs/manuscript/music_manuscript_combined_v0.7.md` | `a307f257d3a7503e3213d16f27c3829d2901700964db4aa235edb467c1e56909` |
| `docs/manuscript/music_manuscript_draft_v0.7.md` | `620baf8dc4e39db68a24aaf910df1e2bf36673195996a8eceb4947da9edfcff8` |

**Figures (upload as separate files)**

| File | SHA-256 |
|---|---|
| `docs/manuscript/figures/fig1_synthetic_controls.pdf` | `6886f6ffa40093d280deb9c11a00bc50f8e478c6748f8f1a1f75c4d87e5ba718` |
| `docs/manuscript/figures/fig2_delta_c_sources.pdf` | `144cde2103f7a4e859ca8721dc4b98192fc9dff98cb098c76ec1d3202f554bbd` |

**Figures, raster copies (not uploaded; BMJ does not list PNG)**

| File | SHA-256 |
|---|---|
| `docs/manuscript/figures/fig1_synthetic_controls.png` | `032d7415c466c12080603c1272879916d89edb99c33cf6c3e8dc94070b0c4c93` |
| `docs/manuscript/figures/fig2_delta_c_sources.png` | `bc59470a7dc58a5a87ecc1c6427d47818efcb913a6a2d7c56f10727eb1551b49` |

**Supplementary file 1: tables S1–S18, TRIPOD+AI checklist, Note 1 (upload as PDF)**

| File | SHA-256 |
|---|---|
| `docs/manuscript/music_manuscript_supplement_v0.7.pdf` | `49fbc643d32cd7961dc2c0a4c6f4cab5113ba5638e1b035d3249cba9f20df181` |
| `docs/manuscript/music_manuscript_supplement_v0.7.docx` | `9781bf5b151dc1e7510107538563581a4f634a2ba7cc0972bf3fa2f22cbb265a` |
| `docs/manuscript/music_manuscript_supplement_v0.7.md` | `3fbee1af6cd5c89cc3f9a19c1394e0858e935598ffe30f7a5038662b2134b4e5` |

**Supplementary files 2–3: frozen protocols (upload as PDF; the .md digests are the frozen digests)**

| File | SHA-256 |
|---|---|
| `docs/manuscript/supplementary/protocol_v2_pfc_frozen.pdf` | `c3999f8001eac3f00b23573709bc2eadeaeb013b6e52d4cc47e4c8b36e384f99` |
| `docs/manuscript/supplementary/protocol_v2_pfc_frozen.md` | `54526015b41d23b342a8f308d6351fcfa52470e7b56e9beae4f2ab1a59c777a3` |
| `docs/manuscript/supplementary/protocol_v3_otia_frozen.pdf` | `becded7d18bad2e60629f0f565b7a4ea8e57d6c2e90c344f8d47e37d7f4a2ed5` |
| `docs/manuscript/supplementary/protocol_v3_otia_frozen.md` | `a8f54b93b5c538c4bfe01c5545f6ecea38faf496705a57103676db5986554b5e` |

**Supplementary files 4–5: English translations of the protocols (upload as PDF)**

| File | SHA-256 |
|---|---|
| `docs/manuscript/supplementary/protocol_v2_pfc_frozen_EN.pdf` | `41683abe12f0c36efeacb535b818e5604ac5bcd76da1fe38dc1f1ce4dc855c1e` |
| `docs/manuscript/supplementary/protocol_v2_pfc_frozen_EN.md` | `deee2509ad14cc9c237ccc8e8794a29ec7917e892011e4a8eab46434a39ecc37` |
| `docs/manuscript/supplementary/protocol_v3_otia_frozen_EN.pdf` | `449d5ead59bc50301fa114a7f970f1f05d427f051f80efde04e058d402e1504e` |
| `docs/manuscript/supplementary/protocol_v3_otia_frozen_EN.md` | `d09057352b260f75207de39e9ce7a8ee8bc9f72909adfc6e9953198b4a359774` |

**Inputs**

| File | SHA-256 |
|---|---|
| `docs/manuscript/music_manuscript_tables.md` | `15a72f961ac63397a90381beec165c03263559c6bc202e2ff25542d281c2bf52` |
| `docs/manuscript/tripod_ai_checklist_music_v0.7.md` | `e8d98105fcfa96f2350433262b05d2969be8408811039962e89dd392e6a2ea08` |
| `scripts/build_music_manuscript.py` | `c945ba0cbd36cc18db4817a485cbde1916d148d96fb9d98be35fe1515b578210` |
| `scripts/make_music_r3_figures.py` | `7c1257f3819b643e6d8b7014040068e2e90b685f0c105f0498868bbfc7d2c7a8` |
| `scripts/make_music_manuscript_tables.py` | `f7bef2051f3ec3b338e9317eccb0e79da1349c5e50acdb1d0a50ab6b3553d324` |
| `requirements-lock.txt` | `d8d0ffe42219aa4b81ef3e306c9ff7b9ebf8bf404a29118289154167d1be6700` |
| `LICENSE` | `66a00d2b1928acdac6ed939aea9bc8e6eb70c1076485edc4829585fac888e9cd` |

## Open items before submission

- The English protocol translations must be checked by the authors against the Turkish originals (the translation
  files say so in square brackets).
- Word limit: none for BMJ Open Original research (researcher's statement, 28 November 2026; none is given in the
  saved guideline PDF or the BMJ Author Hub). Main text about 7,040 words (Introduction to Conclusions), abstract
  about 560 words, 26 references, 6 tables + 2 figures (limit 8).
- MeSH keywords verified: Prognosis, Electrocardiography, Ambulatory and Mortality with the NLM MeSH lookup service;
  Heart Failure and Heart Rate (and again Prognosis and Mortality) as MeSH headings assigned by NLM indexers to
  PMID 18675217 (Cygankiewicz 2008, reference 1), retrieved from PubMed on 28 November 2026.
- Discussion is longer than the five paragraphs BMJ Open recommends (recommendation only).
- Author and institution fields, ORCID link and keywords are entered in ScholarOne by the submitting author.
