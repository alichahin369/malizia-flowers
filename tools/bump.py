"""Run after editing catalog.js or config.js: bumps the ?v= numbers in index.html
so customers' browsers load the new files instead of an old saved copy."""
import re, time, pathlib
p = pathlib.Path(__file__).resolve().parent.parent / "index.html"
s = p.read_text(encoding="utf-8")
v = str(int(time.time()))
s2 = re.sub(r'\.js\?v=\d+"', f'.js?v={v}"', s)
p.write_text(s2, encoding="utf-8")
print("cache version ->", v)
