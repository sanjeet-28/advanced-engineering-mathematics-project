"""Validate all Markdown image references across chapters/ch1.qmd..ch25.qmd."""
import os
import re
from collections import defaultdict
from PIL import Image


def extract_md_images(text: str):
    """Extract (caption, path, attrs) tuples, supporting nested [...] in captions."""
    results = []
    i = 0
    n = len(text)
    while i < n:
        if text[i:i+2] == '![':
            depth = 1
            j = i + 2
            while j < n and depth > 0:
                if text[j] == '[':
                    depth += 1
                elif text[j] == ']':
                    depth -= 1
                j += 1
            if depth == 0 and j < n and text[j] == '(':
                k = text.find(')', j + 1)
                if k != -1:
                    caption = text[i+2:j-1]
                    path = text[j+1:k].strip()
                    attrs = ''
                    if k + 1 < n and text[k+1] == '{':
                        m = text.find('}', k + 2)
                        if m != -1:
                            attrs = text[k+1:m+1]
                    results.append((caption, path, attrs))
                    i = k + 1
                    continue
        i += 1
    return results


def main():
    total_refs = 0
    broken_by_ch = defaultdict(list)
    dup_by_ch = defaultdict(list)
    referenced_files = set()

    for ch in range(1, 26):
        qpath = f'chapters/ch{ch}.qmd'
        txt = open(qpath, encoding='utf-8').read()
        refs = extract_md_images(txt)
        total_refs += len(refs)
        seen = defaultdict(int)
        for cap, path, attrs in refs:
            seen[path] += 1
            resolved = os.path.normpath(os.path.join('chapters', path)).replace('\\', '/')
            if not os.path.exists(resolved):
                broken_by_ch[ch].append((cap, path))
            else:
                referenced_files.add(resolved)
                with Image.open(resolved) as im:
                    im.verify()
            if 'cover.png' in path or path.startswith('../images/fig-'):
                broken_by_ch[ch].append((cap, f'SUSPICIOUS PATH: {path}'))
        for p, cnt in seen.items():
            if cnt > 1:
                dup_by_ch[ch].append((p, cnt))

    all_disk = set()
    for root, _, files in os.walk('images'):
        for f in files:
            all_disk.add(os.path.relpath(os.path.join(root, f), '.').replace('\\', '/'))

    unlinked = sorted(all_disk - referenced_files)
    print(f'Total image files in images/: {len(all_disk)}')
    print(f'Total image references in ch1-ch25: {total_refs}')
    print(f'Broken/suspicious chapters: {len(broken_by_ch)}')
    for ch, items in sorted(broken_by_ch.items()):
        print(f'  ch{ch}: {len(items)} issues -> {items[:5]}')
    print(f'Duplicate refs chapters: {dict(dup_by_ch)}')
    print(f'Unlinked files on disk ({len(unlinked)}):')
    for u in unlinked:
        print(f'  - {u}')

    assert not broken_by_ch, 'Broken image references found!'
    print('\nVALIDATION PASSED: 0 broken or suspicious image references!')


if __name__ == '__main__':
    main()
