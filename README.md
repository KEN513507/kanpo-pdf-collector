# kanpo-pdf-collector

官報に掲載された決算公告のPDF URLを自動収集するツールです。  
**このリポジトリの内容・利用方法・注意点をまとめています。**

---

## このリポジトリでできること

- ✅ 官報サイトから決算公告セクションを取得
- ✅ HTMLから決算公告のPDF URLを抽出
- ✅ メタ情報（タイトル、日付、URL）をJSON化
- ✅ GitHub Actionsで毎日自動実行

**このリポジトリでは行わないこと**

- ❌ PDFの解析・読み込み
- ❌ 財務数値の抽出
- ❌ 財務分析・評価・判定
- ❌ データの加工・変換（URL取得以外）

---

## 出力例

```json
[
    {
        "title": "決算公告（株式会社ABC）",
        "url": "https://kanpo.go.jp/pdf/2025-01-15_001.pdf",
        "date": "2025-01-15"
    },
    {
        "title": "決算公告（株式会社DEF）",
        "url": "https://kanpo.go.jp/pdf/2025-01-15_002.pdf",
        "date": "2025-01-15"
    }
]
```

---

## クイックスタート

### ローカル実行

1. 仮想環境の作成  
     ```sh
     python -m venv venv
     source venv/bin/activate # Windows: venv\Scripts\activate
     ```

2. 依存パッケージのインストール  
     ```sh
     pip install -r requirements.txt
     ```

3. 実行  
     ```sh
     python fetch_kanpo.py
     ```

- 出力：`output/kanpo_pdfs.json`

### GitHub Actions

リポジトリをフォークすると、毎日00:00 UTC（9:00 JST）に自動実行されます。

---

## ファイル構成

```
kanpo-pdf-collector/
├── README.md                # このファイル
├── requirements.txt         # Python依存関係
├── fetch_kanpo.py           # メイン処理
├── config.py                # 設定
├── output/
│   └── kanpo_pdfs.json      # 出力JSON（自動生成）
└── .github/
        └── workflows/
                └── fetch-kanpo-daily.yml # GitHub Actions設定
```

---

## 技術スタック

- **言語**：Python 3.11+
- **ライブラリ**：requests, beautifulsoup4
- **CI/CD**：GitHub Actions
- **実行環境**：ubuntu-latest（無料枠）

---

## 注意事項

- **取得対象**：官報に既に公開されている情報のみ
- **利用目的**：個人利用・学習用を想定
- **更新頻度**：毎日1回（00:00 UTC）
- **データ保有期間**：リポジトリのcommit履歴に従う

---

## トラブルシューティング

### Q: PDFが取得されない
A: 官報サイトのHTML構造が変更された可能性があります。Issueを作成してください。

### Q: 特定日付の官報を取得したい
A: `config.py`で`TARGET_DATE`を指定してください。

### Q: 過去データも欲しい
A: `--backfill`フラグで90日分を遡って取得可能です（別実装）。

---

## ライセンス

MIT License

---

## 参考

- [官報発行サイト](https://www.kanpo.go.jp)
- [GitHub Actions Documentation](https://docs.github.com/actions)