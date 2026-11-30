#!/usr/bin/env python3
"""Сборка пакета модуля MajorDoMo «megad».

Создаёт архивы dist/majordomo-megad-v<version>.tar.gz и .zip,
включая каталоги modules, templates, scripts, img и файлы модуля.
"""

import json
import tarfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def collect_files():
    files = []
    for folder in ("modules", "templates", "scripts", "img"):
        for item in sorted((ROOT / folder).rglob("*")):
            if item.is_file():
                files.append(item.relative_to(ROOT))
    for name in ("megad.php", "modinfo.json", "module.xml", "README.md"):
        item = ROOT / name
        if item.exists():
            files.append(item)
    return files


def add_tar(tar, relative):
    parts = relative.parts
    for i in range(1, len(parts)):
        folder = "/".join(parts[:i])
        if folder not in tar.getnames():
            tar.add(ROOT.joinpath(*parts[:i]), arcname=folder, recursive=False)
    tar.add(ROOT / relative, arcname=str(relative).replace("\\", "/"))


def main():
    info = json.loads((ROOT / "modinfo.json").read_text(encoding="utf-8"))
    version = info["version"]
    DIST.mkdir(exist_ok=True)

    tar_path = DIST / f"majordomo-megad-v{version}.tar.gz"
    with tarfile.open(tar_path, "w:gz") as tar:
        for relative in collect_files():
            add_tar(tar, relative)

    zip_path = DIST / f"majordomo-megad-v{version}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for relative in collect_files():
            zf.write(ROOT / relative, str(relative).replace("\\", "/"))

    for path in (tar_path, zip_path):
        print(f"{path.name}: {path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
