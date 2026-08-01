from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent

scripts = [
    "prep_photo.py",
    "make_ascii_svg.py",
    "make_info_card.py",
    "fetch_contributions.py",
    "render_heatmap_svg.py"
]

for script in scripts:
    path = ROOT / "scripts" / script

    if path.exists():
        print(f"Running {script}")
        subprocess.run([sys.executable, str(path)])
    else:
        print(f"{script} not found")

print("Build Complete!")