<!-- doc:README:zh-Hant -->
[简体中文](docs/i18n/zh-Hans/README.md) · **繁體中文** · [日本語](docs/i18n/ja/README.md) · [한국어](docs/i18n/ko/README.md) · [English](docs/i18n/en/README.md) · [Français](docs/i18n/fr/README.md) · **[六語對照](docs/parallel/README.md)**

**使用說明** · [設計](DESIGN.md) · [資料字典](docs/DATA.md) · [資料授權](data/LICENSE.md) · [MIT 授權](docs/MIT.md) · [授權原文](LICENSE)

<!-- content -->
# 悠遊泡泡古籍資料庫 · Guji Catalog

從一條書目查到不同版本的製作年代、來源國、著錄依據及可閱讀的原件。收錄書格新舊站公開著錄，古籍、稿鈔本、書畫、碑拓、輿圖和影像一併編目。

[書格新版資源集](https://www.shuge.org/collections/) · [書格舊版目錄](https://old.shuge.org/ebooks/) · [悠遊泡泡線上閱讀](https://culture.yoyopop.net/guji/shuge/) · [資料字典與查核方法](docs/DATA.md) · [資料授權](data/LICENSE.md)

## 開源專案

[GitHub](https://github.com/yoyopopculture/guji-catalog) 和 [Gitee](https://gitee.com/YoyoPop/guji-catalog) 同步發布同一份書目、版本對照及檢索工具。在兩站的 `main` 分支查看最新提交編號，即可核對版本。資料內容的日期和校驗值以 [snapshot.json](snapshot.json) 為準。

## 2026-12-28 快照

| 層級 | 數量 | 計數單位 |
| --- | ---: | --- |
| 目錄條目 | 2,246 | 新版 65 頁 774 條，舊版 165 頁 1,472 條，含重複索引 |
| 獨立著錄 | 2,015 | 規範網址去重。新版 774 條，舊版 1,464 條，其中 223 條重疊 |
| 已對照原件 | 1,970 | 每套至少有一件核准原件。其餘 45 條僅有公開書目 |
| 著錄分組 | 2,153 | 依照原件的版本與製作資訊分組，含 2,158 筆製作地或出版記載 |
| 數位原件 | 6,718 | PDF 3,865 件、JPEG 2,718 件、TIFF 99 件、PNG 36 件 |

同名不代表同一著錄。例見[《史記》](https://www.shuge.org/view/song_ben_shi_ji/)，原著屬西漢，所錄版本為南宋慶元年間刊本。[《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/)包含中國清代與日本江戶時代兩組，[《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/)分列石窟年代、拍攝時間和影集出版年。

## 開放度與核准批次

### 前三輪核准記錄

按書格詳情頁去重，2,015 條公開著錄全部收錄，1,970 條能對應至少一件核准原件（97.77%），45 條僅有書目。以盤點的 13,490 個普通檔案為分母，三輪累計核准 1,034 件（7.66%）、4,620 件（34.25%）、6,589 件（48.84%）。分母包含衍生版和系統檔案，不能用這個比例衡量藏書完整度。

第二輪新增 3,586 件。原待核 310 套中核准 309 套、1,692 件，舊版新增 1,197 套、1,875 件，首輪書目補齊 19 件。第三輪在既有 62 套下新增 1,969 件（1,909 JPEG、54 PDF、6 TIFF），套數未變。原待核 8,870 件扣除該批後餘 6,901 件。資料集僅提供這些核准原件的詮釋資料。

### 第四輪逐件復核

2026-12-28 復核 1,055 件，10 套既有書目新增 129 件（116 張 JPEG、13 份 PDF）。累計核准 6,718 / 13,490 件（49.80%），1,970 套不變，仍有 6,772 件未開放。待核版本剩 895 件，一份相同圖解轉入重複項。28 個 ZIP 僅查核中央目錄，2 個 MP4 只有相關館藏線索，均未開放。

以北京時間計，items.review_batch 的 initial、catalog、supplement 於 2026-12-27 開放，recheck 於 2026-12-28 開放。跨類書目分計，全站去重。補充既有書目的原件不增加套數。

| 分類 | 套數 | 補充前件數 | 新增件數 | 涉及套數 | 目前件數 | 最近新增日期 |
|---|---:|---:|---:|---:|---:|---|
| 古籍 | 1200 | 2554 | 11 | 5 | 2565 | 2026-12-28 |
| 稿鈔本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 繪畫 | 437 | 2303 | 31 | 3 | 2334 | 2026-12-28 |
| 書法 | 143 | 229 | 1 | 1 | 230 | 2026-12-28 |
| 碑拓 | 50 | 618 | 86 | 1 | 704 | 2026-12-28 |
| 輿圖 | 14 | 293 | 0 | 0 | 293 | 2026-12-27 |
| 影像 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 全站 | 1970 | 6589 | 129 | 10 | 6718 | 2026-12-28 |

| 書格原頁及撰稿人 | 新增件數 | 站內書目 |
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

[未開放資源](https://culture.yoyopop.net/guji/shuge/?info=restricted) · 每件只計一個主因。未公布或受限 361 件，未分類 1,581 件，其他未開放 4,830 件。後者細分如下。

| 原因 | 件數 | 核對建議 |
| --- | ---: | --- |
| 已有相關公開書目，檔案或版本未核准 | 895 | 優先對照版本、卷次、圖序、尺寸和大小（202 PDF、693 張影像） |
| 壓縮檔或影片 | 30 | 逐一核查 28 個 ZIP 的內容與 2 個 MP4 的來源和權利 |
| 與未發布目錄同名 | 1,375 | 比對版次和館藏，確認是否同一版本及是否已公布 |
| 伯克利拓片 | 1,415 | 逐幅核對館藏號、公布證據和使用條件 |
| 黑白及手機衍生版 | 1,046 | 僅在來源與權限明確時單列輔助版本 |
| 重複原件 | 33 | 關聯現有記錄，避免重計 |
| 系統、索引及說明檔案 | 36 | 保留為管理資料 |

候選數量不代表已獲准開放。未開放部分只發布彙總，不提供逐件清單或下載連結。

## 使用

資料可直接從 [books.jsonl](data/books.jsonl) 讀取，每行一筆 UTF-8 JSON。Python 3.9 以上，僅使用標準函式庫。以下指令在專案根目錄執行，無須網路、帳號或生產資料庫。

```bash
python3 scripts/catalog.py --search 医说
python3 scripts/catalog.py --out dist
python3 scripts/explorer.py
python3 -m unittest discover -s tests
```

也可執行 `make build`。雙擊 `dist/index.html` 即可離線搜尋、比較版本。只有主動點選來源或閱讀連結才需連網。試算表用戶可開啟 `dist/bibliography.csv`，匯入時將識別碼指定為文字，以保留開頭的零。使用 SQLite 的讀者可開啟 `dist/guji.sqlite3`。

### 查詢同書的不同製作地

```sql
SELECT b.title, b.work_period, p.country, p.period, p.evidence
FROM books b JOIN production p ON p.book_id=b.id
WHERE b.source_title='毛诗品物图考'
ORDER BY p.country;
```

### 以件為單位統計格式和容量

```sql
SELECT format, count(*) AS files, sum(bytes) AS total_bytes
FROM items GROUP BY format;
```

## 查核與勘誤

原始目錄和詳情採同日公開頁面快照。已核對每條來源網址與題名，逐套對照閱讀平台，逐件檢查核准索引、大小、修改時間和檔案格式簽名。未對原件逐頁驗證，檔案頭檢查不能證明整件完整或全書無缺。來源撤下或權利異動時，請以目前館藏及閱讀平台為準。

請用書目 ID、欄位、修正值及可查來源提出勘誤。不要在議題或提交中上傳原件、帳號資料、內網路徑、下載憑證或未公開資料。

## 授權

資料整理採 [CC BY 4.0](data/LICENSE.md)，程式碼及其文件採 [MIT](LICENSE)。資料集不包含影像、古籍原件或完整網頁，不代表任何館藏機構授權轉載原件。專案由悠遊泡泡整理，與書格各自獨立運作。

## 每週原件核對

每週一按北京時間核對已核准原件。snapshot.json 中的 nas_check 單獨記錄本次核對，不改變書目採集日期或首次開放日期。checked_on 為核對日期，verified 為檔案大小和修改時間均符合核准記錄的件數。changed 和 missing 分別列出發生變化和未找到的 items.id。核對不包括全文雜湊或逐頁鑑定。新增檔案和替換版本須另行核准。
