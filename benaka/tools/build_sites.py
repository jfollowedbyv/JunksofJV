"""Build the five designs.
  python tools/build_sites.py               all five into sites/<design>/
  python tools/build_sites.py --export arc  one design, ready to upload, into dist/ (clean URLs, no review bar)
"""
import importlib
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sites import base, content as C  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DESIGNS = ["arc", "orbit", "current", "panel", "volt"]


def write(design, out, export):
    d = importlib.import_module(f"sites.{design}")
    for key, _, folder in C.NAV:
        p = base.Page(d, key, export)
        f = out / folder / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(base.shell(p, d.PAGES[key](p)), encoding="utf-8")
    shutil.copy(ROOT / "tools" / "sites" / f"{design}.css", out / "style.css")


if __name__ == "__main__":
    for f in ("base.css", "base.js", "review.js"):
        shutil.copy(ROOT / "tools" / "sites" / f, ROOT / "sites" / "assets" / f)
    if "--export" in sys.argv:
        name = sys.argv[sys.argv.index("--export") + 1]
        dist = ROOT / "dist"
        write(name, dist, True)
        shutil.copytree(ROOT / "sites" / "assets", dist / "assets", dirs_exist_ok=True, ignore=shutil.ignore_patterns("review.js"))
        print("exported", name, "to dist/")
    else:
        for name in [a for a in sys.argv[1:] if a in DESIGNS] or DESIGNS:
            if (ROOT / "tools" / "sites" / f"{name}.py").exists():
                write(name, ROOT / "sites" / name, False)
                print("built", name)
