"""Best One Line of Python — csv2json in a single line.

Writes one line of Python to /output/entry.txt. The line converts CSV on
stdin to JSON: csv.DictReader already yields dicts keyed by the header row,
so json.dumps does the rest. Stdlib only, no network, no dependencies.
"""

import os

LINE = "import json,csv,sys;print(json.dumps(list(csv.DictReader(sys.stdin)),indent=2))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
