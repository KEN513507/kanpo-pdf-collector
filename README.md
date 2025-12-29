# 官報「会社決算公告」PDF自動収集システム

## 概要
官報に掲載された会社決算公告PDFのURLを自動収集するPythonツールです。
- 特定日付の決算公告PDF取得
- 過去遡行バッチモード（0件の日は正常扱い）
- 出力はJSON形式

---

## 使い方

### 1. 仮想環境の作成
```sh
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. 依存パッケージのインストール
```sh
pip install -r requirements.txt
```

### 3. 実行例
```sh
# 特定日
python fetch_kanpo.py --date 20251225

# バッチモード（30日遡行）
python fetch_kanpo.py --date 20251225 --batch --max-days 30
```

---

## 出力例
```json
{
  "date": "20251225",
  "count": 1,
  "results": [
    {
      "source_page": "https://www.kanpo.go.jp/20251225/20251225g00284/20251225g002840144f.html",
      "pdf_url": "https://www.kanpo.go.jp/20251225/20251225g00284/pdf/20251225g002840144.pdf"
    }
  ]
}
```

---

## システム要件
- Python 3.8+
- requests
- beautifulsoup4

---

## 設計・運用方針
- 0件の日はエラーではなく正常状態
- 官報HTML構造の変化に強いDOM解析
- 取得対象は官報に既に公開されている情報のみ

---

## 注意事項
- 官報未発行日は404となります
- 決算公告は毎日存在するとは限りません
- PDF内容の解析・財務分析等は行いません
- 個人利用・学習用を想定

---

## ファイル構成
```
kanpo-pdf-collector/
├── README.md
├── requirements.txt
├── fetch_kanpo.py
├── .gitignore
└── ...
```

---

## ライセンス
MIT License

---

## 参考
- [官報発行サイト](https://www.kanpo.go.jp)
- [GitHub Actions Documentation](https://docs.github.com/actions)
