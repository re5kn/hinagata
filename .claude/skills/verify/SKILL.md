---
name: verify
description: 変更を、利用者と同じように実際にコマンドを起動して確かめるときに使う。fresh clone・画面なし・テストデータのみで動く手順。
---

# verify: 実際に動かして確かめる

クラウドセッションでも動くよう、fresh clone から画面なしで行う。本物の秘密情報は使わない。

## 1. 入れる

```bash
uv sync --locked
```

## 2. 起動する

```bash
uv run app greet Alice
# 期待: Hello, Alice!（終了コード 0）
```

## 3. 変更した部分を通す

変更したサブコマンドや関数を、実際の入力で1回以上呼ぶ。出力をそのまま報告に貼る。

## 4. 失敗するはずの入力を試す

```bash
uv run app greet "  "; echo "exit=$?"
# 期待: stderr に "error: name must not be empty"、exit=2
```

新しく入れた入力チェックがあれば、それを破る入力も1つ試す。

## 5. まとめて確かめる

```bash
bash scripts/check.sh
```

## 報告に書くこと

- 実行したコマンドと、その出力（成功例と失敗例の両方）
- 遅い、または結果が不安定な手順があれば、その手順名
