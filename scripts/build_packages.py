#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def add_tree(archive: ZipFile, source: Path, *, include_root: bool) -> None:
    for path in sorted(source.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        relative = path.relative_to(source)
        arcname = Path(source.name) / relative if include_root else relative
        archive.write(path, arcname.as_posix())


def build() -> None:
    DIST.mkdir(exist_ok=True)

    aily = DIST / "ga4-reader-aily-v1.0.0.skill"
    with ZipFile(aily, "w", ZIP_DEFLATED) as archive:
        add_tree(archive, ROOT / "skills" / "ga4-reader-aily", include_root=True)

    workbuddy = DIST / "ga4-reader-workbuddy-v1.0.0.zip"
    with ZipFile(workbuddy, "w", ZIP_DEFLATED) as archive:
        add_tree(
            archive,
            ROOT / "skills" / "ga4-reader-workbuddy",
            include_root=False,
        )

    print(aily)
    print(workbuddy)


if __name__ == "__main__":
    build()
