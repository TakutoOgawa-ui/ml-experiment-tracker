# ML実験トラッカー

MLモデルの実験結果を記録・比較・可視化するツール。

## 機能
- 実験名・モデル・パラメータ・メトリクスをJSON形式で記録
- StreamlitによるWeb UIで棒グラフ比較
- CLIからも操作可能

## 使い方

### Web UI起動
```bash
streamlit run app.py
```

### CLIで記録
```bash
python cli.py log --name "実験名" --model "RandomForest" \
  --metrics '{"accuracy": 0.85}'

python cli.py list
```

## 技術スタック
Python / Streamlit / pandas / matplotlib
