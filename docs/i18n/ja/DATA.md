<!-- doc:DATA:ja -->
[简体中文](../zh-Hans/DATA.md) · [繁體中文](../../DATA.md) · **日本語** · [한국어](../ko/DATA.md) · [English](../en/DATA.md) · [Français](../fr/DATA.md) · **[6言語対照](../../parallel/DATA.md)**

[利用案内](README.md) · [設計](DESIGN.md) · **データ辞書** · [利用条件](RIGHTS.md) · [MITライセンス](MIT.md) · [英語原文](../../../LICENSE)

<!-- content -->
# データ辞書と検証方法

UTF-8のJSON Lines形式です。出典の空欄は省略でき、出力時にSQLのNULLまたはCSVの空欄になります。「待考」は検討済みで根拠不足の意味です。空欄、年代未確定、承認済み資料なしは別の状態です。

## 四つのデータセット

- **books** — 正規URLごとに1件。id はURLのUTF-8バイト列のSHA-256の先頭16桁の十六進表記で、識別専用です。source_url、source_title は元のリンクと題名です。title はサイト内の表示名、なければ元の題名です。matched は資料との照合済み、source_only は出典のみ。reader_url は前者のみ、item_count は照合点数です。
- **listings** — book_id は books.id を参照します。series の new と old は新旧の目録を表します。page は取得時のページ番号で変わる場合があります。listing_title と entry_url は目録の題名とリンクを重複や転送も含めて残します。引用には books.source_url を使います。
- **items** — id は資料の識別子、book_id と group_id は書誌と記述グループの識別子です。format、bytes、item_period は形式、バイト数、制作または撮影の年代です。ファイルの場所は公開しません。IDは内容のチェックサムには使えません。
- **production** — group_id と sequence が複合主キーです。各グループは一つの書誌に属し、複数の制作記録を持てます。scope は domestic（中国国内）、foreign（国外）、unknown（未確定）。country は制作当時の国または政権、period は年代の原表記、edition_date は別途考証した制作年代、event は出版などの出来事、evidence は根拠と留保事項です。作者の出身地、現所蔵地、言語から制作地を推定しません。

## 書誌の共有と資料別の利用条件

`data/site.json` の `version` は `snapshot.json` の `site_version` と同じです。サイト全体の集計は `totals` と `kinds` にあり、`site_stats` として出力します。明細は当初の書格照合分のみです。`python3 scripts/sync_site.py data/site.json` で再生成し、`make build` を実行します。

`books.site_description` と `books.site_rights_note` はサイトの説明と権利注記です。書誌の `access` は閲覧可能な各版の状態をまとめ、`mixed` は条件が異なることを示します。個別に `items.access` と `items.rights_note` を確認してください。`download` はダウンロード可、`read_only` は閲覧のみ、`catalog_only` は書誌のみです。転載条件は別途確認してください。

## 題名、年代と典拠

books.category、era、subjects は種類、分類上の時代、主題です。新版はタグ、旧版は対応する承認済みの版の分類を使い、未照合は空欄にします。時代区分は成立年とは異なります。responsibility、imprint、holding、rights_note は公開項目からの抜粋で、同じページの複数の版を含む場合があります。legacy_statement は旧版の題名または出版表示です。原文を保ち、個別の資料には自動で割り当てません。

work_label と work_period は成立、創作、被写体の年代を表し、item_label と item_period は本版の制作、採拓、撮影の年代を表します。dating_note が判定の根拠です。写真の出版は production.event を参照し、出版年で撮影年を置き換えません。作者の生没年、序跋、所蔵登録、公開の日付だけで作品年を決めません。

1,971組中、作品・被写体の年代があるもの404組、最低1点の資料年代があるもの1,823組、両方あるもの368組、両方未確定のもの112組です。資料6,281点に年代があります。概年、期間、年号も含み、年を確定したとは限りません。

## 照合手順

1. 新65ページと旧165ページの公開項目を集約します。旧版の new.shuge.org へのリンクを www.shuge.org で照合し、《東都事略》と《宣大山西三鎮圖說》の転送も確認しました。元リンクを listings に残し、正規URLが一致する場合だけ統合します。
2. 詳細2,015ページのcanonicalと題名を確認します。短い記述項目だけを抽出し、HTML、一部の注記、余分な空白を除き、異題を残します。取得時点の差が生じることがあります。
3. 書格のページは 2026-12-27 に収集しました。既存の 6,916 件を維持し、新規 31 件を読み取り専用で検査しました。全ページの鑑定はしていません。資料と出典の情報のみを配布し、原本や未公開の明細は含みません。
4. 資料IDは book_id と公開添付ID、グループIDは book_id とソート済み公開添付ID群を組み合わせた短いダイジェストです。組み替えでIDが変わる場合があります。一書誌に複数の版があり、各群が物理的に独立した版とは限りません。
5. 承認済み対応資料がない44件に閲覧URL、資料、推定年代を作りません。出典が非公開とは限らず、他の書誌と関連する場合もあります。

## フラグとビュー

| フラグ（併用可） | 説明 | 件数 |
| --- | --- | ---: |
| title_variant | 目録と詳細の異題。合輯中の単独作品の場合もある | 21 |
| spacing | 空白を正規化すると題名が一致 | 1 |
| redirect | 転送を確認済み | 2 |
| same_title | 題名は同じで正規URLが異なる | 77 |
| work_unknown | 作品または被写体の年代未確定 | 1,567 |
| item_unknown | 少なくとも1点の資料年代が未確定 | 185 |
| multiple_groups | 一書誌に複数の版の記述グループがある | 149 |

bibliography は書誌単位の集計、review はフラグ付きまたは出典のみの書誌、item_origins は資料と制作記録の結合です。複数の記録があると同じ資料が繰り返されるため、容量と点数は items から集計します。

再照合は適法に取得したHTMLを別のディレクトリに書誌IDのみのファイル名（拡張子なし）で保存し、`python3 scripts/catalog.py --compare /path/to/snapshots` を実行します。出典には接続せず、短い項目だけをオフラインで比較します。訂正後は公開範囲を再確認し、版を記録して snapshot.json を更新します。SQLiteとCSVはオフラインで再構築できます。原資料の現状確認は保管者が別途行います。

## 書誌解説と出典

description は書格の公開ページを基に悠遊泡泡がオフラインで自動作成した中国語の検索用解説です。紹介文に現れる語や関連書名、形態、対応状況を示します。言及は主題の確定を意味せず、数量が別版を指す場合もあります。source_keywords はページのキーワードと分類、source_features は数量・装丁・素材の手掛かり（1,134 件）です。全文と画像は source_url をご覧ください。

2,015 件すべてに解説、検索語、紹介文の筆者 source_byline があり、原著の責任者 responsibility と区別しています。 初回承認の区分は initial、catalog、supplement、recheck、versions、sources、attachments、holdings です。第4回の題名、版、順序、寸法、容量、PDF 画像構成の照合根拠は items.review_evidence にあります。book_id と books.id を結び source_title、source_byline、source_url を取得し、筆者の未曾と悠遊泡泡の版を明記してください。追加で group_id が変わる場合はファイルの id で照合します。

```sql
SELECT review_batch, COUNT(*) AS files, COUNT(DISTINCT book_id) AS records
FROM items GROUP BY review_batch
ORDER BY CASE review_batch WHEN 'initial' THEN 1 WHEN 'catalog' THEN 2 WHEN 'supplement' THEN 3 WHEN 'recheck' THEN 4 WHEN 'versions' THEN 5 WHEN 'sources' THEN 6 WHEN 'attachments' THEN 7 ELSE 8 END;
```

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`
[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`


`books.topics` · `books.custodians` · `books.custody_history` (JSON · date, text) · `books.custody_note` · `books.source_url` · `books.reference_url`

題名と出典の索引語に基づく 20 主題は重複可能です。1,971 件中 1,308 件で少なくとも一つの現所蔵機関を特定し、663 件は未詳です。36 件に 71 件の来歴を記録しました。複数の機関は別の伝本を含み、移管順を示しません。空の配列は来歴未確認を示します。成立・公開日は収蔵日と区別します。
