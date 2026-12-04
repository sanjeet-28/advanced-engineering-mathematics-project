"""Validate all Quarto cross-references, target IDs, and rendered HTML hyperlinks."""
import os
import re
from collections import defaultdict
from urllib.parse import unquote

VALID_PREFIXES = ("sec-", "fig-", "eq-", "tbl-", "thm-", "lem-", "cor-", "prp-", "cnj-", "def-", "exm-", "exr-", "lst-", "alg-", "rem-", "part-")
QMD_FILES = ["index.qmd", "partE.qmd"] + [f"chapters/ch{n}.qmd" for n in range(1, 26)]


def audit_qmd():
    targets = defaultdict(list)
    for f in QMD_FILES:
        for i, line in enumerate(open(f, encoding="utf-8").read().splitlines(), 1):
            for m in re.finditer(r'\{#([A-Za-z0-9_:-]+)', line):
                targets[m.group(1)].append((f, i))

    dups = {k: v for k, v in targets.items() if len(v) > 1}
    bad_ch_targets = [k for k in targets if k.startswith("ch-")]
    bad_prefix_targets = [k for k in targets if not k.startswith(VALID_PREFIXES)]

    total_refs = 0
    unresolved = defaultdict(list)
    ch_refs = []
    math_refs = []

    for f in QMD_FILES:
        txt = open(f, encoding="utf-8").read()
        parts = txt.split("$$")
        for idx, blk in enumerate(parts):
            in_display_math = (idx % 2 == 1)
            for m in re.finditer(r'(?<![A-Za-z0-9_\\])@((?:sec|ch|fig|eq|tbl|thm|def|exm|exr)-[A-Za-z0-9_-]*)', blk):
                ref = m.group(1)
                total_refs += 1
                if ref.startswith("ch-"):
                    ch_refs.append((f, ref))
                if ref not in targets:
                    unresolved[ref].append(f)
                if in_display_math:
                    math_refs.append((f, ref))

    print("=== QMD CROSS-REFERENCE AUDIT ===")
    print(f"Total unique target IDs: {len(targets)}")
    print(f"Total @cross-references: {total_refs}")
    print(f"Duplicate target IDs: {len(dups)}")
    print(f"#ch-* target IDs: {len(bad_ch_targets)}")
    print(f"@ch-* references: {len(ch_refs)}")
    print(f"Unresolved @refs: {len(unresolved)} -> {dict(unresolved)}")
    print(f"@refs inside display math ($$): {len(math_refs)}")
    if bad_prefix_targets:
        print(f"Non-standard target prefixes ({len(bad_prefix_targets)}): {bad_prefix_targets[:10]}")

    assert not dups, f"Duplicate IDs: {list(dups.keys())}"
    assert not bad_ch_targets, f"#ch-* targets remain: {bad_ch_targets}"
    assert not ch_refs, f"@ch-* refs remain: {ch_refs}"
    assert not unresolved, f"Unresolved @refs: {dict(unresolved)}"
    assert not math_refs, f"Math-mode @refs: {math_refs}"


def audit_html():
    html_files = ["_book/index.html", "_book/partE.html"] + [f"_book/chapters/ch{n}.html" for n in range(1, 26)]
    ids_by_file = {}
    for hf in html_files:
        ht = open(hf, encoding="utf-8").read()
        ids_by_file[os.path.normpath(hf)] = set(re.findall(r'\bid=["\']([^"\']+)["\']', ht))

    unres_spans = 0
    raw_ats = []
    broken_links = []
    total_xref_links = 0

    for hf in html_files:
        ht = open(hf, encoding="utf-8").read()
        unres_spans += len(re.findall(r'quarto-unresolved-ref', ht))
        for m in re.finditer(r'(?<![A-Za-z0-9_])@(?:sec|ch|fig|eq|tbl|thm|def|exm)-[A-Za-z0-9_-]+', ht):
            raw_ats.append((hf, m.group(0)))

        hdir = os.path.dirname(hf)
        for m in re.finditer(r'<a\b([^>]*\bclass=["\'][^"\']*quarto-xref[^"\']*["\'][^>]*)>', ht):
            hm = re.search(r'\bhref=["\']([^"\']+)["\']', m.group(1))
            if not hm:
                continue
            total_xref_links += 1
            href = unquote(hm.group(1))
            if "#" in href:
                page_part, frag = href.split("#", 1)
                target_hf = os.path.normpath(os.path.join(hdir, page_part)) if page_part else os.path.normpath(hf)
                if target_hf not in ids_by_file or frag not in ids_by_file[target_hf]:
                    broken_links.append((hf, href))

    print("\n=== RENDERED HTML AUDIT ===")
    print(f"HTML files checked: {len(html_files)}")
    print(f"Total quarto-xref hyperlinks: {total_xref_links}")
    print(f"quarto-unresolved-ref spans: {unres_spans}")
    print(f"Raw @ref strings in HTML: {len(raw_ats)} -> {raw_ats[:10]}")
    print(f"Broken quarto-xref destinations: {len(broken_links)} -> {broken_links[:10]}")
    assert unres_spans == 0, f"Unresolved spans in HTML: {unres_spans}"
    assert not raw_ats, f"Raw @refs in HTML: {raw_ats[:10]}"
    assert not broken_links, f"Broken xref destinations: {broken_links[:10]}"
    print("ALL QMD AND HTML CROSS-REFERENCE CHECKS PASSED!")


if __name__ == "__main__":
    audit_qmd()
    if os.path.exists("_book/index.html"):
        audit_html()
