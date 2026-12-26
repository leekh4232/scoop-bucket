"""bucket/의 앱마다 GitHub의 최신 릴리스를 보고 version, url, hash를 고친다.

한 앱이라도 읽지 못하거나 릴리스 파일이 없으면 그 앱은 그대로 두고, 나머지를 고친 뒤 실패로 끝난다.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

BUCKET = Path(__file__).resolve().parents[2] / "bucket"


def latest(repo):
    command = ["gh", "api", f"repos/{repo}/releases/latest"]
    release = json.loads(subprocess.run(command, check=True, capture_output=True, text=True).stdout)
    version = release["tag_name"].removeprefix("v")
    if not re.fullmatch(r"\d+(\.\d+)+", version):
        raise ValueError(f"버전 형식이 이상함: {version}")
    return version, {asset["name"]: asset["digest"] for asset in release["assets"]}


def update(path):
    manifest = json.loads(path.read_text(encoding="utf-8"))
    version, digests = latest(manifest["checkver"]["github"].removeprefix("https://github.com/"))
    if version == manifest["version"]:
        return
    manifest["version"] = version
    for arch, template in manifest["autoupdate"]["architecture"].items():
        url = template["url"].replace("$version", version)
        # '#/이름'은 Scoop이 저장할 파일 이름이다.
        name = url.partition("#")[0].rpartition("/")[2]
        value = digests[name].removeprefix("sha256:")
        if not re.fullmatch(r"[0-9a-f]{64}", value):
            raise ValueError(f"SHA-256 형식이 이상함: {name}")
        manifest["architecture"][arch] = {"url": url, "hash": value}
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
    print(f"{path.stem} {version}")


failed = False
for path in sorted(BUCKET.glob("*.json")):
    try:
        update(path)
    except Exception as error:
        failed = True
        print(f"::error::{path.stem}: {error!r}")
sys.exit(failed)
