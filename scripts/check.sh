#!/bin/bash
# リント、フォーマット、テスト、ビルドをまとめた検証スクリプト。
# CI と Stop フックの両方がこれを呼ぶ。合否は終了コードで返す（0 = 合格）。
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== uv sync"
uv sync --locked --quiet

echo "== ruff check"
uv run --locked ruff check .

echo "== ruff format --check"
uv run --locked ruff format --check .

echo "== pytest"
uv run --locked pytest

echo "== build"
out="$(mktemp -d)"
uv build --quiet --out-dir "$out"
rm -rf "$out"

echo "All checks passed"
