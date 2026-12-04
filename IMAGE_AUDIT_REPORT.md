# Image Audit & Correction Report

## 1. Executive Summary
- **Source of Truth**: `book pdfs/whole_book.pdf` (Erwin Kreyszig, *Advanced Engineering Mathematics*, 10th Edition)
- **Total image files in `images/`**: **623** (564 pre-existing + 59 newly extracted across Ch 10, 17, 19, 23, 24; 0 deleted)
- **Total Markdown image references across `chapters/ch1.qmd`–`ch25.qmd`**: **605** (plus `cover.png` in `index.qmd` = **606** `<img>` tags in `_book/`)
- **Broken/unlinked references fixed**:
  - **Chapter 10**: 8 `cover.png` placeholders replaced with 8 newly extracted 300 DPI diagrams.
  - **Chapter 17**: 2 missing image files (`fig-17-18.png`, `fig-17-19.png`) extracted at 300 DPI.
  - **Chapter 19**: 20 files standardized (`Fig. XXX..png` -> `fig-19-XXX.png`, `nocaption.png` -> `fig-19-romberg.png`); `Fig. 432` newly extracted at 300 DPI; 19 figures inserted at exact textbook positions in `ch19.qmd`.
  - **Chapter 23**: 85 broken `../images/fig-*.png` references fixed (30 remapped to existing `images/chapter23/fig-23-477.png`–`506.png`, 55 newly extracted at 300 DPI).
  - **Chapter 24**: 20 broken `../images/fig-01.png`–`20.png` references fixed (19 remapped to existing `images/chapter24/fig-24-507.png`–`525.png`, 1 newly extracted `fig-24-p15.png`).
  - **Chapter 25**: 19 broken `../images/fig-01.png`–`19.png` references fixed (18 remapped to existing `images/chapter25/fig-25-526.png`–`543.png`, 1 existing `swappy-20260622_164537.png` visually verified as Fig. 544 and renamed to `fig-25-544.png`).
- **Validation script (`verify_images.py`)**: **PASSED** (`0` broken or suspicious references, `0` duplicate references).
- **`quarto render`**: **PASSED** (exit code `0`, all 27 files rendered to `_book/`).
- **Rendered HTML check (`_book/`)**: **PASSED** (`606/606` `<img>` tags resolve to existing files; `0` broken images / 404s).

---

## 2. Summary Counts
| Metric | Count |
|---|---:|
| Total image files in `images/` | 623 |
| Total image references in `ch1.qmd`–`ch25.qmd` | 605 |
| Incorrect / missing / unlinked references resolved | 153 |
| Images newly extracted from `whole_book.pdf` / `ch10.pdf` (300 DPI) | 67 (8 in Ch 10 + 2 in Ch 17 + 1 in Ch 19 + 55 in Ch 23 + 1 in Ch 24) |
| Existing images reused / remapped in fixed chapters | 86 (18 in Ch 19 + 30 in Ch 23 + 19 in Ch 24 + 19 in Ch 25) |
| Unresolved broken references | 0 |

---

## 3. Unlinked Files Remaining on Disk (18 files)
These files exist in `images/` and are valid PNGs, but their corresponding textbook problem/figure is not present in the digitized `.qmd` text (no textbook prose was altered or deleted):
- `images/chapter2/fig-2-48.png`
- `images/chapter4/fig-4-99.png`, `images/chapter4/fig-4-100.png`
- `images/chapter11/fig-11-281.png`
- `images/chapter18/4.png`–`16.png` (13 legacy intermediate files; `ch18.qmd` already uses `fig-18-01.png`–`fig-18-30.png`)
- `images/chapter19/fig-19-430.png` (Method of False Position; corresponding section/problem is not present in `ch19.qmd`)

---

## 4. Detailed Mapping Table of Corrected & Newly Linked Figures

### Chapter 10 (8 newly extracted)
| Chapter | Textbook Figure | PDF Page | Image Filename | QMD Location | Verification Status |
|---|---|---|---|---|---|
| Ch 10 | Project 10. Path Dependence | `ch10.pdf` p. 13 | `images/chapter10/fig-10-proj10.png` | `ch10.qmd` L513 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 12 (Triangle) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p12.png` | `ch10.qmd` L752 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 13 (Right triangle) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p13.png` | `ch10.qmd` L756 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 14 (Semicircular annulus) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p14.png` | `ch10.qmd` L760 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 15 (Semicircle) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p15.png` | `ch10.qmd` L764 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 16 (Quarter circle) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p16.png` | `ch10.qmd` L768 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 19 (Centered trapezoid) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p19.png` | `ch10.qmd` L779 | Extracted 300 DPI & Verified |
| Ch 10 | Problem 20 (Base trapezoid) | `ch10.pdf` p. 20 | `images/chapter10/fig-10-p20.png` | `ch10.qmd` L783 | Extracted 300 DPI & Verified |

### Chapter 17 (2 newly extracted)
| Chapter | Textbook Figure | PDF Page | Image Filename | QMD Location | Verification Status |
|---|---|---|---|---|---|
| Ch 17 | Problem 25 ($z$-plane / $w$-plane) | `whole_book.pdf` p. 780 | `images/chapter17/fig-17-18.png` | `ch17.qmd` L543 | Extracted 300 DPI & Verified |
| Ch 17 | Fig. 395. Riemann surfaces | `whole_book.pdf` p. 781 | `images/chapter17/fig-17-19.png` | `ch17.qmd` L559 | Extracted 300 DPI & Verified |

### Chapter 19 (19 linked: 18 renamed & reused + 1 newly extracted)
| Chapter | Textbook Figure | PDF Page | Image Filename | QMD Location | Verification Status |
|---|---|---|---|---|---|
| Ch 19 | Fig. 426. Example 1, iterations (4a) and (4b) | `whole_book.pdf` p. 825 | `images/chapter19/fig-19-426.png` | `ch19.qmd` Sec 19.2 Ex. 1 | Renamed & Visually Verified |
| Ch 19 | Fig. 427. Iteration in Example 2 | `whole_book.pdf` p. 827 | `images/chapter19/fig-19-427.png` | `ch19.qmd` Sec 19.2 Ex. 2 | Renamed & Visually Verified |
| Ch 19 | Fig. 428. Newton's method | `whole_book.pdf` p. 827 | `images/chapter19/fig-19-428.png` | `ch19.qmd` Sec 19.2 Newton | Renamed & Visually Verified |
| Ch 19 | Fig. 429. Secant method | `whole_book.pdf` p. 832 | `images/chapter19/fig-19-429.png` | `ch19.qmd` Sec 19.2 Secant | Renamed & Visually Verified |
| Ch 19 | Fig. 431. Linear Interpolation | `whole_book.pdf` p. 835 | `images/chapter19/fig-19-431.png` | `ch19.qmd` Sec 19.3 | Renamed & Visually Verified |
| Ch 19 | Fig. 432. $L_0$ and $L_1$ in Example 1 | `whole_book.pdf` p. 836 | `images/chapter19/fig-19-432.png` | `ch19.qmd` Sec 19.3 Ex. 1 | Extracted 300 DPI & Verified |
| Ch 19 | Fig. 433. $L_0, L_1, L_2$ in Example 2 | `whole_book.pdf` p. 837 | `images/chapter19/fig-19-433.png` | `ch19.qmd` Sec 19.3 Ex. 2 | Renamed & Visually Verified |
| Ch 19 | Fig. 434. Runge's example | `whole_book.pdf` p. 847 | `images/chapter19/fig-19-434.png` | `ch19.qmd` Sec 19.4 | Renamed & Visually Verified |
| Ch 19 | Fig. 435. Piecewise linear function | `whole_book.pdf` p. 847 | `images/chapter19/fig-19-435.png` | `ch19.qmd` Sec 19.4 | Renamed & Visually Verified |
| Ch 19 | Fig. 436. $f(x)=x^4$ and cubic spline $g(x)$ | `whole_book.pdf` p. 851 | `images/chapter19/fig-19-436.png` | `ch19.qmd` Sec 19.4 Ex. 1 | Renamed & Visually Verified |
| Ch 19 | Fig. 437. Shrine of the Book | `whole_book.pdf` p. 851 | `images/chapter19/fig-19-437.png` | `ch19.qmd` Sec 19.4 Ex. 2 | Renamed & Visually Verified |
| Ch 19 | Fig. 438. Spline & interpolation polynomial | `whole_book.pdf` p. 852 | `images/chapter19/fig-19-438.png` | `ch19.qmd` PS 19.4 Prob. 11 | Renamed & Visually Verified |
| Ch 19 | Fig. 439. Team Project 20: Bezier curves | `whole_book.pdf` p. 853 | `images/chapter19/fig-19-439.png` | `ch19.qmd` PS 19.4 Prob. 20 | Renamed & Visually Verified |
| Ch 19 | Fig. 440. Geometric interpretation of integral | `whole_book.pdf` p. 854 | `images/chapter19/fig-19-440.png` | `ch19.qmd` Sec 19.5 | Renamed & Visually Verified |
| Ch 19 | Fig. 441. Rectangular rule | `whole_book.pdf` p. 854 | `images/chapter19/fig-19-441.png` | `ch19.qmd` Sec 19.5 | Renamed & Visually Verified |
| Ch 19 | Fig. 442. Trapezoidal rule | `whole_book.pdf` p. 854 | `images/chapter19/fig-19-442.png` | `ch19.qmd` Sec 19.5 | Renamed & Visually Verified |
| Ch 19 | Fig. 443. Simpson's rule | `whole_book.pdf` p. 857 | `images/chapter19/fig-19-443.png` | `ch19.qmd` Sec 19.5 | Renamed & Visually Verified |
| Ch 19 | Fig. 444. Adaptive integration in Example 6 | `whole_book.pdf` p. 862 | `images/chapter19/fig-19-444.png` | `ch19.qmd` Sec 19.5 Ex. 6 | Renamed & Visually Verified |
| Ch 19 | Romberg integration tableau | `whole_book.pdf` p. 866 | `images/chapter19/fig-19-romberg.png` | `ch19.qmd` PS 19.5 Prob. 26 | Renamed & Visually Verified |

### Chapter 23 (85 fixed: 30 reused + 55 newly extracted)
| Chapter | Textbook Figure | PDF Page | Image Filename | QMD Location | Verification Status |
|---|---|---|---|---|---|
| Ch 23 | Fig. 477–Fig. 506 (30 numbered figures) | `whole_book.pdf` pp. 997–1030 | `images/chapter23/fig-23-477.png`–`fig-23-506.png` | `ch23.qmd` L45–L1154 | Remapped & Visually Verified |
| Ch 23 | Examples 1, 2, 3 (3 graphs) | `whole_book.pdf` p. 999 | `images/chapter23/fig-23-ex1.png`–`ex3.png` | `ch23.qmd` L100–L144 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.1 Probs. 8–13 (6 graphs) | `whole_book.pdf` p. 1000 | `images/chapter23/fig-23-05.png`–`10.png` | `ch23.qmd` L185–L190 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.2 Probs. 1–4 (4 graphs) | `whole_book.pdf` p. 1005 | `images/chapter23/fig-23-13.png`–`16.png` | `ch23.qmd` L365–L368 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.3 Probs. 4–9 (6 graphs) | `whole_book.pdf` pp. 1009–1010 | `images/chapter23/fig-23-23.png`–`28.png` | `ch23.qmd` L503–L508 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.4 Probs. 1–6 (6 graphs) | `whole_book.pdf` p. 1013 | `images/chapter23/fig-23-32.png`–`37.png` | `ch23.qmd` L609–L614 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.5 Probs. 6–9 (4 graphs) | `whole_book.pdf` pp. 1016–1017 | `images/chapter23/fig-23-39.png`–`42.png` | `ch23.qmd` L729–L732 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.6 Probs. 12–15, 17, 19 (6 networks) | `whole_book.pdf` p. 1023 | `images/chapter23/fig-23-50.png`–`55.png` | `ch23.qmd` L939–L955 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.7 Prob. 9 (1 network) | `whole_book.pdf` p. 1026 | `images/chapter23/fig-23-58.png` | `ch23.qmd` L1067 | Extracted 300 DPI & Verified |
| Ch 23 | PS 23.8 Probs. 1–7, 10–12 (10 graphs) | `whole_book.pdf` p. 1031 | `images/chapter23/fig-23-64.png`–`73.png` | `ch23.qmd` L1177–L1193 | Extracted 300 DPI & Verified |
| Ch 23 | Ch 23 Review Probs. 11–13, 18–20, 22–24 (9 graphs) | `whole_book.pdf` pp. 1032–1033 | `images/chapter23/fig-23-74.png`–`82.png` | `ch23.qmd` L1240–L1293 | Extracted 300 DPI & Verified |

### Chapter 24 (20 fixed: 19 reused + 1 newly extracted)
| Chapter | Textbook Figure | PDF Page | Image Filename | QMD Location | Verification Status |
|---|---|---|---|---|---|
| Ch 24 | Fig. 507–Fig. 511 | `whole_book.pdf` pp. 1038–1043 | `images/chapter24/fig-24-507.png`–`511.png` | `ch24.qmd` L64–L247 | Remapped & Visually Verified |
| Ch 24 | Venn diagram for Problem 15 | `whole_book.pdf` p. 1044 | `images/chapter24/fig-24-p15.png` | `ch24.qmd` L283 | Extracted 300 DPI & Verified |
| Ch 24 | Fig. 512–Fig. 525 | `whole_book.pdf` pp. 1046–1085 | `images/chapter24/fig-24-512.png`–`525.png` | `ch24.qmd` Sec 24.3–24.9 | Remapped & Visually Verified |

### Chapter 25 (19 fixed: 18 remapped + 1 renamed & reused)
| Chapter | Textbook Figure | PDF Page | Image Filename | QMD Location | Verification Status |
|---|---|---|---|---|---|
| Ch 25 | Fig. 526–Fig. 543 | `whole_book.pdf` pp. 1094–1130 | `images/chapter25/fig-25-526.png`–`543.png` | `ch25.qmd` Sec 25.3–25.9 | Remapped & Visually Verified |
| Ch 25 | Fig. 544. Correlation coefficient samples | `whole_book.pdf` p. 1134 | `images/chapter25/fig-25-544.png` (from `swappy-20260622_164537.png`) | `ch25.qmd` Sec 25.9 | Renamed & Visually Verified |
