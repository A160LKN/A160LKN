#!/usr/bin/env python3
"""Общий код в проектах не должен молча расходиться.

Список популярных паролей скопирован между проектами: так каждый репозиторий можно клонировать и запустить
отдельно. Цена копий — исправление легко внести в одну и забыть в другой. Скрипт сравнивает копии и падает,
если они разошлись.

    python3 scripts/check-shared.py              # файлы из ветки main на GitHub
    python3 scripts/check-shared.py --local ..   # рабочие копии рядом: ../shop-api, ../kassa-api
"""
from __future__ import annotations

import argparse
import difflib
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

OWNER = "A160LKN"

CHECKS = [
    {
        "name": "Список популярных паролей — одинаковый в Python и TypeScript",
        "files": ["shop-api:app/routers/auth.py", "kassa-api:src/lib/security.ts"],
    },
]


def fetch(spec: str, local: Path | None) -> str:
    repo, path = spec.split(":", 1)
    if local is not None:
        return (local / repo / path).read_text(encoding="utf-8")
    url = f"https://raw.githubusercontent.com/{OWNER}/{repo}/main/{path}"
    request = urllib.request.Request(url, headers={"User-Agent": "shared-code-check"})
    for pause in (2, 5, 10, None):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:  # noqa: S310 — адрес собран из констант
                return response.read().decode("utf-8")
        except urllib.error.URLError as exc:
            # Сбой GitHub (5xx, обрыв сети) — не расхождение копий: повторить. 404 и другие ответы — сразу наружу
            if pause is None or (isinstance(exc, urllib.error.HTTPError) and exc.code < 500):
                raise
            time.sleep(pause)
    raise AssertionError("недостижимо")


def password_list(source: str) -> list[str]:
    """Пароли из COMMON_PASSWORDS = {...} в Python или new Set([...]) в TypeScript."""
    match = re.search(r"COMMON_PASSWORDS\s*=\s*(?:new Set\(\[|\{)(.*?)(?:\]\)|\})", source, re.S)
    return sorted(re.findall(r"""["']([^"']+)["']""", match.group(1))) if match else ["<COMMON_PASSWORDS не найден>"]


def summary(line: str) -> None:
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if path:
        with open(path, "a", encoding="utf-8") as out:
            out.write(line + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--local", type=Path, help="папка, где рядом лежат клоны проектов")
    args = parser.parse_args()

    failed = 0
    summary("| Общий код | Результат |\n| --- | --- |")
    for check in CHECKS:
        first, *others = check["files"]
        try:
            base = password_list(fetch(first, args.local))
            diffs = []
            for spec in others:
                other = password_list(fetch(spec, args.local))
                if other != base:
                    diffs.append("\n".join(difflib.unified_diff(base, other, first, spec, lineterm="")))
        except OSError as exc:
            diffs = [f"не удалось прочитать: {exc}"]
        if diffs:
            failed += 1
            print(f"::error title=Общий код разошёлся::{check['name']}")
            print("\n".join(diffs), "\n")
            summary(f"| {check['name']} | ❌ разошёлся |")
        else:
            print(f"✅ {check['name']}")
            summary(f"| {check['name']} | ✅ |")
    if failed:
        print(f"\nРазошлось: {failed}. Перенесите исправление во все копии — или уберите файл из CHECKS, "
              "если различие задумано.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
