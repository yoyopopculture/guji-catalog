<!-- doc:README:ja -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · **日本語** · [한국어](../ko/README.md) · [English](../en/README.md) · [Français](../fr/README.md) · **[6言語対照](../../parallel/README.md)**

**利用案内** · [設計](DESIGN.md) · [データ辞書](DATA.md) · [利用条件](RIGHTS.md) · [MITライセンス](MIT.md) · [英語原文](../../../LICENSE)

<!-- content -->
# 悠遊泡泡（YoyoPop）古典籍データベース · Guji Catalog

一つの書誌から各版の制作年代、制作国、記述の根拠を調べ、デジタル資料を閲覧できます。書格の新旧両サイトの公開書誌を基に、古典籍、稿本・写本、書画、碑拓、地図、写真を収録しています。

[書格の新コレクション](https://www.shuge.org/collections/) · [書格の旧目録](https://old.shuge.org/ebooks/) · [YoyoPopで閲覧](https://culture.yoyopop.net/guji/shuge/) · [データ辞書と検証方法](DATA.md) · [データの利用条件](RIGHTS.md)

## 公開リポジトリ

[GitHub](https://github.com/yoyopopculture/guji-catalog) と [Gitee](https://gitee.com/YoyoPop/guji-catalog) に同じ書誌、版の対応情報、検索ツールを公開します。両サイトの `main` の最新コミットIDを比較できます。データの基準日とチェックサムは [snapshot.json](../../../snapshot.json) をご覧ください。

## 2026年12月27日時点の収録内容

| 区分 | 件数 | 数え方 |
| --- | ---: | --- |
| 目録項目 | 2,246 | 新目録65ページに774件、旧目録165ページに1,472件。重複を含む |
| 個別書誌 | 2,015 | 正規URLで重複を除外。新774件と旧1,464件のうち223件が共通 |
| 原資料と照合済みの書誌 | 1,970 | 各組に公開承認済みの資料が少なくとも1点。残る45件は公開書誌のみ |
| 記述グループ | 2,142 | 版と制作情報で分類。制作地または出版に関する記述は2,147件 |
| デジタル資料 | 6,589 | PDF 3,852点、JPEG 2,602点、TIFF 99点、PNG 36点 |

同じ書名でも別の書誌があります。[《史記》](https://www.shuge.org/view/song_ben_shi_ji/) の成立は前漢ですが、収録版は南宋の慶元年間の刊本です。[《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) は中国の清代と日本の江戸時代の二群に分かれます。[《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) では石窟の年代、撮影時期、写真集の出版年を区別します。

## 使い方

[books.jsonl](../../../data/books.jsonl) はUTF-8のJSONを1行1件で保存しており、そのまま読めます。Python 3.9以降の標準ライブラリだけで動きます。リポジトリのルートで次のコマンドを実行します。通信、アカウント、本番データベースは不要です。

```bash
python3 scripts/catalog.py --search 医说
python3 scripts/catalog.py --out dist
python3 scripts/explorer.py
python3 -m unittest discover -s tests
```

`make build` でも構築できます。`dist/index.html` をダブルクリックすると、オフラインで検索や版の比較ができます。通信が必要なのは出典や閲覧先を開くときだけです。表計算ソフトで `dist/bibliography.csv` を取り込む際は先頭のゼロを残すためIDを文字列にします。SQLiteでは `dist/guji.sqlite3` を開きます。

### 同じ作品の制作地を比較する

```sql
SELECT b.title, b.work_period, p.country, p.period, p.evidence
FROM books b JOIN production p ON p.book_id=b.id
WHERE b.source_title='毛诗品物图考'
ORDER BY p.country;
```

### ファイル形式別に件数と容量を集計する

```sql
SELECT format, count(*) AS files, sum(bytes) AS total_bytes
FROM items GROUP BY format;
```

## 検証と訂正

同日に保存した公開目録と詳細ページを使い、全件の出典URLと書名を確認して閲覧サイトと照合しました。各資料の承認済み索引、サイズ、更新時刻、形式シグネチャも確認しました。全ページを精査したわけではなく、ヘッダーからファイルの完全性や欠落の有無は判断できません。公開停止や権利変更の際は所蔵機関と閲覧サイトの最新情報をご確認ください。

訂正の際は書誌ID、項目名、訂正案、確認可能な出典をお知らせください。原資料、アカウント情報、内部パス、ダウンロード用認証情報、未公開資料を課題やコミットに含めないでください。

## ライセンス

データの編集には [CC BY 4.0](RIGHTS.md)、コードとその文書には [MIT](../../../LICENSE) が適用されます。画像、原資料、ウェブページ全文は含みません。所蔵機関による原資料の転載許諾を意味しません。YoyoPopが書格とは独立して運営します。
