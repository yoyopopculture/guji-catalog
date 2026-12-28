<!-- doc:DATA:zh-Hant -->
[简体中文](i18n/zh-Hans/DATA.md) · **繁體中文** · [日本語](i18n/ja/DATA.md) · [한국어](i18n/ko/DATA.md) · [English](i18n/en/DATA.md) · [Français](i18n/fr/DATA.md) · **[六語對照](parallel/DATA.md)**

[使用說明](../README.md) · [設計](../DESIGN.md) · **資料字典** · [資料授權](../data/LICENSE.md) · [MIT 授權](MIT.md) · [授權原文](../LICENSE)

<!-- content -->
# 資料字典與查核方法

本快照用 UTF-8 JSON Lines 保存，空白來源欄位可省略。匯出後缺欄位為 SQL NULL 或空白 CSV 儲存格。「待考」表示已處理該欄位但證據不足。空白、待考與沒有核准原件是三種不同狀態。

## 四份資料

- **books**　每個規範來源網址一筆。id 為網址 UTF-8 的 SHA-256 前 16 個十六進位字元，僅作識別。source_url、source_title 保留原站連結和題名。title 為站內顯示題名，無站內資料時沿用來源題名。matched 表示曾與原件對照，source_only 只提供來源。reader_url 只用於前者。item_count 為本次對照件數。
- **listings**　book_id 關聯 books.id。series 的 new、old 分別對應新舊目錄。page 為快照頁碼，隨原站新增可能變動。listing_title 與 entry_url 保留當次目錄題名及連結，可能重複或重新導向。以 books.source_url 為引用主連結。
- **items**　id 為原件在本資料集的識別碼。book_id、group_id 分別表示書目及著錄組。format、bytes、item_period 分別為格式、位元組數與本件製作或拍攝年代。未提供原件位置。ID 不能用作檔案內容摘要。
- **production**　group_id 和 sequence 構成複合主鍵。每組只屬於一條書目，可能有多筆製作記載。scope 取 domestic（中國境內）、foreign（國外）或 unknown（待考）。country 按版本當時國別或政權著錄，period 為交代年代的原有表述，edition_date 為另行考定的製作年代，event 指明出版等事件，evidence 為依據與限定。製作地不由作者籍貫、現藏地或語言推算。

## 共用著錄與分件權限

`data/site.json` 的 `version` 與 `snapshot.json` 的 `site_version` 相同。全站彙總見 `totals` 和 `kinds`，另匯出為 `site_stats`。分件明細只涵蓋原有書格對照範圍。用 `python3 scripts/sync_site.py data/site.json` 重建對照，再執行 `make build`。

`books.site_description` 與 `books.site_rights_note` 提供站內說明及權利註記。書目 `access` 彙總全站可讀版本，`mixed` 表示各件權限不同。分件以 `items.access` 與 `items.rights_note` 為準。可下載為 `download`，僅可閱讀為 `read_only`，僅列書目為 `catalog_only`。這些狀態只描述站內服務，轉載須另查權利說明。

## 題名、年代和文獻

books.category、era、subjects 為類型、分類分期和主題。新版依標籤，舊版沿用可核准版本的既有分類，沒有對照的舊版保留空值。分類分期不等於成書年。responsibility、imprint、holding、rights_note 摘自公開欄位，可能包含同頁不同版本的資料。legacy_statement 是舊版書名或出版標示。這些欄位按來源保留原有文字，並未將每一項自動配給某一份原件。

work_label、work_period 描述成書、創作或所攝對象的年代。item_label、item_period 描述本版製作、拓印或拍攝年代。dating_note 記錄判讀依據。影像的出版年見 production.event，不以出版年替代拍攝年。不要把作者生卒、序跋、館藏登記或上網日期直接當成作品年。

1,971 套中，379 套可列作品或對象分期，1,779 套至少一件可列本件年代，兩者兼有 343 套，兩欄均待考 156 套。共有 6,216 件原件可列本件分期。「可列分期」涵蓋約年、時段及年號，不代表精確年份。

## 對照方式

1. 匯總書格新版 65 頁、舊版 165 頁的公開條目。舊站指向 new.shuge.org 的連結改用 www.shuge.org 核對。另核實《東都事略》與《宣大山西三鎮圖說》兩條轉址，原連結保留於 listings。相同規範網址合併索引，僅同名不合併。
2. 對照 2,015 個詳情頁的 canonical 和題名。僅提取簡短著錄欄位，去除 HTML、部分註釋與多餘空白，保留異題。編目快照與頁面可能有時間差。
3. 書格詳情快照採集於 2026-12-27。原有 6,916 件已核驗，新增 31 件經唯讀檢查，未逐頁鑑定內容。資料庫保留詮釋資料與出處，不分發原件或未核准明細。
4. 原件 ID 由 book_id 和公開附件 ID 組合後取短摘要。著錄組由 book_id 及組內公開附件 ID 排序組合後取短摘要。分組改變時 ID 可能改變。多版共用一條書目，著錄組不等於獨立的物理版本。
5. 對無核准對照的 44 筆來源不生成閱讀網址、原件或推定年代。此狀態並不表示來源未公開，也不表示與另一條已收書目無關。

## 旗標與視圖

| flags（可並存） | 說明 | 本版記錄數 |
| --- | --- | ---: |
| title_variant | 目錄與詳情異題，部分是合輯收錄的單種 | 21 |
| spacing | 正規化空白後題名一致 | 1 |
| redirect | 確認轉址 | 2 |
| same_title | 同題名但規範網址不同 | 77 |
| work_unknown | 作品或對象年代待考 | 1,592 |
| item_unknown | 至少一件本件年代待考 | 226 |
| multiple_groups | 同一書目有多組版本著錄 | 142 |

bibliography 按書目匯總，review 收錄帶旗標或僅有來源的記錄，item_origins 將原件與對應製作著錄連接。一組多筆製作記載時，item_origins 會重複出現同一原件，容量和件數請直接查 items。

重新驗證公開詳情時，可將自行合法取得的 HTML 快照按書目 ID 存到獨立目錄（不加副檔名），執行 `python3 scripts/catalog.py --compare /path/to/snapshots`。程式僅離線核對短欄位，不會向來源站發出請求。校正後應重新核對公開範圍、記錄版本並更新 snapshot.json。現行快照可完全離線重建 SQLite 與 CSV，原件現況核驗需要原件保管方另行操作。

## 書目提要與來源

description 是悠遊泡泡按書格公開詳情離線自動編寫的中文檢索提要，含原介紹出現的詞語、相關題名、形制線索和本庫對照情況。詞語出現不等於主題判定，數字可能涉及其他版本。source_keywords 來自網頁關鍵詞及分類標籤，source_features 記錄數量、裝幀或材料線索（1,134 條有記錄）。原文和圖片請查 source_url。

2,015 條均有提要、檢索詞和原頁撰稿人 source_byline。書格撰稿人與古籍責任人 responsibility 分開記錄。 八輪首次核准批次依次為 initial、catalog、supplement、recheck、versions、sources、attachments 和 holdings。第四輪核對題名、版本、分幅順序、像素、容量及相關 PDF 的影像結構，items.review_evidence 記錄各補件的核准依據。依 book_id 關聯 books 的 source_title、source_byline 和 source_url，引用原頁撰稿人未曾及悠遊泡泡整理版本。新增同版附件後 group_id 可能變化，跨版本請用原件 id 對照。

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

內容主題依題名和來源關鍵詞整理，20 個主題可交叉統計。1,971 套中 1,271 套至少有一家可辨的現藏機構，700 套待考。36 套有 71 條遞藏事件。並列機構可能各藏不同版本，不代表先後轉藏。空陣列表示暫無可靠事件。成書和開放日期不算入藏時間。
