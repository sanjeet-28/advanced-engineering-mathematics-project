# Cross-Reference & Internal Hyperlink Audit Report

## 1. Executive Summary
- **Scope**: All 27 Quarto Book source files (`index.qmd`, `partE.qmd`, and `chapters/ch1.qmd`–`ch25.qmd`) and all 27 rendered HTML files in `_book/`.
- **Validation script ([verify_xrefs.py](file:///c:/Users/sanje/Music/advanced-engineering-mathematics-project/verify_xrefs.py))**: **PASSED** (`0` duplicate IDs, `0` `#ch-*`/`@ch-*`, `0` unresolved `@` references, `0` `@` refs inside display math `$$`, `0` `quarto-unresolved-ref` spans, `0` raw `@` strings in HTML, `0` broken hyperlink destinations).
- **`quarto render --no-cache`**: **PASSED** (exit code `0`, `0` warnings, `Output created: _book\index.html`).

---

## 2. Summary Metrics
| Metric | Count |
|---|---:|
| Total unique target IDs across book | 3,058 |
| Total `@` cross-references in QMD sources | 6,074 |
| Total rendered `<a class="quarto-xref">` hyperlinks in `_book/` | 5,936 |
| Duplicate target IDs deduplicated | 27 |
| Chapter IDs fixed/added (`#ch-*` → `#sec-*` and missing `#sec-*`) | 25 chapters (6 `#ch-*` → `#sec-*`, 19 newly added `#sec-*`) |
| Incorrect `@ch-*` references converted to `@sec-*` | 22 |
| `<!-- TODO: replace ... -->` comments resolved to `@` links | 862 (844 initial + 18 remaining) |
| Plain-text internal Section references converted to `@sec-*` | 98 |
| Plain-text internal Chapter references converted to `@sec-*` | 25 |
| Plain-text Figure references converted to `@fig-*` | 16 |
| `@` references moved out of LaTeX math mode / unclosed `$$` fixed | 390+ instances (including unclosed `$$` in `ch2.qmd`, `` ``` `` in `ch10.qmd`, and `\text{(@...)}` across 15+ chapters) |
| Indented code-block / stray script bugs fixed | 4 (`ch2.qmd` L187/645, `ch4.qmd` L1344–1348, `ch21.qmd` L106/127, `ch23.qmd` L11–36) |
| Unresolved `@` references in QMD / HTML | **0** |
| Broken hyperlink destinations in `_book/*.html` | **0** |

---

## 3. Unresolved External / Missing-Destination References (Flagged, Not Invented)
Per the project guidelines, references to content that does **not** exist in `_quarto.yml` were **not** given fabricated destinations; their `<!-- TODO -->` comments were stripped and the original textbook text preserved:
1. **Appendices (`App. 1`–`App. 5`, `Table A1`, `Fig. 553 in App. A3.1`, `[A11]`, `[A13]`)**: Appendices 1–5 are not yet digitized in `_quarto.yml`.
2. **Part Introductions (`Part A`–`Part D`, `Part F`, `Part G`)**: Only `partE.qmd` exists in `_quarto.yml` (references to `Part C` and `Part D` in `ch12.qmd` remain plain text).
3. **Sections not present in digitized chapters**:
   - `Sec. 5.7` (referenced in `ch20.qmd`) and `Sec. 5.8` (referenced in `ch12.qmd`): `chapters/ch5.qmd` currently covers Sections 5.1–5.5 only.
   - `Secs. 22.2, 22.3` in `ch23.qmd` opening: corrected to `@sec-shortest-path, @sec-dijkstra` (Kreyszig's original text had a typo `22.2, 22.3` for `23.2, 23.3`).

---

## 4. Chapter-Wise Summary of Corrections
- **`partE.qmd`**: Converted 3 `@ch-*` references (`@ch-numerics-general`, `@ch-numeric-linear-algebra`, `@ch-numerics-odes-pdes`) to `@sec-*`.
- **`ch1.qmd`**: Added `#sec-first-order-odes`; resolved `TODO` cross-chapter/section links (`@sec-numerics-odes-pdes`, `@sec-partial-differential-equations`, `@sec-complex-numbers-and-functions`, `@sec-vector-integral-calculus`, etc.); moved 4 `@` refs out of math mode.
- **`ch2.qmd`**: Added `#sec-second-order-linear-odes`; deduplicated `sec-existence-uniqueness` → `sec-ch2-existence-uniqueness`; closed unclosed `$$` at L1201 and removed stray `$` at L1278 (fixing 64 swallowed math-mode refs); removed 4-space code indentation at L187 & L645; resolved `TODO`s and plain-text refs.
- **`ch3.qmd`**: Added `#sec-higher-order-linear-odes`; deduplicated `fig-01`–`fig-05` → `fig-3-01`–`fig-3-05` and `sec-homogeneous-linear-odes` → `sec-ch3-homogeneous-linear-odes`; moved 3 `@` refs out of math mode; resolved `TODO`s.
- **`ch4.qmd`**: Added `#sec-systems-of-odes-phase-plane-qualitative-methods`; removed stray Python snippet (`def append_text... text = r"""`) at L1344–1348 that blocked `@sec-4-6`; moved 2 `@` refs out of math mode; resolved `TODO`s.
- **`ch5.qmd`**: Added `#sec-series-solutions-of-odes-special-functions`; deduplicated `sec-review-questions-problems` → `sec-ch5-review-questions-problems` and `sec-summary` → `sec-ch5-summary`; moved 3 `@` refs out of math mode; resolved `TODO`s.
- **`ch6.qmd`**: Added `#sec-laplace-transforms`; converted `@ch-first-order-odes`, `@ch-laplace-transforms` to `@sec-*`; fixed `Chaps. 2–4` concatenation; moved 9 `@` refs out of math mode; resolved `Fig. 116a`–`h`, `Fig. 55`, `Fig. 63`, and section `TODO`s.
- **`ch7.qmd`**: Added `#sec-linear-algebra-matrices-vectors-determinants-linear-systems`; deduplicated `sec-review-questions-problems` → `sec-ch7-review-questions-problems`; converted `@ch-*` to `@sec-*`; moved `@sec-linear-systems-equations-gauss-elimination` out of math mode.
- **`ch8.qmd`**: Added `#sec-matrix-eigenvalue-problems`; converted `@ch-*` to `@sec-*`; fixed `Secs. 12.3–12.11` concatenation; moved 3 `@` refs out of math mode.
- **`ch9.qmd`**: Added `#sec-vector-differential-calculus`; moved 8 `@` refs out of math mode; cleaned `App.` `TODO`s.
- **`ch10.qmd`**: Added `#sec-vector-integral-calculus`; fixed `` ``` `` instead of `$$` at L335 (fixing ~300 swallowed math-mode refs); moved 3 `@` refs out of math mode; resolved `TODO`s.
- **`ch11.qmd`**: Added `#sec-fourier-analysis`; deduplicated `sec-forced-oscillations` → `sec-ch11-forced-oscillations`; moved 3 `@` refs out of math mode; cleaned `App.`/`[A13]` `TODO`s.
- **`ch12.qmd`**: Added `#sec-partial-differential-equations`; fixed corrupted `\nu` newline splits at L1693–1695; moved 11 `@` refs (including Summary equations `@eq-ch12-sum-1`–`4`) out of math mode; resolved `TODO`s.
- **`ch13.qmd`**: Added `#sec-complex-numbers-and-functions`; moved 2 `@` refs out of math mode.
- **`ch14.qmd`**: Added `#sec-complex-integration`; moved 3 `@` refs out of math mode.
- **`ch15.qmd`**: Added `#sec-power-series-taylor-series`; fixed corrupted `\frac`/`\to`/`\text`/`\right`/`\neq` control-character escapes; moved 5 `@` refs out of math mode; resolved `Chaps. 13 and 14` `TODO`.
- **`ch16.qmd`**: Added `#sec-laurent-series-residue-integration`; converted `@ch-laurent-series-residue-integration` to `@sec-*`; moved 2 `@` refs out of math mode; resolved `Chaps. 13, 14` `TODO`.
- **`ch17.qmd`**: Converted `#ch-conformal-mapping` / `@ch-conformal-mapping` → `#sec-conformal-mapping` / `@sec-conformal-mapping`; moved 1 `@` ref out of math mode.
- **`ch18.qmd`**: Converted `#ch-complex-analysis-potential-theory` / `@ch-*` → `#sec-*`; deduplicated `eq-sum-1`, `eq-sum-2` → `eq-ch18-sum-1`, `eq-ch18-sum-2`; moved 2 `@` refs out of math mode.
- **`ch19.qmd`**: Converted `#ch-numerics-general` → `#sec-numerics-general`; moved 3 `@` refs out of math mode.
- **`ch20.qmd`**: Converted `#ch-numeric-linear-algebra` → `#sec-numeric-linear-algebra`; moved 3 `@` refs out of math mode; resolved `Chap. 7 or 8` and `Secs. 7.1, 7.2, 8.1` `TODO`s.
- **`ch21.qmd`**: Converted `#ch-numerics-odes-pdes` / `@ch-*` → `#sec-*`; fixed `Chapters 2–4` concatenation; fixed `@sec-orthogonal-trajectories` inside `{.algorithm}` code block and updated L127 to `@sec-existence-uniqueness`; resolved `Fig. 8`, `Fig. 93`, `Fig. 110`, `Fig. 299` `TODO`s; moved 5 `@` refs out of math mode.
- **`ch22.qmd`**: Converted `#ch-unconstrained-optimization-linear-programming` / `@ch-*` → `#sec-*`.
- **`ch23.qmd`**: Added `#sec-graphs-combinatorial-optimization`; deduplicated `fig-01`–`fig-82` → `fig-23-01`–`fig-23-82` and `sec-summary` → `sec-ch23-summary`; removed 32-space PDF indentation at L11–36 (fixing raw `@sec-*` in `<pre><code>`); removed AI scratchpad note at L254–256.
- **`ch24.qmd`**: Added `#sec-data-analysis-probability-theory`; deduplicated `fig-01`–`fig-20` → `fig-24-01`–`fig-24-20`; moved 12 `@` refs out of math mode.
- **`ch25.qmd`**: Added `#sec-mathematical-statistics`; deduplicated `fig-01`–`fig-19` → `fig-25-01`–`fig-25-19`; moved 5 `@` refs out of math mode.
