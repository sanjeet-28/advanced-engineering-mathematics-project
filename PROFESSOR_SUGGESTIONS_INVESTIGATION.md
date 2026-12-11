# Comprehensive Investigation of Professor Arihant Bhandari's Suggestions

**Project:** *Advanced Engineering Mathematics, 10th Edition (Erwin Kreyszig)* — Quarto Book Digitization  
**Root:** `C:\Users\sanje\Music\advanced-engineering-mathematics-project\`  
**Scope:** Investigation and technical reporting **only**. No `.qmd`, `_quarto.yml`, `styles.css`, image, or cross-reference ID files were modified.

---

## 1. Executive Summary

All 11 areas raised by Prof. Arihant Bhandari were investigated against `chapters/ch1.qmd`–`ch25.qmd`, `_quarto.yml`, `styles.css`, `strip_fig_prefixes.py`, `strip-fig-prefix.html`, `images/`, `_book/chapters/*.html`, and `book pdfs/whole_book.pdf` (1,283 pages).

Key root causes uncovered:

1. **Missing chapter & section numbers (CSS suppression):** `styles.css` (lines 2–4) sets `.header-section-number { display: none; }`, hiding all Quarto-generated chapter and section numbers across headings and the right-side TOC.
2. **"Chapter 26" & +1 chapter-number shift (`partE.qmd`):** `_quarto.yml` lists `partE.qmd` as a chapter entry between `chapters/ch18.qmd` and `chapters/ch19.qmd` instead of using Quarto `part:` grouping. As a result, `partE.html` consumes **Chapter 19**, shifting `ch19.qmd`–`ch25.qmd` to **Chapters 20–26** (`ch25.html` renders as **`26 Mathematical Statistics`**, with equations tagged **`27.1`–`27.91`** and figures numbered **`26.x`**).
3. **Right-side TOC showing only chapter name:** Every chapter `.qmd` begins with a level-1 `#` heading (`# First-Order ODEs`), placing a single top-level `<li>` in `<nav id="TOC">` while all `##` sections sit inside `<ul class="collapse">`. Combined with `.header-section-number { display: none; }` and default `toc-expand`, the right-side TOC appears as just the unnumbered chapter title until scrolled.
4. **Hardcoded figure & example numbers + post-render stripping:** Almost all figure captions hardcode textbook `Fig. N:` / `Fig. N.` / `Fig. 21-NN:` prefixes. Two post-render scripts (`strip_fig_prefixes.py` and `strip-fig-prefix.html`) strip Quarto's `Figure X.Y:` prefix from `<figcaption>` so the textbook number remains visible. Examples use manual `### EXAMPLE N` or `**EXAMPLE N**` headings; Quarto has no built-in auto-numbering for `EXAMPLE` headings without custom filters or theorem-like divs.
5. **Embedded image captions (`Fig. 4.1–4.5`, `Fig. 26.11`):** Visual inspection confirms `fig-4-78.png`–`fig-4-82.png` and `fig-25-536.png` do **not** contain duplicated `Fig. N` main captions—they contain essential diagram labels, axis labels, and subfigure labels `(a)`/`(b)` and **must not be cropped**.
6. **Table numbering & referencing:** Several chapters (`ch4`, `ch7`, `ch8`, `ch11`, `ch12`, `ch13`, `ch23`) contain Markdown tables without `{#tbl-...}` IDs, and many prose references (`Table 1.1`, `Table 2.1`, `Table 4.1`, `Table 23.1`, `Table 25.1`) remain plain text rather than `@tbl-...`.
7. **Long equations (`Eq 26.1`, `Eq 26.2`, `Eq 26.75` and book-wide):** `ch25.qmd` (`#eq-sample-mean`, `#eq-sample-variance`, `#eq-regression-slope-cramer`) and dozens of long single-line display equations across the book lack `aligned`/`split`/`multline` line breaks. In `#eq-regression-slope-cramer` (`ch25.qmd:1274`), there is also a subscript typo (`\sum x_i` instead of `\sum x_j`).
8. **Mathematical input errors in Ch 15, 23, 24:** Confirmed Python string-escape corruption (`\x08` eating `\b` in `\beta`, `\binom`, `\begin`, `\blacksquare`; `\x07` eating `\a` in `\arcsin`; literal `\t` eating `\t` in `\text`, `\to`, `\tilde`; newline eating `\r` in `\right)^2` in Ch 24).
9. **Chapter 21 (and Ch 20 rendered as 21) algorithms & problem sets:** `ch21.qmd:101-148` (`#tbl-improved-euler-heun`) contains a fenced ```` ```{.algorithm} ```` block with broken `\&=` AND a duplicated copy of the algorithm right below it, mislabeled `ALGORITHM EULER` instead of Improved Euler/Heun. Several problem sets in `ch21.qmd` have collapsed numbered lists (missing blank lines before `1.`, `5.`, `11.`, `20.`, etc.) and all 22 figures use `Fig. 21-01`..`Fig. 21-22` captions.

---

## 2. Current Project Structure and Quarto Configuration

### Relevant Configuration Files

- **`_quarto.yml`** (43 lines):
  - `project.type: book` with `post-render: [python strip_fig_prefixes.py]`.
  - `book.chapters`: Flat list of 27 entries: `index.qmd`, `chapters/ch1.qmd`..`chapters/ch18.qmd`, `partE.qmd`, `chapters/ch19.qmd`..`chapters/ch25.qmd`. **No `part:` keys are configured.**
  - `format.html`: `theme: cosmo`, `css: styles.css`, `include-after-body: strip-fig-prefix.html`. **No `toc-depth`, `toc-expand`, `number-depth`, or `crossref:` label overrides (`eq-prefix`, `fig-prefix`, `sec-prefix`, `ch-prefix`) are configured.**
- **`styles.css`** (14 lines):
  - `.header-section-number { display: none; }` — hides all chapter & section numbers globally.
  - `#quarto-sidebar .sidebar-item:has(a[href$="index.html"]) { display: none; }` — hides `index.html` from the left sidebar.
  - `#title-block-header:not(:has(.subtitle)) { display: none; }` — hides the YAML title block on chapter pages so only the `# ...` H1 displays.
- **`strip_fig_prefixes.py`** & **`strip-fig-prefix.html`**:
  - Both strip Quarto's `Figure X.Y:` prefix from `<figcaption class="quarto-float-caption">` at build time and DOM load time so that hardcoded `Fig. N:` captions in `.qmd` files do not display double prefixes (`Figure 1.1: Fig. 1: ...`).

---

## 3. Chapter-Numbering Audit

| Aspect | Current State | Expected State (vs. `whole_book.pdf`) |
|---|---|---|
| Chapters 1–18 (`ch1.qmd`–`ch18.qmd`) | Quarto assigns chapters `1`–`18` internally (visible in `Equation X.Y` / `Figure X.Y`), **hidden visually on headings** by `.header-section-number { display: none; }` in `styles.css`. | Chapters `1`–`18` visible on chapter headings and sidebar/TOC. |
| `partE.qmd` | Listed under `chapters:` in `_quarto.yml:28`; renders as **`19 Part E: Numeric Analysis`** (`_book/partE.html`). | Should be a Quarto `part:` wrapper (unnumbered Part divider), not Chapter 19. |
| Chapters 19–25 (`ch19.qmd`–`ch25.qmd`) | Shifted by **+1**: rendered as **Chapters 20–26** (`ch19` -> `20`, `ch20` -> `21`, `ch21` -> `22`, `ch22` -> `23`, `ch23` -> `24`, `ch24` -> `25`, `ch25` -> `26`). | Must render as **Chapters 19–25** matching `whole_book.pdf`. |
| `ch25.qmd` equation tag offset | `H1` is `26 Mathematical Statistics`, while `#eq-sample-mean` renders `\tag{27.1}` in `_book/chapters/ch25.html` (27th file in `_quarto.yml` including `index.qmd`). | Removing `partE.qmd` from `chapters:` and fixing `ch24.qmd`/`ch25.qmd` H1 Part headings restores Chapter 25 and `(25.x)` / `(26.x)` consistency. |
| `ch22.qmd`, `ch24.qmd`, `ch25.qmd` | Contain embedded Part headings (`ch22.qmd:5` `### PART F: Optimization, Graphs`; `ch24.qmd:5` `# PART G: Probability, Statistics`; `ch25.qmd:5` `# PART G: Probability, Statistics (Continued)`). `ch22.html` TOC shows `23.0.1 PART F: Optimization, Graphs`. | Part intros belong in dedicated Part files via `_quarto.yml` `part:`, not inside chapter files. |

**Recommended Fix:**
1. Remove `.header-section-number { display: none; }` from `styles.css`.
2. Restructure `_quarto.yml` using `part:` entries (see Section 13) so `partE.qmd` and new `partA.qmd`–`partD.qmd`, `partF.qmd`, `partG.qmd` do not consume chapter numbers.
3. Remove `# PART G...` / `### PART F...` headings from `ch22.qmd`, `ch24.qmd`, and `ch25.qmd` (moving Part intro prose into Part files).

---

## 4. Section-Numbering Audit

- **Mechanism:** Section headings (`##`, `###`) rely on Quarto's automatic `number-sections: true` (default for `book`). None of `ch1`–`ch25` manually hardcode `1.1`, `1.2`, etc. in `##` headings.
- **Root Cause of "Missing" Numbers:** `styles.css:2-4` hides `.header-section-number` globally, making every `##` and `###` appear unnumbered in HTML.
- **Additional Anomalies:**
  - `chapters/ch22.qmd:5` (`### PART F: Optimization, Graphs`) renders as `23.0.1` because an `h3` precedes `h2`.
  - Unnumbered markers: Problem Sets (`## Problem Set X.Y` in `ch1`–`ch11`, `## PROBLEM SET X.Y` in `ch12`–`ch18`, `### Problem Set` in `ch19`–`ch21`) and `Review Questions` / `Summary` are included in automatic section numbering (e.g., `12.8 Problem Set 11.4` in `ch11.html`), which shifts subsequent section numbers relative to Kreyszig's `11.1`, `11.2`, ... numbering (e.g., textbook Sec. 11.5 becomes `12.9`).
  - **Inconsistent `###` vs `##` in `ch20.qmd`:** Lines 740, 1379, 1776, 1806, 1814, 1822, 1835, 1908, 1948, 1956 use `##` for subsections (`## Stability of the Cholesky Factorization`, `## Eigenvalues`, `## Similar Matrices`, etc.) instead of `###`, inflating top-level section counts in Ch 20.
  - **Plain-text `Sec. X.Y` references:** Many prose references still say `Sec. X.Y` instead of `@sec-...` (e.g., `ch1.qmd`: 3, `ch2.qmd`: 16, `ch4.qmd`: 15, `ch24.qmd`: 1).

**Recommended Fix:**
- Re-enable `.header-section-number` in `styles.css`.
- Decide whether Problem Sets / Review Questions / Summary should carry `{.unnumbered}` so that numbered `##` sections match Kreyszig's `X.1, X.2, ...` numbering (see Section 17, Question 1).
- Demote the mis-leveled `##` subsection headings in `ch20.qmd` to `###`.

---

## 5. Figure-Caption and Figure-Numbering Audit

### Current Implementation Across `ch1`–`ch25`

- **Every chapter** embeds hardcoded textbook figure numbers inside the image alt-text/caption, using **4 inconsistent formats**:
  1. `![Fig. 1. ...]` (`Fig. N.` — e.g., `ch2`, `ch3`, `ch12`, `ch25`)
  2. `![Fig. 78: ...]` (`Fig. N:` — e.g., `ch4`, `ch11`)
  3. `![Fig. 21-01: ...]` (`Fig. 21-NN:` — `ch21` only, all 22 figures!)
  4. `![Figure ...]` or unprefixed descriptions (occasional figures)
- **Workaround in place:** `strip_fig_prefixes.py` + `strip-fig-prefix.html` strip Quarto's generated `Figure X.Y:` prefix so the user only sees the hardcoded `Fig. N:` / `Fig. 21-01:` text.
- **Dependency on current implementation:**
  - All `@fig-...` cross-references in `.qmd` files render via Quarto as `Figure X.Y` (hyperlink text), **NOT** `Fig. N`! This creates a **mismatch** whenever the caption displays `Fig. 278` (textbook sequential number) while the prose link says `Figure 12.15` (Quarto chapter-relative number).
  - Unlinked figure references in prose: `ch1` (3), `ch2` (22), `ch4` (4), `ch5` (1), and others still contain plain-text `Fig. N`.
  - Unlinked image on disk: `images/chapter19/fig-19-430.png` is not referenced in `ch19.qmd` (and `images/chapter18/4.png`–`16.png` are unlinked on disk).

### Safest Recommended Approach
- **Keep all existing `{#fig-...}` IDs unchanged** (zero broken cross-references).
- **Remove the hardcoded `Fig. N:` / `Fig. N.` / `Fig. 21-NN:` prefixes from `![...]` captions** and remove `strip_fig_prefixes.py` / `strip-fig-prefix.html`, letting Quarto generate consistent `Fig. X.Y:` captions (matching `@fig-...` links `Fig. X.Y`).
- If preserving the textbook's sequential `Fig. 1`–`Fig. 555` numbers is desired alongside `Fig. X.Y`, place `(Textbook Fig. N)` at the end of the caption rather than fighting Quarto's caption prefix with post-render stripping.

---

## 6. Example-Numbering Audit

- **Current state:** All examples across `ch1`–`ch25` are manually numbered:
  - `### EXAMPLE 1 Title` (e.g., `ch11`, `ch12`)
  - `### EXAMPLE 1: Title` (e.g., `ch21`)
  - `### Title {#exm-...}` (e.g., `ch20`, where `EXAMPLE N` was omitted from the heading text!)
  - `**EXAMPLE 1.**` inline bold (various chapters)
- **Reset behavior:** In Kreyszig, example numbering **resets per section** (`Sec. 11.1` has `EXAMPLE 1`, `EXAMPLE 2`; `Sec. 11.2` resets to `EXAMPLE 1`).
- **Missing/omitted prefixes:** Several examples omit `EXAMPLE N` from the heading (e.g., `ch20.qmd` `#exm-doolittle`, `#exm-cholesky`, `#exm-gauss-seidel`, `#exm-power-method`).
- **Feasibility of auto-numbering in Quarto:**
  - Quarto's built-in `::: {#exm-...}` theorem environment numbers examples as **chapter-relative (`Example 11.1`, `11.2`, ...)**, **not** section-relative (`1, 2, ...` resetting each section).
  - Converting `### EXAMPLE N` headings to `::: {#exm-...}` would also remove them from the section heading hierarchy (`nav#TOC`) and requires updating any `@exm-...` / plain-text `Example 1` references.
- **Recommended approach:** Keep examples as `### EXAMPLE N Title {.unnumbered}` (or `### EXAMPLE N: Title` with consistent styling) rather than `::: {#exm-...}`, and restore missing `EXAMPLE N` prefixes (such as in `ch20.qmd`) by verifying against `whole_book.pdf`.

---

## 7. Embedded Image-Caption Audit

Inspected the professor's cited figures in `images/` and `book pdfs/whole_book.pdf`:

| Rendered Ref | QMD Location | Image Filename | PDF Page | Content Inside Image | Duplicated Main Caption? | Cropping Needed? |
|---|---|---|---|---|---|---|
| `Figure 4.1` | `ch4.qmd:248` (`#fig-4-78`) | `images/chapter4/fig-4-78.png` | p. 156–157 | Tank diagram (`T1`, `T2`, `2 gal/min`, `System of tanks`) + `y(t)` plot | **No** (diagram labels only) | **No — keep untouched** |
| `Figure 4.2` | `ch4.qmd:336` (`#fig-4-79`) | `images/chapter4/fig-4-79.png` | p. 158 | Circuit schematic (`Switch`, `L = 1 henry`, `C = 0.25 farad`, `R1`, `R2`) | **No** (circuit labels only) | **No — keep untouched** |
| `Figure 4.3` | `ch4.qmd:419` (`#fig-4-80`) | `images/chapter4/fig-4-80.png` | p. 160 | Two plots with `(a) Currents I_1...` and `(b) Trajectory...` subcaptions | **No** (subfigure `(a)`/`(b)` labels; main caption is in QMD) | **No — keep untouched** |
| `Figure 4.4` | `ch4.qmd:516` (`#fig-4-81`) | `images/chapter4/fig-4-81.png` | p. 162 | Spring-mass diagram (`System in static equilibrium`, `System in motion`) | **No** (diagram labels only) | **No — keep untouched** |
| `Figure 4.5` | `ch4.qmd:733` (`#fig-4-82`) | `images/chapter4/fig-4-82.png` | p. 168–169 | Phase portrait trajectories (`y1`, `y2`, `y^(1)(t)`, `y^(2)(t)`) | **No** (axis/curve labels only) | **No — keep untouched** |
| `Figure 26.11` | `ch25.qmd:621` (`#fig-25-11`) | `images/chapter25/fig-25-536.png` | p. 1109 | OC curves (`\beta(\mu)`, `\mu_0`, `n = 10`, `n = 100`) | **No** (axis/curve labels only) | **No — keep untouched** |

**Finding:** None of `Figures 4.1–4.5` or `Figure 26.11` contain a printed `Fig. N` main caption inside the PNG; their internal text consists of essential diagram, axis, curve, and `(a)`/`(b)` subfigure labels. Cropping them would remove required mathematical/physical labels.

---

## 8. Short-Label Configuration Audit

- **Current state:** `_quarto.yml` defines **no** `crossref:` label overrides. Quarto therefore renders default full English labels: `Equation`, `Figure`, `Section`, `Chapter`, `Table`.
- **Global Quarto solution:** In `_quarto.yml` under `crossref:`, Quarto natively supports global prefix overrides:
  ```yaml
  crossref:
    eq-prefix: Eq.
    fig-prefix: Fig.
    sec-prefix: Sec.
    ch-prefix: Ch.
    tbl-prefix: Table
    fig-title: Fig.
    tbl-title: Table
  ```
- **Impact on cross-references:** Zero impact on `#eq-`, `#fig-`, `#sec-`, `#tbl-` target IDs or `verify_xrefs.py`; only the rendered link text changes globally (`Equation 12.57` -> `Eq. 12.57`, `Figure 4.1` -> `Fig. 4.1`, `Section 11.2` -> `Sec. 11.2`).
- **Remaining manual inconsistencies:** Plain-text references in `.qmd` files (`Sec. X.Y`, `Fig. N`, `Table X.Y`) are not managed by Quarto `crossref:` until converted to `@sec-...`, `@fig-...`, `@tbl-...`.

---

## 9. Right-Side TOC Investigation

- **Current `_quarto.yml`:** `toc`, `toc-depth`, and `toc-expand` are not explicitly configured (Quarto defaults: `toc: true`, `toc-depth: 3`, `toc-expand: false`).
- **Why only the chapter name appears on the right-side TOC (`nav#TOC`):**
  1. Every chapter `.qmd` contains an H1 `# Chapter Title` inside the body (while `styles.css` hides `#title-block-header`).
  2. Quarto places that H1 as the **single top-level `<li>`** in `<nav id="TOC">` (confirmed in `_book/chapters/ch1.html`: `TOC_li=88, top=1`; `_book/chapters/ch22.html`: `top=2` due to `### PART F`).
  3. All `##` sections and `###` subsections are nested inside `<ul class="collapse">`, which Bootstrap hides until the user scrolls into a section.
  4. `styles.css` hides `.header-section-number`, so even expanded items show no section numbers.
- **Exact configuration changes required:**
  1. In `_quarto.yml` under `format.html`:
     ```yaml
     toc: true
     toc-depth: 3
     toc-expand: 2
     ```
     (`toc-expand: 2` or `true` keeps `##` sections visible immediately on page load instead of collapsed under H1.)
  2. In `styles.css`: remove `.header-section-number { display: none; }` so section numbers appear in the TOC.

---

## 10. Table Numbering and Referencing Audit

| Chapter | Markdown Tables | `{#tbl-...}` IDs | `@tbl-...` Refs | Plain-Text `Table ...` Refs | Findings |
|---|---|---|---|---|---|
| Ch 1 | 1 | 1 | 3 | 2 (`Table 1.1`) | `#tbl-euler-method` exists, but 2 prose mentions still say plain-text `Table 1.1`. |
| Ch 2 | 5 | 5 | 4 | 5 (`Table 2.1`, etc.) | All 5 tables have IDs; 5 plain-text `Table 2.1` mentions remain. |
| Ch 4 | 2 | 0 | 0 | 9 (`Table 4.1`, `Table 4.2`) | **Missing `{#tbl-...}` IDs** on both tables; 9 unlinked `Table 4.1`/`4.2` mentions. |
| Ch 6 | 5 | 1 | 19 | 0 | 4 Markdown tables lack `{#tbl-...}` IDs. |
| Ch 7, 8, 9, 11, 12, 13 | 14 total | 0 | 0 | 3 (`Table A1`, `Table 9.5`) | None of these Markdown tables have `{#tbl-...}` IDs. |
| Ch 19 | 9 | 3 | 4 | 2 (`Table 19.1`, `Table 19.4`) | 6 Markdown tables lack `{#tbl-...}` IDs; shifted to `Table 20.x` due to `partE.qmd`. |
| Ch 20 | 3 | 2 | 6 | 0 | Includes `::: {#tbl-gauss-algorithm}` & `::: {#tbl-gauss-seidel-iteration}` (algorithms wrapped as tables, numbered `21.x`). |
| Ch 21 | 17 | 13 | 26 | 0 | Includes `::: {#tbl-improved-euler-heun}` (broken duplicated algorithm). |
| Ch 22 | 2 | 1 | 1 | 0 | 1 Markdown table lacks `{#tbl-...}`. |
| Ch 23 | 7 | 0 | 0 | 24 (`Table 23.1`–`23.4`, etc.) | **All 7 tables lack `{#tbl-...}` IDs**; 24 plain-text `Table 23.x` references. |
| Ch 24 | 3 | 1 | 2 | 15 (`Table A3`, `A5`, `A6`, `Table 6`) | 2 Markdown tables lack `{#tbl-...}`; `Table A*` refers to Appendix 5 (not in `_quarto.yml`). |
| Ch 25 | 30 | 13 | 35 | 40 (`Table 25.1`, `Table A8`, etc.) | 17 Markdown tables lack `{#tbl-...}`; 40 plain-text `Table 25.x` / `Table A*` references; rendered as `Table 26.x`. |

**Example (Ch 1):**
- Current (`ch1.qmd`): plain-text `Table 1.1` alongside `@tbl-euler-method`.
- Recommended: Add `{#tbl-...}` captions to all numbered textbook tables (`ch4`, `ch6`–`ch13`, `ch19`, `ch21`–`ch25`) and convert plain-text `Table X.Y` references to `@tbl-...` (leaving `Table A1`–`A8` Appendix 5 references as plain text unless Appendix 5 is digitized).

---

## 11. Long-Equation Overflow Audit

### Why Professor Cited "Chapter 26" (`Eq 26.1`, `Eq 26.2`, `Eq 26.75`)
Because `partE.qmd` is listed as a chapter in `_quarto.yml:28`, `chapters/ch25.qmd` (*Mathematical Statistics*, textbook Chapter 25) renders as **Chapter 26** (`_book/chapters/ch25.html`: `26 Mathematical Statistics`, with MathJax `\tag{27.x}` due to `index.qmd` + `partE.qmd`).

### Specific Equations Cited by Professor

| Prof Ref | Actual File & ID | QMD Line | PDF Page | Why It Overflows / Issue | Recommended LaTeX Correction |
|---|---|---|---|---|---|
| `Equation 26.1` | `ch25.qmd` (`#eq-sample-mean`) | L44–46 | p. 1090 | Single-line 3-part equality `\bar{x} = \frac{1}{n}\sum_{j=1}^n x_j = \frac{1}{n}(x_1 + x_2 + \dots + x_n)` overflows on narrower viewports. | Wrap in `aligned` with line break before second `=`. |
| `Equation 26.2` | `ch25.qmd` (`#eq-sample-variance`) | L49–51 | p. 1090 | **144-char single-line** equation with `\left[ (x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2 \right]` overflows horizontally. | Split across 2 lines using `\begin{aligned} s^2 &= \frac{1}{n - 1} \sum_{j=1}^n (x_j - \bar{x})^2 \\ &= \frac{1}{n - 1} \left[ (x_1 - \bar{x})^2 + (x_2 - \bar{x})^2 + \dots + (x_n - \bar{x})^2 \right], \end{aligned}`. |
| `Equation 26.75` | `ch25.qmd` (`#eq-regression-slope-cramer`) | L1273–1275 (and L1270 above it) | p. 1132 | L1270 determinant chain (`112` chars) overflows; L1274 has `x_i` typo (`\sum x_i` instead of `\sum x_j`). | Fix `\sum x_i` -> `\sum x_j` in `#eq-regression-slope-cramer`; split L1270 determinant chain with `aligned`. |

### Worst Long Single-Line Equations Across the Book (Sample of Top Offenders)

| Chapter | QMD Line | Equation ID | Length | Expression Summary & Recommended Fix |
|---|---|---|---|---|
| Ch 17 | L120 | `#eq-sec171-7` | 305 chars | `\|f'(z)\|^2 = ...` 4-part equality chain; split with `aligned` across 2–3 lines. |
| Ch 12 | L943 | (unnumbered) | 296 chars | `u(x, t) = \frac{4L}{\pi^2}[...]` Fourier heat series; break terms inside `\begin{aligned}`. |
| Ch 10 | L2016 | `#eq-10-9-2a` | 293 chars | Stokes' theorem surface integral with 3 curl components; split with `aligned` / `multline`. |
| Ch 24 | L43, L48 | `#eq-hastelloy-raw`, `#eq-hastelloy-sorted` | 293 chars each | 25-number comma-separated data lists in display math; wrap into 2–3 lines with `aligned` or `gather`. |
| Ch 11 | L534 | (unnumbered) | 292 chars | Integration by parts of `(L - x)\cos(n\pi x/L)`; break at `=` with `aligned`. |
| Ch 9 | L2231 | `#eq-9-sum-8-star` | 291 chars | `\partial \mathbf{v}/\partial x = [...]` vector derivative; split with `aligned`. |
| Ch 9 | L1566 | `#eq-9-6-6` | 289 chars | 3-term chain rule `\partial \tilde{w}/\partial x`; split with `aligned`. |
| Ch 12 | L2287 | `#eq-12-11-7prime` | 286 chars | Spherical Laplacian `\nabla^2 u`; split at `+` with `aligned`. |
| Ch 11 | L99, L103, L402 | (unnumbered) | 279–284 chars | Euler integral derivations `a_n`, `b_n`; split with `aligned`. |
| Ch 8 | L1382 | (unnumbered) | 273 chars | Unitary inner product chain `\mathbf{u}\bullet\mathbf{v}`; split with `aligned`. |

*(In total, the audit identified over 35 single-line display equations exceeding 200 characters without `\\` line breaks across Chapters 1–25.)*

---

## 12. Mathematical Input Errors in Chapters 15, 23 and 24

All findings below were verified directly in the `.qmd` files (and against `book pdfs/whole_book.pdf`):

### Chapter 15: Power Series, Taylor Series (`chapters/ch15.qmd`, PDF pp. 697–733)

| QMD Line | Issue Type | Current Expression in QMD | Correct Expression (verified vs. PDF) | Priority |
|---|---|---|---|---|
| L236 | Control char `\x08` (`\b` ate `\beta`) | `$L = 1 - 2\x08eta < 1$` and `$k_n \le q = 1 - \x08eta < 1$` | `$L = 1 - 2\beta < 1$` and `$k_n \le q = 1 - \beta < 1$` | Critical |
| L295 | Control char `\x08` (`\b` ate `\beta`) | `$L = 1 - 2\x08eta < 1$` (and `1 - \x08eta`) | `$L = 1 - 2\beta < 1$` (and `1 - \beta`) | Critical |
| L699 | Control char `\x08` (`\b` ate `\binom`) | `$\sum_{n=k}^{\infty} \x08inom{n}{k} z^n$` | `$\sum_{n=k}^{\infty} \binom{n}{k} z^n$` | Critical |
| L702 | Control char `\x08` (`\b` ate `\binom`) | `$\sum_{n=0}^{\infty} \x08inom{n+k}{k}^{-1} z^{n+k}$` | `$\sum_{n=0}^{\infty} \binom{n+k}{k}^{-1} z^{n+k}$` | Critical |
| L703 | Control char `\x08` (`\b` ate `\binom`) | `$\sum_{n=0}^{\infty} \x08inom{n+m}{m} z^n$` | `$\sum_{n=0}^{\infty} \binom{n+m}{m} z^n$` | Critical |
| L713 | Control char `\x08` (`\b` ate `\binom`) | `\sum_{n=0}^{r} \x08inom{p}{n} \x08inom{q}{r-n} = \x08inom{p+q}{r}.` | `\sum_{n=0}^{r} \binom{p}{n} \binom{q}{r-n} = \binom{p+q}{r}.` | Critical |
| L997 | Control char `\x07` (`\a` ate `\arcsin`) | `\x07rcsin z = z + \frac{1}{2}\frac{z^3}{3} + ...` | `\arcsin z = z + \frac{1}{2}\frac{z^3}{3} + ...` | Critical |
| L999 | Control char `\x07` (`\a` ate `\arcsin`) | `$\x07rcsin z$` | `$\arcsin z$` | Critical |

### Chapter 23: Graphs. Combinatorial Optimization (`chapters/ch23.qmd`, PDF pp. 996–1034)

`ch23.qmd` suffered widespread Python string-escape corruption (`\x08` from `\b`, literal `\t` from `\t`):

| QMD Lines | Issue Type | Current Expression in QMD | Correct Expression | Priority |
|---|---|---|---|---|
| L70, L86, L97, L111, L178, L189, L201, L209, L969 | Control char `\x08` (`\b` ate `\begin`) | `\x08egin{cases}`, `\x08egin{bmatrix}` (renders visibly as `egin{cases}` / `egin{bmatrix}` in HTML) | `\begin{cases}`, `\begin{bmatrix}` | Critical |
| L93, L118, L144, L1150 (plus prose L40, L536, L686, L802, L851, L860, L878, L889, L1029, L1098) | Control char `\x08` (`\b` ate `\blacksquare` or preceding char) | `$\x08lacksquare$` | `$\blacksquare$` (and restore `\b` / clean `\x08` in prose) | Critical |
| L209 | Control char `\t` (`\t` ate `\tilde`) | `	ilde{b}_{jk}` | `\tilde{b}_{jk}` | Critical |
| L430, L983, L1055, L1057 | Control char `\t` (`\t` ate `\to`) | `$1 	o j$`, `$P: s 	o t$`, `$s 	o t$`, `$v 	o w$` | `$1 \to j$`, `$P: s \to t$`, `$s \to t$`, `$v \to w$` | Critical |
| L878, L896, L945, L949, L969, L970, L971 | Control char `\t` (`\t` ate `\text`) | `	ext{cap}(S_0, T_0)`, `	ext{"forward edge"}`, `	ext{"backward edge"}`, `	ext{and}`, `	ext{if }` | `\text{cap}(S_0, T_0)`, `\text{"forward edge"}`, `\text{"backward edge"}`, `\text{and}`, `\text{if }` | Critical |
| L970 | Single trailing `\` in `cases` | `\Delta_{ij} & \text{if } i = 1 \` | `\Delta_{ij} & \text{if } i = 1 \\` | High |

### Chapter 24: Data Analysis. Probability Theory (`chapters/ch24.qmd`, PDF pp. 1037–1088)

| QMD Line | Issue Type | Current Expression in QMD | Correct Expression | Priority |
|---|---|---|---|---|
| L1171–1174 | `\r` turned into newline, breaking `\right)^k` and `\left`/`\right` balance | `\left(\frac{5}{6}` + newline + `ight)^2 + \binom{4}{3} \left(\frac{1}{6}` + newline + `ight)^3 ...` | `\left(\frac{5}{6}\right)^2 + \binom{4}{3} \left(\frac{1}{6}\right)^3 \left(\frac{5}{6}\right) + \binom{4}{4} \left(\frac{1}{6}\right)^4 \\` | Critical |
| L1392, L1636 | Control char `\x08` (`\b` ate `\blacksquare` or trailing char) | Control char `\x08` (ord=8) at end of line | Clean `\x08` / restore `\blacksquare` | High |

---

## 13. Complete Part-to-Chapter Mapping (from `book pdfs/whole_book.pdf`)

| Part (Original Textbook) | PDF Page | Chapters in Part | Current State in Project |
|---|---|---|---|
| **PART A — Ordinary Differential Equations (ODEs)** | p. 27 | Ch 1–6 (`ch1.qmd`–`ch6.qmd`) | No Part file; flat under `chapters:` in `_quarto.yml`. |
| **PART B — Linear Algebra. Vector Calculus** | p. 281 | Ch 7–10 (`ch7.qmd`–`ch10.qmd`) | No Part file; flat under `chapters:` in `_quarto.yml`. |
| **PART C — Fourier Analysis. Partial Differential Equations (PDEs)** | p. 499 | Ch 11–12 (`ch11.qmd`–`ch12.qmd`) | No Part file; flat under `chapters:` in `_quarto.yml`. |
| **PART D — Complex Analysis** | p. 633 | Ch 13–18 (`ch13.qmd`–`ch18.qmd`) | No Part file; flat under `chapters:` in `_quarto.yml`. |
| **PART E — Numeric Analysis** | p. 813 | Software + Ch 19–21 (`ch19.qmd`–`ch21.qmd`) | `partE.qmd` exists, but is listed as a chapter in `_quarto.yml:28`, shifting Ch 19–25 to Ch 20–26. |
| **PART F — Optimization, Graphs** | p. 975 | Ch 22–23 (`ch22.qmd`–`ch23.qmd`) | No Part file; Part F intro is embedded at `ch22.qmd:5-10` (`### PART F: Optimization, Graphs`). |
| **PART G — Probability, Statistics** | p. 1035 | Additional Software + Ch 24–25 (`ch24.qmd`–`ch25.qmd`) | No Part file; `# PART G` headings are embedded at `ch24.qmd:5` and `ch25.qmd:5`. |
| *(Appendices 1–5, Index, Photo Credits)* | pp. 1141–1281 | App. 1–5, Index | Not currently digitized in `_quarto.yml`. |

### Proposed `_quarto.yml` Structure

```yaml
book:
  title: "Advanced Engineering Mathematics"
  chapters:
    - index.qmd
    - part: parts/partA.qmd
      chapters:
        - chapters/ch1.qmd
        - ... # through ch6.qmd
    - part: parts/partB.qmd
      chapters:
        - chapters/ch7.qmd
        - ... # through ch10.qmd
    - part: parts/partC.qmd
      chapters:
        - chapters/ch11.qmd
        - chapters/ch12.qmd
    - part: parts/partD.qmd
      chapters:
        - chapters/ch13.qmd
        - ... # through ch18.qmd
    - part: partE.qmd
      chapters:
        - chapters/ch19.qmd
        - chapters/ch20.qmd
        - chapters/ch21.qmd
    - part: parts/partF.qmd
      chapters:
        - chapters/ch22.qmd
        - chapters/ch23.qmd
    - part: parts/partG.qmd
      chapters:
        - chapters/ch24.qmd
        - chapters/ch25.qmd
```

---

## 14. Chapter 21 (and Chapter 20 Rendered as 21) Algorithm & Problem-Set Audit

Because `partE.qmd` shifted Chapters 19–25 by +1, **Ch 20** renders as Chapter 21 (containing *Gauss Elimination* and *Gauss–Seidel Iteration*), while **Ch 21** is textbook Chapter 21 (containing *Adams–Moulton*, *Euler for Systems*, *RK for Systems*, and `Fig. 21-NN` captions).

### 1. Adams–Moulton Method (`chapters/ch21.qmd:525-605`, PDF pp. 938–941)
- Formulas `(@eq-sec212-5)`, `(@eq-sec212-6)`, `(@eq-sec212-7a)`, `(@eq-sec212-7b)` and `@tbl-adams-moulton` are present and mathematically accurate.
- **Problem Set 21.2 (`ch21.qmd:591-605`)**: Problem `1.` at `L595` immediately follows the instruction line (`L594`) without a blank line, causing it to collapse inline in HTML.

### 2. Euler for Systems and Second-Order ODEs (`chapters/ch21.qmd:837-927`, PDF pp. 948–951)
- Also note **Improved Euler Method (`ch21.qmd:101-148`, `#tbl-improved-euler-heun`)**:
  - **Critical duplicate + broken code fence:** Lines 104–125 contain a fenced ```` ```{.algorithm} ```` block with broken `\&=` inside `\begin{aligned}`, followed immediately by a **duplicate** plain-Markdown copy at lines 127–145.
  - **Wrong title:** Both copies say `ALGORITHM EULER` instead of `ALGORITHM IMPROVED EULER` / `Heun's Method`.
- **Problem Set 21.3 (`ch21.qmd:917-926`)**:
  - Line `909` (`1. Stability...`) and line `921` (`1. y_1' = ...`) lack a preceding blank line, collapsing inline in HTML.

### 3. RK for Systems (`chapters/ch21.qmd:795-835, 928-946`, PDF pp. 946–951)
- **Problem Set 21.3 (`L928-936`)**: Line `930` (`7. The ODE in Prob. 5...`) lacks a preceding blank line after `Solve by the classical RK.`, collapsing inline in HTML.
- Note `L934` references `@fig-4-93` in `@sec-4-5`.

### 4. Gauss Elimination (`chapters/ch20.qmd:167-206`, PDF pp. 875–877)
- Wrapped in a table div `::: {#tbl-gauss-algorithm}` using `***` rules, so Quarto numbers it as a **Table** (`Table 21.1`) instead of an Algorithm block.
- Prose typo at `L167`: `$x_i$ is denoted by $x_i$ for uniformity` (should clarify `b_j = a_{j, n+1}` as in textbook).

### 5. Gauss–Seidel Iteration (`chapters/ch20.qmd:977-1017`, PDF pp. 891–892)
- Wrapped in `::: {#tbl-gauss-seidel-iteration}` with `***` rules (`Table 21.3`).
- At `L1002`, `1.` sits on its own line above `$$x_j^{(m+1)} = ...$$`, splitting step `1.` visually from its formula.

### Chapter 21 Figure Captions (`ch21.qmd`, all 22 figures)
- All 22 figures in `ch21.qmd` use the unique hyphenated format `![Fig. 21-01: ...]` through `![Fig. 21-22: ...]` (e.g., `L915: ![Fig. 21-02: Euler method with $h = 0.18$ in Example 4](../images/chapter21/fig-21-452.png){#fig-21-452}`).
- **Recommendation:** Strip the hardcoded `Fig. 21-NN:` prefixes uniformly along with all other chapters so Quarto generates `Fig. 21.1`..`Fig. 21.22` (matching `@fig-21-451`..`@fig-21-472`).

---

## 15. Cross-Reference Impact Analysis

| Proposed Change | Affects `#sec-` / `#fig-` / `#eq-` / `#tbl-` IDs? | Affects `@...` Link Resolution? | Safe Preservation Strategy |
|---|---|---|---|
| Remove `.header-section-number { display: none; }` | No | No | CSS-only change; all IDs and links untouched. |
| Restructure `_quarto.yml` with `part:` & remove `partE.qmd` from `chapters:` | No | No (`@sec-` / `@eq-` / `@fig-` auto-update to Ch 19–25) | Move Part headings out of `ch22`, `ch24`, `ch25` while keeping `{#sec-data-analysis-probability-theory}` and `{#sec-mathematical-statistics}` on the chapter `#` H1s! |
| Configure `crossref:` short labels (`Eq.`, `Fig.`, `Sec.`, `Ch.`) | No | No | Global `_quarto.yml` setting; zero ID edits needed. |
| Set `toc-depth: 3` and `toc-expand: 2` | No | No | `_quarto.yml` setting only. |
| Strip hardcoded `Fig. N:` / `Fig. 21-NN:` prefixes | No (keep `{#fig-...}`!) | No | Remove only caption prefix text and `strip_fig_prefixes.py` / `strip-fig-prefix.html`. |
| Add `{#tbl-...}` IDs & convert plain `Table X.Y` | Adds new IDs only | Improves clickability | Never rename existing `#tbl-...` IDs. |
| Wrap long equations in `aligned` / `split` | No (keep `{#eq-...}` on closing `$$`) | No | Keep `{#eq-...}` intact; only split lines inside `$$ ... $$`. |
| Fix `\x08`/`\x07`/`\t`/`\r` math corruption in Ch 15, 23, 24 | No | No | Local character/backslash fixes only; run `verify_xrefs.py` after each file. |

---

## 16. Recommended Implementation Sequence

1. **Fix `_quarto.yml` Parts & Chapter Numbering (Highest Impact):** Create `parts/partA.qmd`–`partD.qmd`, `partF.qmd`, `partG.qmd`; update `_quarto.yml` to use `part:`; clean `ch22.qmd`, `ch24.qmd`, `ch25.qmd` Part headings while preserving chapter `#sec-*` IDs.
2. **Restore Heading Numbers, Short Labels & Right-Side TOC:** Remove `.header-section-number { display: none; }` in `styles.css`; add `toc-depth: 3`, `toc-expand: 2`, and `crossref:` short prefixes (`Eq.`, `Fig.`, `Sec.`, `Ch.`) in `_quarto.yml`.
3. **Fix Critical Math Corruptions (Ch 15, 23, 24) & Ch 21 Duplicate Algorithm:** Repair `\x08`/`\x07`/`\t`/`\r` corruptions in `ch15.qmd`, `ch23.qmd`, `ch24.qmd`; fix `#tbl-improved-euler-heun` and collapsed lists in `ch21.qmd`.
4. **Standardize Figure & Table Captions/IDs:** Strip hardcoded `Fig. N:` / `Fig. 21-NN:` caption prefixes (after user decision below) and retire `strip_fig_prefixes.py`; add `{#tbl-...}` IDs where missing (`ch4`, `ch6`–`ch13`, `ch19`, `ch21`–`ch25`).
5. **Break Long Overflowing Equations:** Wrap `ch25.qmd` (`#eq-sample-mean`, `#eq-sample-variance`, `#eq-regression-slope-cramer` + `x_i` -> `x_j` fix) and remaining >120-char single-line equations in `aligned` / `split`.
6. **Full Verification:** Run `quarto render`, `python verify_xrefs.py`, and `python verify_images.py`.

---

## 17. Questions Requiring Your Decision or Clarification

### Decision 1: Should Problem Sets, Review Questions, and Chapter Summaries be `{.unnumbered}`?
1. **Underlying issue:** Including `## Problem Set X.Y`, `## Review Questions`, and `## Summary` in automatic section numbering shifts subsequent textbook sections (e.g., textbook Sec. 11.5 becomes `11.9` or `12.9`).
2. **Current implementation:** Problem Set / Review / Summary headings do not carry `{.unnumbered}`.
3. **Possible approaches:**
   - **Approach A (Recommended):** Add `{.unnumbered}` to `Problem Set`, `Review Questions`, and `Summary` headings so `##` section numbers (`1.1`, `1.2`, ..., `11.5`) match Kreyszig 10th Edition exactly.
   - **Approach B:** Keep all `##` headings numbered sequentially (`11.1`..`11.19`), accepting that section numbers differ from the printed textbook.
4. **Effect:** Adding `{.unnumbered}` does not change `{#sec-...}` IDs, only the displayed section number and `@sec-...` link text.
5. **Recommendation:** **Approach A**, so `@sec-...` cross-references match the textbook's section numbers.

### Decision 2: Figure Numbering Style — Quarto Chapter-Relative (`Fig. 12.1`) vs. Textbook Sequential (`Fig. 278`)
1. **Underlying issue:** Hardcoded `Fig. N:` captions conflict with `@fig-...` links (which Quarto renders as `Fig. X.Y`).
2. **Current implementation:** Hardcoded `Fig. N:` / `Fig. 21-NN:` in captions + `strip_fig_prefixes.py` stripping Quarto's `Figure X.Y:`.
3. **Possible approaches:**
   - **Approach A (Recommended):** Remove hardcoded `Fig. N:` / `Fig. 21-NN:` prefixes and remove `strip_fig_prefixes.py`, letting Quarto number all figures cleanly as `Fig. X.Y` (matching `@fig-...` links).
   - **Approach B:** Same as A, but append `(Textbook Fig. N)` at the end of captions for cross-checking against the printed book.
   - **Approach C:** Keep `strip_fig_prefixes.py` and hardcoded `Fig. N:` (leaves `@fig-...` link numbers out of sync with captions).
4. **Effect:** Preserves all `{#fig-...}` IDs in Approaches A and B; resolves the caption-vs-link number mismatch.
5. **Recommendation:** **Approach A** (or **B** if textbook figure numbers are desired for reference).

### Decision 3: Algorithm Formatting in Chapters 20 and 21 (`::: {#tbl-...}` vs. Unnumbered Callout/Box)
1. **Underlying issue:** `ALGORITHM GAUSS`, `ALGORITHM GAUSS–SEIDEL`, and `Improved Euler` are wrapped in `::: {#tbl-...}` divs, causing Quarto to number algorithms as **Tables** (`Table 20.1`, `Table 21.1`).
2. **Current implementation:** `::: {#tbl-gauss-algorithm}`, `::: {#tbl-gauss-seidel-iteration}`, `::: {#tbl-improved-euler-heun}` with `***` dividers.
3. **Possible approaches:**
   - **Approach A (Recommended):** Keep `{#tbl-...}` only where existing `@tbl-...` references depend on them (or convert to styled Quarto callout boxes `.callout-note` while keeping an anchor `{#tbl-...}` if referenced).
   - **Approach B:** Leave them inside `::: {#tbl-...}` divs and only fix the duplicate/broken `ch21.qmd:101-148` block.
4. **Recommendation:** Fix the duplicate/broken `ch21.qmd:101-148` block immediately, and use clean Markdown/callout formatting while preserving existing `#tbl-...` anchors so `@tbl-...` references never break.
