import sys
with open(sys.argv[1], encoding="utf-8") as fh:
    for idx, raw in enumerate(fh, 1):
        line = raw.strip()
        if not line or line.startswith("#") or not line.startswith("- "): continue
        pkg = line[2:].strip()
        if "==" not in pkg:
            print(f"{idx}\t{pkg}\tunpinned")