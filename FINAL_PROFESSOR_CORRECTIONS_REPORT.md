# Final Professor Corrections Report

**Project:** *Advanced Engineering Mathematics, 10th Edition (Erwin Kreyszig)* — Quarto Book Digitization  
**Root:** `C:\Users\sanje\Music\advanced-engineering-mathematics-project\`  
**Git Status:** All changes kept local (**not** committed or pushed to GitHub).

---

## Summary Table of Professor Suggestions

| # | Professor's Suggestion | Status | Scope / Verification Evidence |
|---|---|---|---|
| 1 | Chapter & section numbering missing | **FIXED** | Removed `.header-section-number { display: none; }` and `#title-block-header:not(:has(.subtitle)) { display: none; }` in `styles.css`; removed duplicate YAML `title:` headers in `ch1.qmd`–`ch25.qmd`; fixed `partE.qmd` shift and `ch19`/`ch20` subsection levels; marked Problem Sets, Reviews, Summaries, `Sec. 4.0`, and `index.qmd` ref headings `{.unnumbered}`. Verified all 25 HTML chapters (`1 First-Order ODEs` through `25 Mathematical Statistics`). |
| 2 | Hardcoded figure numbers in captions | **FIXED** | Stripped 510 hardcoded `Fig. N:` / `Fig. N.` / `Fig. 21-NN:` prefixes across `ch1.qmd`–`ch25.qmd`, preserved all `{#fig-...}` IDs, and removed post-render stripping hooks from `_quarto.yml`. Verified `bad_caps=[]` across all 25 HTML chapters. |
| 3 | Hardcoded example numbers (per-section reset) | **FIXED** | Created `filters/example-numbering.lua`, registered in `_quarto.yml`, stripped 531 hardcoded numbers from `### EXAMPLE` headings. Verified per-section reset (`EXAMPLE 1:`, `EXAMPLE 2:`, ...) and TOC visibility in rendered HTML. |
| 4 | Embedded image captions (`Figs 4.1–4.5`, `Fig. 26.11` / `25.11`) | **VERIFIED — NO CHANGE NEEDED** | Visual inspection of `fig-4-78.png`–`fig-4-82.png` and `fig-25-536.png` against `whole_book.pdf` confirmed they contain essential diagram, axis, curve, and `(a)`/`(b)` subfigure labels—not duplicated main captions. Left uncropped. |
| 5 | Shorter cross-reference labels (`Eq.`, `Fig.`, `Sec.`, `Ch.`, `Table`) | **FIXED** | Configured `crossref:` and `language:` prefixes in `_quarto.yml`. Verified in rendered HTML (`Eq.`, `Fig.`, `Sec.`, `Ch.`, `Table`). |
| 6 | Right-side TOC showing only chapter name | **FIXED** | Configured `toc: true`, `toc-depth: 3`, `toc-expand: 2` in `_quarto.yml` and restored `.header-section-number` visibility. Verified `nav#TOC` displays numbered sections and subsections (`20`–`116` entries per chapter). |
| 7 | Table numbering & referencing (`Table 1.1`, remaining Ch 6, 19, 21, 24, 25) | **FIXED** (with documented exclusions) | Added `{#tbl-4-1}`, `{#tbl-4-2}`, `{#tbl-23-4}`, `{#tbl-23-5}`, `{#tbl-23-7}`; converted **28** plain-text `Table X.Y` references (`ch1`, `ch2`, `ch4`, `ch23`, `ch25`). Verified against `whole_book.pdf` that all numbered textbook tables in Ch 6 (`1/1`), Ch 21 (`13/13`), Ch 24 (`1/1`), and Ch 25 (`13/13`) already have `{#tbl-...}` IDs; small inline calculation tables intentionally remain uncaptioned. |
| 8 | Long equations overflowing margins (`Eq. 26.1`, `26.2`, `26.75` + book-wide) | **FIXED** | Split `#eq-sample-mean` (`25.1`), `#eq-sample-variance` (`25.2`), determinant chain + `#eq-regression-slope-cramer` (`25.75`, also fixed `\sum x_i` -> `\sum x_j`), `ch19.qmd:588`, and **168** additional >160-char display equations with `aligned`, plus `mjx-container[display="true"]` horizontal-scroll CSS. |
| 9 | Mathematical input errors (Ch 15, 23, 24 & book-wide) | **FIXED** | Repaired 55 control-char / backslash corruptions (`\x08`, `\x07`, literal `<TAB>`, `\r` newline in `\right)^k`, single trailing `\` in `cases`/`bmatrix`) across `ch12`, `ch15`, `ch23`, `ch24`, `ch25`. Re-scan confirmed `0` remaining corruptions across all 25 chapters. |
| 10 | Parts A–G organization & landing pages | **FIXED** | Created `partA.qmd`–`partD.qmd`, `partF.qmd`, `partG.qmd` alongside `partE.qmd` in `_quarto.yml`; removed embedded Part F/G headings from `ch22`, `ch24`, `ch25`; redesigned all 7 Part landing pages using `partA.png`–`partG.png`, clickable chapter lists, and PDF intro text. Verified `partA.html`–`partG.html` (`figcaps=0`, valid links, Ch `1`–`25` preserved). |
| 11 | Numerical-methods algorithms & Problem Sets (Ch 20 & Ch 21) | **FIXED** | Styled `.algorithm-box` for `#tbl-gauss-algorithm`, `#tbl-gauss-seidel-iteration`, `#tbl-improved-euler-heun`, `#tbl-classical-runge-kutta`; removed duplicate broken ```` ```{.algorithm} ```` block and fixed title in `ch21.qmd`; fixed `ch20.qmd:163` (`$b_j$ is denoted by $a_{j, n+1}$`) and Step `1.` alignment; fixed 103 collapsed Problem Set list items across 16 chapters (`0` remaining). |
| 12 | Remaining plain-text references (`Sec. X.Y`, `Fig. N`, `Table X.Y`, `Ref. [A*]`) | **FIXED** / **UNRESOLVED** (Appendices) | Converted **28** `Table X.Y`, **71** verified `Sec. X.Y` (18 + 53 in final pass), and **26** verified `Fig. N` (16 + 10 in final pass) references to `@tbl-...` / `@sec-...` / `@fig-...`. Remaining Appendix (`Table A1`–`A9`, `Ref. [A*]`), external (`Table 9.5`), inline-math (`ch1:1769`), and unmapped Ch 18 `Fig. 404`–`430` references remain plain text and are documented below. |

---

## Remaining Unresolved Items (Out of Scope / No Target in Digitized Book)

1. **Undigitized Appendices 1–5 (`Table A1`–`A9`, `Ref. [A*]`, `App. 3`):** Appendices 1–5 are not included in `_quarto.yml`; references to them (`ch5`, `ch11`, `ch12`, `ch21`, `ch24`, `ch25`) remain plain text.
2. **External / Non-existent Targets:** `Table 9.5` in `ch12.qmd:2104` (refers to external `[GenRef1]`), `Sec. 5.7` in `ch20.qmd:1717` (no Sec. 5.7 exists in `ch5.qmd`), and `Fig. 553` in `ch5.qmd:790` (textbook/OCR number mismatch).
3. **Unnumbered / Algorithm Labels:** `Table 19.1`, `Table 19.4` (`ch19.qmd`), `Table 23.1`–`23.3`, `Table 23.6` (`ch23.qmd`) are algorithmic procedures rather than numbered data tables; `Sec. 4.0` (`ch4.qmd`) is intentionally `.unnumbered` (using Markdown link `[Sec. 4.0](#sec-4-0)` where converted).
4. **Ch 18 Plain-Text `Fig. 404`–`430` & `ch1.qmd:1769`:** `ch18.qmd` uses `fig-18-01`..`fig-18-30` IDs without sequential textbook numbers, and `ch1.qmd:1769` `\text{(Sec. 1.4)}` sits inside display math `$$` where Quarto does not expand `@refs`.
5. **Pre-existing Unlinked Image Files on Disk:** `14` PNGs (`images/chapter18/4.png`–`16.png` and `images/chapter19/fig-19-430.png`) pre-existed on disk without references in `.qmd`.

---

## Final Validation Results

- **`quarto render`:** All **33** `.qmd` files (`index.qmd`, `partA.qmd`–`partG.qmd`, `chapters/ch1.qmd`–`ch25.qmd`) rendered cleanly with **0** warnings (`Output created: _book\index.html`).
- **`python verify_xrefs.py`:**
  - `Total unique target IDs: 3145` (all **2,956** baseline IDs preserved, `0` missing, `0` duplicates).
  - `Total @cross-references: 6428`, `Unresolved @refs: 0`, `@refs inside display math ($$): 0`.
  - `HTML files checked: 27`, `Total quarto-xref hyperlinks: 6281`, `quarto-unresolved-ref spans: 0`, `Raw @ref strings in HTML: 0`, `Broken quarto-xref destinations: 0`.
  - `ALL QMD AND HTML CROSS-REFERENCE CHECKS PASSED!`
- **`python verify_images.py`:** `VALIDATION PASSED: 0 broken or suspicious image references!` (`623` image references across `ch1`–`ch25`).
- **HTML Inspection (`verify_parts_html.py` & `final_deep_verify.py`):**
  - All 25 chapters (`_book/chapters/ch1.html`–`ch25.html`) display **1** visible `<h1>` chapter number & title, exact section numbering, automatic `Fig. X.Y:` captions (`bad_caps=[]`), per-section `EXAMPLE` numbering, and populated right-side TOC (`nav#TOC`).
  - All 7 Part pages (`_book/partA.html`–`partG.html`) display `.part-hero` banners with `partA.png`–`partG.png`, valid chapter links, and PDF intro text (`figcaps=0`).
