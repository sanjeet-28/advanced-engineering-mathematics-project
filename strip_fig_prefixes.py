"""Quarto post-render hook: strip duplicate 'Figure X.Y: ' prefix from <figcaption> tags."""
import os
import re

out_dir = os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "_book")
pat = re.compile(
    r'(<figcaption\b[^>]*class="[^"]*quarto-float-caption[^"]*"[^>]*>\s*)Figure(?:&nbsp;|\s)+\d+(?:\.\d+)?:\s*'
)

cleaned = 0
for root, _, files in os.walk(out_dir):
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(root, f)
            txt = open(p, encoding="utf-8").read()
            new_txt, n = pat.subn(r"\1", txt)
            if n:
                open(p, "w", encoding="utf-8").write(new_txt)
                cleaned += n

print(f"strip_fig_prefixes.py: stripped {cleaned} 'Figure X.Y:' caption prefixes in {out_dir}/")
