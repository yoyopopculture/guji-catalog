<!-- doc:README:ja -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · **日本語** · [한국어](../ko/README.md) · [English](../en/README.md) · [Français](../fr/README.md) · **[6言語対照](../../parallel/README.md)**

**利用案内** · [設計](DESIGN.md) · [データ辞書](DATA.md) · [利用条件](RIGHTS.md) · [MITライセンス](MIT.md) · [英語原文](../../../LICENSE)

<!-- content -->
# 悠遊泡泡（YoyoPop）古典籍データベース · Guji Catalog

一つの書誌から各版の制作年代、制作国、記述の根拠を調べ、デジタル資料を閲覧できます。書格の新旧両サイトの公開書誌を基に、古典籍、稿本・写本、書画、碑拓、地図、写真を収録しています。

[書格の新コレクション](https://www.shuge.org/collections/) · [書格の旧目録](https://old.shuge.org/ebooks/) · [YoyoPopで閲覧](https://culture.yoyopop.net/guji/shuge/) · [データ辞書と検証方法](DATA.md) · [データの利用条件](RIGHTS.md)

## 公開リポジトリ

[GitHub](https://github.com/yoyopopculture/guji-catalog) と [Gitee](https://gitee.com/YoyoPop/guji-catalog) に同じ書誌、版の対応情報、検索ツールを公開します。両サイトの `main` の最新コミットIDを比較できます。データの基準日とチェックサムは [snapshot.json](../../../snapshot.json) をご覧ください。

## 2026年12月28日時点の収録内容

| 区分 | 件数 | 数え方 |
| --- | ---: | --- |
| 目録項目 | 2,246 | 新目録65ページに774件、旧目録165ページに1,472件。重複を含む |
| 個別書誌 | 2,015 | 正規URLで重複を除外。新774件と旧1,464件のうち223件が共通 |
| 原資料と照合済みの書誌 | 1,970 | 各組に公開承認済みの資料が少なくとも1点。残る45件は公開書誌のみ |
| 記述グループ | 2,153 | 版と制作情報で分類。制作地または出版に関する記述は2,158件 |
| デジタル資料 | 6,718 | PDF 3,865点、JPEG 2,718点、TIFF 99点、PNG 36点 |

同じ書名でも別の書誌があります。[《史記》](https://www.shuge.org/view/song_ben_shi_ji/) の成立は前漢ですが、収録版は南宋の慶元年間の刊本です。[《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) は中国の清代と日本の江戸時代の二群に分かれます。[《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) では石窟の年代、撮影時期、写真集の出版年を区別します。

## 収録率と審査の経過

### 第3回までの記録

書格の公開ページを重複排除した 2,015 件をすべて収録し、1,970 件（97.77%）に承認済みの資料があり、45 件は書誌のみです。棚卸しした 13,490 ファイルのうち、承認済みは累計 1,034 件（7.66%）、4,620 件（34.25%）、6,589 件（48.84%）と増えました。分母には派生版と管理ファイルも含まれ、全巻の揃い具合は示しません。

第2回は 3,586 件を追加しました。保留 310 点のうち 309 点（1,692 件）、旧目録から 1,197 点（1,875 件）、初回分への補足 19 件です。第3回は既存の 62 点に 1,969 件（JPEG 1,909、PDF 54、TIFF 6）を追加し、対応書誌数は変わりません。保留 8,870 件のうち 6,901 件が残りました。承認済み資料についてはメタデータのみを配布します。

### 第4回の個別審査

2026-12-28 に 1,055 件を審査し、既存の 10 点に 129 件（JPEG 116 件、PDF 13 件）を追加しました。承認済みは 13,490 件中 6,718 件（49.80%）で、書誌数は 1,970 点のままです。未公開 6,772 件のうち 895 件は版の確認待ちです。同一図解 1 件を重複に振り替えました。ZIP 28 件は中央ディレクトリのみを確認し、MP4 2 件は所蔵情報しかないため、いずれも保留しました。

北京時間で items.review_batch の initial、catalog、supplement は 2026-12-27、recheck は 2026-12-28 に公開。複数の分類に属する書誌は分類ごとに集計し、総計では重複を除きます。既存書誌への追加で書誌数は増えません。

| 分類 | 書誌数 | 追加前の点数 | 追加点数 | 対象書誌数 | 現在の点数 | 最終追加日 |
|---|---:|---:|---:|---:|---:|---|
| 古典籍 | 1200 | 2554 | 11 | 5 | 2565 | 2026-12-28 |
| 稿本・写本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 絵画 | 437 | 2303 | 31 | 3 | 2334 | 2026-12-28 |
| 書跡 | 143 | 229 | 1 | 1 | 230 | 2026-12-28 |
| 拓本 | 50 | 618 | 86 | 1 | 704 | 2026-12-28 |
| 地図 | 14 | 293 | 0 | 0 | 293 | 2026-12-27 |
| 写真 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 総計 | 1970 | 6589 | 129 | 10 | 6718 | 2026-12-28 |

| 書格の原ページと執筆者 | 追加点数 | 書誌 |
|---|---:|---|
| [澄秋馆藏器拓](https://www.shuge.org/view/cheng_qiu_guan_cang_qi_ta/) · 未曾 | 86 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/12a95c58fb8772de) |
| [乾隆南巡驻跸图](https://old.shuge.org/ebook/qian-long-nan-xun-zhu-bi-tu/) · 未曾 | 23 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6ab79554107903b0) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 7 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [自杭州行宫游西湖道里图说](https://old.shuge.org/ebook/zi-hangzhou-you-xihu/) · 未曾 | 5 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/62e27865894fccd1) |
| [北京老地图系列](https://old.shuge.org/ebook/map-of-beijing/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2391358f080bbabc) |
| [合乐图卷](https://old.shuge.org/ebook/he-yue-tu-juan/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2cd56af755f7d489) |
| [中国自然历史绘画](https://old.shuge.org/ebook/natural-history-of-china/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d0454720aab81f04) |
| [新镌全像孙庞斗志演义](https://old.shuge.org/ebook/sun-pang-dou-zhi-yan-yi/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9f2c49adc90c742f) |
| [西湖志纂](https://www.shuge.org/view/xi_hu_zhi_zuan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/03720c21f0661c73) |
| [龙门二十品](https://old.shuge.org/ebook/longmen-er-shi-pin/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/960405a63d3c0859) |

[未公開資料](https://culture.yoyopop.net/guji/shuge/?info=restricted) · 主な理由を各ファイルに一つ割り当てました。未発表または制限付き 361 件、未分類 1,581 件、その他 4,830 件の内訳は次のとおりです。

| 理由 | 件数 | 確認事項 |
| --- | ---: | --- |
| 関連書誌あり、版や資料の照合待ち | 895 | 版、巻、画像順、寸法、容量を優先照合（PDF 202 件、画像 693 件） |
| 圧縮ファイル・動画 | 30 | ZIP 28 件の内容と MP4 2 件の出所・権利を確認 |
| 未発表目録と同名 | 1,375 | 版と所蔵先を照合し公開状況を確認 |
| バークレーの拓本 | 1,415 | 各画像の所蔵番号、公開根拠、利用条件を確認 |
| 白黒版・携帯向け派生版 | 1,046 | 出所と許諾が明確な場合のみ別掲 |
| 同一の複製 | 33 | 既存記録に関連付け、重複集計を回避 |
| システム・索引・説明用 | 36 | 管理資料として保存 |

候補は承認前です。未公開資料は集計値のみを示し、個別の一覧やダウンロード先は公開しません。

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

## 毎週の原資料の照合

毎週月曜日（北京時間）に承認済みの原資料を照合します。snapshot.json の nas_check は書誌の収集日や初回公開日とは別に記録します。checked_on は照合日、verified はファイルサイズと更新日時が承認記録に一致した件数です。changed と missing にはそれぞれ変更された資料と見つからなかった資料の items.id を記載します。ファイル全体のハッシュ計算や各ページの鑑定は行いません。新規ファイルと差し替え版には別途承認が必要です。
