#!/usr/bin/env python3
"""リポジトリ内に認証情報らしき値が混ざっていないか粗く検査する。

単語としての token / password 等は文書に普通に出てくるので対象にしない。
値の形（長い英数字列を代入している、既知の接頭辞、秘密鍵ブロック）だけを見る。
"""

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

PATTERNS = [
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\b(?:ghp|gho|github_pat)_[A-Za-z0-9_]{20,}"),
    re.compile(r"\bsk-[A-Za-z0-9]{20,}"),
    re.compile(r"\bAIza[A-Za-z0-9_-]{30,}"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(
        r"(?i)(?:api[_-]?key|secret|password|access[_-]?token|bearer)\s*[:=]\s*['\"][A-Za-z0-9_.\-]{16,}['\"]"
    ),
]

SKIP_DIRS = {".git", "__pycache__"}


def main() -> int:
    hits = []
    for path in sorted(REPO.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path == Path(__file__).resolve():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for i, line in enumerate(text.splitlines(), 1):
            for pat in PATTERNS:
                if pat.search(line):
                    hits.append(f"{path.relative_to(REPO)}:{i}")
                    break
    if hits:
        print("secret-like values found:")
        print("\n".join(hits))
        return 1
    print("no secret-like values")
    return 0


if __name__ == "__main__":
    sys.exit(main())
