# トーナメント大会の使用率計算ツール

## 概要
トーナメント形式の大会を勝ち進むにつれて使用率(usage)がどう変化するかを計算。使用率のベクトル列(usage dynamics)として記録し、棒グラフとしてPNG画像で出力。

## インストール
リポジトリをクローンし、依存関係をインストール:

```bash
uv sync
```

## 使用方法
グラフ作成を実行:

```bash
uv run src/main.py
```

テストを実行:

```bash
uv run pytest
```

## 入出力
データは `data/{pool_id}/` フォルダで管理。

- 入力: `win_prob.json` (利得行列) と `usage/{usage_key}.json` (使用率)
- 出力: グラフ画像をPNGで `data/{pool_id}/output/` に保存
