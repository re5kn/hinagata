# Claude Code ひな形（Python）

Lydia Hallie「Rethinking Claude Code best practices」（2026-12-16）に沿って、Claude に安全に作業を任せるための最小構成。

| ファイル | 役割 |
|---|---|
| `CLAUDE.md` | コードから読めないことだけ（検証コマンド、触ってはいけない場所と理由） |
| `.claude/settings.json` | 取り消せない操作と合否ファイルの編集を deny、Stop フックの登録 |
| `.claude/hooks/on-stop.sh` | クラウドセッションで check.sh が通るまで差し戻す（3回まで） |
| `.claude/skills/verify/SKILL.md` | 実際に起動して確かめる手順 |
| `scripts/check.sh` | ruff・pytest・ビルドをまとめた検証 |
| `tests/acceptance/` | 人が決める受け入れテスト（Claude は編集不可） |
| `.github/workflows/ci.yml` | すべての PR に check.sh をかける |
| `.github/CODEOWNERS` / `REVIEW.md` | 合否ファイルの所有者と、レビュアーへの指示 |
| `docs/user-settings.example.json` | 各自の `~/.claude/settings.json` に入れるオートモードとサンドボックスの例 |

## 使い方

```bash
uv sync
bash scripts/check.sh
uv run app greet Alice
```

## リポジトリに置くだけでは効かないもの

- ブランチ保護：main に「PR 必須」「CI（check）必須」「Code Owners のレビュー必須」「会話の解決必須」を設定し、管理者にも適用する。
- オートモードとサンドボックス：`docs/user-settings.example.json` を参考に各自の `~/.claude/settings.json` へ。キー名は版で変わりうるので `/doctor` と `claude auto-mode critique` で確かめる。
- クラウド実行環境：ネットワークは Limited（パッケージマネージャを許可）、セットアップスクリプトは `uv sync --locked` 程度で足りる。
