"""Build one ZIP per skill in dist/, ready to upload in Claude (Customize > Skills > Upload a skill).
Each ZIP holds the skill folder at its top level (<skill>/SKILL.md), as Claude expects.
Run: python3 scripts/pack.py"""
import pathlib
import zipfile

root = pathlib.Path(__file__).resolve().parent.parent
dist = root / "dist"
dist.mkdir(exist_ok=True)
for old in dist.glob("*.zip"):
    old.unlink()
count = 0
for skill in sorted((root / "skills").iterdir()):
    if not (skill / "SKILL.md").exists():
        continue
    out = dist / f"{skill.name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            if f.is_file():
                z.write(f, pathlib.Path(skill.name) / f.relative_to(skill))
    count += 1
print(f"Packed {count} skills into {dist}")
