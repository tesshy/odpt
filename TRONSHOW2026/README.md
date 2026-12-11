# TRONSHOW 2026 公共交通オープンデータコンテストデータの使い方

2026年12月11日 15:45〜16:15 の講演資料とデモです。

- [TRONSHOW2026.pdf](TRONSHOW2026.pdf)：スライド（28枚）
- [demo/](demo/)：講演で動かすJupyter Notebook一式（DuckDB＋uv）。使い方は [demo/README.md](demo/README.md)

```
cd demo
uv sync
uv run jupyter lab
```

最初に `00_データ取得.ipynb` を実行すると、使うデータが `demo/data/` に保存されます（データ本体はこのリポジトリには入れていません）。
