#!/usr/bin/env python3
"""リポジトリと実働側（~/workspace/custom-*）の間で道具を同期する。

  sync.py           リポジトリ → 実働側（配置）
  sync.py --check   差分を表示するだけ（書き込まない）。差分があれば終了コード1
  sync.py --import  実働側 → リポジトリ（実働側で直した内容の取り込み）

文書内の相対リンクは、置き場所に合わせて書き換える
（リポジトリ: connectors/ skills/、実働側: custom-connectors/ custom-skills/）。
実行時の入出力ファイル（args-*.json 等）とキャッシュは同期しない。
"""

import argparse
import filecmp
import os
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WORKSPACE = Path(os.environ.get("MUSE_WORKSPACE", Path.home() / "workspace"))

# (リポジトリ側, 実働側)
SKILLS = [
    "x_post_fetch",
    "podcast_quality_gate",
    "rendered_media_quality_gate",
    "verify_rendered_site",
    "verify_connector_steps_live",
    "scheduled_job_duty_audit",
    "name_lead_after_audit",
]
PAIRS = [
    (REPO / "connectors" / "custom.x_thread", WORKSPACE / "custom-connectors" / "custom.x_thread"),
] + [(REPO / "skills" / s, WORKSPACE / "custom-skills" / s) for s in SKILLS]

LINK_REWRITES_TO_WORKSPACE = [
    ("../../skills/", "../../custom-skills/"),
    ("../../connectors/", "../../custom-connectors/"),
]
LINK_REWRITES_TO_REPO = [(b, a) for a, b in LINK_REWRITES_TO_WORKSPACE]

SKIP_NAMES = {".write-lock", "__pycache__"}
SKIP_SUFFIXES = {".pyc"}


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if any(part in SKIP_NAMES for part in rel.parts):
            continue
        if path.suffix in SKIP_SUFFIXES:
            continue
        if path.name.startswith("args-") and path.suffix == ".json":
            continue
        yield rel


def transformed(data: bytes, rewrites) -> bytes:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    for a, b in rewrites:
        text = text.replace(a, b)
    return text.encode("utf-8")


def strip_skill_improvement(data: bytes) -> bytes:
    """skill.yaml の skill_improvement（実働側の自己改善メタデータ、証拠ハンドル含む）は公開側へ持ち込まない。"""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return data
    i = text.find("skill_improvement:")
    if i == -1:
        return data
    return (text[:i].rstrip() + "\n").encode("utf-8")


def preserve_skill_improvement(data: bytes, dst: Path) -> bytes:
    """配置時に、実働側 skill.yaml の skill_improvement を消さずに残す。"""
    if not dst.exists():
        return data
    try:
        old = dst.read_text(encoding="utf-8")
        text = data.decode("utf-8")
    except (UnicodeDecodeError, OSError):
        return data
    i = old.find("skill_improvement:")
    if i == -1 or "skill_improvement:" in text:
        return data
    return (text.rstrip() + "\n" + old[i:]).encode("utf-8")


def sync(src: Path, dst: Path, rewrites, check_only: bool, importing: bool = False) -> list[str]:
    diffs = []
    if not src.exists():
        return [f"missing source: {src}"]
    for rel in iter_files(src):
        s = src / rel
        d = dst / rel
        data = transformed(s.read_bytes(), rewrites)
        if rel.name == "skill.yaml":
            data = strip_skill_improvement(data) if importing else preserve_skill_improvement(data, d)
        if d.exists() and d.read_bytes() == data:
            continue
        diffs.append(f"{s} -> {d}")
        if not check_only:
            d.parent.mkdir(parents=True, exist_ok=True)
            d.write_bytes(data)
            shutil.copymode(s, d)
    return diffs


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="差分表示のみ")
    ap.add_argument("--import", dest="import_", action="store_true", help="実働側から取り込む")
    args = ap.parse_args()

    all_diffs = []
    for repo_dir, ws_dir in PAIRS:
        if args.import_:
            all_diffs += sync(ws_dir, repo_dir, LINK_REWRITES_TO_REPO, args.check, importing=True)
        else:
            all_diffs += sync(repo_dir, ws_dir, LINK_REWRITES_TO_WORKSPACE, args.check)

    if all_diffs:
        print("\n".join(all_diffs))
        if args.check:
            return 1
        print(f"{len(all_diffs)} file(s) synced")
    else:
        print("in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
