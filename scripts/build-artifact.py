"""Copy data/*.json into the artifact folder with locally stored, resized crests."""
import json, os, sys, subprocess
from PIL import Image
out = sys.argv[1]
os.makedirs(f"{out}/crests", exist_ok=True); os.makedirs(f"{out}/data", exist_ok=True)
for c in ["ucl", "uel", "uecl"]:
    d = json.load(open(f"data/{c}.json"))
    for t in d["teams"]:
        fn = f"crests/e{t['id']}.png"; p = f"{out}/{fn}"
        if not os.path.exists(p) and t.get("crest"):
            if subprocess.run(["curl", "-sSfL", "-o", p, t["crest"]]).returncode == 0:
                im = Image.open(p).convert("RGBA"); im.thumbnail((96, 96)); im.save(p, optimize=True)
        if os.path.exists(p): t["crest"] = fn
    json.dump(d, open(f"{out}/data/{c}.json", "w"))
print("ok")
