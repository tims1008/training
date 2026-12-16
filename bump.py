#!/usr/bin/env python3
"""Setzt BUILD in index.html auf einen Hash des uebrigen Dateiinhalts.
Vor jedem Commit laufen lassen - dann kann kein Bumpen vergessen werden."""
import hashlib, re, pathlib
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text(encoding="utf-8")
blank = re.sub(r'var BUILD="[^"]*"', 'var BUILD=""', s, count=1)
h = hashlib.sha1(blank.encode("utf-8")).hexdigest()[:10]
new, k = re.subn(r'var BUILD="[^"]*"', 'var BUILD="%s"' % h, s, count=1)
assert k == 1, "BUILD-Zeile nicht gefunden"
if new != s:
    p.write_text(new, encoding="utf-8")
print("BUILD =", h)
