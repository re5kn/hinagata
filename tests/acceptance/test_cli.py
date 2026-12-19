"""受け入れテスト。利用者と同じようにコマンドを実際に起動して確かめる。

このディレクトリは .claude/settings.json の deny で Claude から編集できない。
変更するときは人がレビューしてから入れる。
"""

import subprocess
import sys


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "app.cli", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_greet_prints_message():
    result = run("greet", "Alice")
    assert result.returncode == 0
    assert result.stdout.strip() == "Hello, Alice!"


def test_blank_name_fails_with_message():
    result = run("greet", "  ")
    assert result.returncode == 2
    assert "must not be empty" in result.stderr
