<!-- doc:README:zh-Hant -->
[简体中文](docs/i18n/zh-Hans/README.md) · **繁體中文** · [日本語](docs/i18n/ja/README.md) · [한국어](docs/i18n/ko/README.md) · [English](docs/i18n/en/README.md) · [Français](docs/i18n/fr/README.md) · **[六語對照](docs/parallel/README.md)**

**使用說明** · [設計](DESIGN.md) · [資料字典](docs/DATA.md) · [資料授權](data/LICENSE.md) · [MIT 授權](docs/MIT.md) · [授權原文](LICENSE)

<!-- content -->
# 悠遊泡泡古籍資料庫 · Guji Catalog

## 全站公開元資料

| 收錄套數 | 可讀套數 | 自編可讀 | 僅查目 | 分件記錄 | 可閱分件 | 自編分件 | 舊目增補 | 停閱分件 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,519 | 4,244 | 2,274 | 275 | 11,824 | 11,813 | 4,355 | 522 | 11 |

只發布描述資料。分件含停閱版本，存取狀態僅指閱讀站。另保留 44 條書格原目，不計入全站套數。資料集不提供原件、圖片或檔案位置。

<!-- catalog:categories -->

## 七類總數與增補

括號內為相對書格原目累計新增的數量。舊目增補分件只增加件數。跨類書目及原件在各類分列，全站合計去重。

| 分類 | 收錄書目（套） | 原件記錄（件） | 可讀書目（套） | 可閱原件（件） |
| --- | ---: | ---: | ---: | ---: |
| 古籍 | 2,311 (+1,111) | 3,987 (+1,346) | 2,169 (+970) | 3,981 (+1,343) |
| 稿鈔本 | 204 (+154) | 486 (+141) | 183 (+133) | 486 (+141) |
| 繪畫 | 1,336 (+899) | 3,641 (+1,302) | 1,258 (+821) | 3,636 (+1,301) |
| 書法 | 231 (+88) | 329 (+99) | 220 (+77) | 329 (+99) |
| 碑拓 | 210 (+159) | 2,262 (+1,505) | 202 (+151) | 2,262 (+1,505) |
| 輿圖 | 122 (+108) | 431 (+135) | 117 (+103) | 431 (+135) |
| 影像 | 117 (+29) | 722 (+350) | 107 (+19) | 722 (+350) |
| **全站合計** | **4,519 (+2,548)** | **11,824 (+4,877)** | **4,244 (+2,274)** | **11,813 (+4,873)** |

<!-- /catalog:categories -->

從一條書目查到不同版本的製作年代、來源國、著錄依據及可閱讀的原件。收錄書格新舊站公開著錄，古籍、稿鈔本、書畫、碑拓、輿圖和影像一併編目。

[書格新版資源集](https://www.shuge.org/collections/) · [書格舊版目錄](https://old.shuge.org/ebooks/) · [悠遊泡泡線上閱讀](https://culture.yoyopop.net/guji/shuge/) · [資料字典與查核方法](docs/DATA.md) · [資料授權](data/LICENSE.md)

## 開源專案

[GitHub](https://github.com/yoyopopculture/guji-catalog) 和 [Gitee](https://gitee.com/YoyoPop/guji-catalog) 同步發布同一份書目、版本對照及檢索工具。在兩站的 `main` 分支查看最新提交編號，即可核對版本。資料內容的日期和校驗值以 [snapshot.json](snapshot.json) 為準。

## 2026-12-28 快照 · 書格來源目錄

| 層級 | 數量 | 計數單位 |
| --- | ---: | --- |
| 目錄條目 | 2,246 | 新版 65 頁 774 條，舊版 165 頁 1,472 條，含重複索引 |
| 獨立著錄 | 2,015 | 規範網址去重。新版 774 條，舊版 1,464 條，其中 223 條重疊 |
| 已對照原件 | 1,971 | 每套曾核對至少一件原件。另有 44 條僅收錄來源書目 |
| 著錄分組 | 2,210 | 依照原件的版本與製作資訊分組，含 2,215 筆製作地或出版記載 |
| 數位原件 | 6,947 | PDF 3,940 件、JPEG 2,871 件、TIFF 100 件、PNG 36 件 |

同名不代表同一著錄。例見[《史記》](https://www.shuge.org/view/song_ben_shi_ji/)，原著屬西漢，所錄版本為南宋慶元年間刊本。[《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/)包含中國清代與日本江戶時代兩組，[《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/)分列石窟年代、拍攝時間和影集出版年。

## 全站與來源目錄的範圍

閱讀站、修復評估平台與本資料集共用 [公開快照](data/site.json)。全站七類統計包含自行整理的書目，跨類套件在總計中去重。離線版展開「全站七類統計」即可查看各類著錄套數、可讀套數、可讀件數及[未開放件數](https://culture.yoyopop.net/guji/shuge/?info=restricted)。已歸檔的副本和系統檔案另計。

```sql
SELECT category, catalogued, readable, files, remaining FROM site_stats;
```

## 歷次核對

以下八輪數字記錄歷次核對進度。現行權限請查各件的 `items.access`。已對照的原件可能已暫停閱覽。

### 前三輪核准記錄

按書格詳情頁去重，2,015 條公開著錄全部收錄，1,971 條能對應至少一件核准原件（97.82%），44 條僅有書目。以盤點的 13,490 個普通檔案為分母，三輪累計核准 1,034 件（7.66%）、4,620 件（34.25%）、6,589 件（48.84%）。分母包含衍生版和系統檔案，不能用這個比例衡量藏書完整度。

第二輪新增 3,586 件。原待核 310 套中核准 309 套、1,692 件，舊版新增 1,197 套、1,875 件，首輪書目補齊 19 件。第三輪在既有 62 套下新增 1,969 件（1,909 JPEG、54 PDF、6 TIFF），套數未變。原待核 8,870 件扣除該批後餘 6,901 件。資料集僅提供這些核准原件的詮釋資料。

### 第八輪館藏附本核對

6 套書新增 31 件 PDF，共 9,720 頁。天津圖書館藏《古逸叢書》補入 25 件，《急就篇》已另立書目。附圖冊的 100 幅插圖逐幅對應正文。

[鸡峰普济方](https://www.shuge.org/view/ji_feng_pu_ji_fang/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/aca5f3ef5da71633) · [书集传](https://www.shuge.org/view/shu_ji_zhuan/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/385947f51b3dca87) · [新定九宫大成南北词宫谱](https://www.shuge.org/view/xin_ding_jiu_gong_da_cheng/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/86f743bcf7756855) · [精镌合刻三国水浒全传](https://old.shuge.org/ebook/he-ke-san-guo-shui-hu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2b2e3f9fed4a3a1d) · [古逸丛书](https://www.shuge.org/view/gu_yi_cong_shu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a0514e1a97d4aeaf) · [南北宋志传通俗演义题评](https://old.shuge.org/ebook/nan-bei-song-zhi-zhuan-tong-su-yan-yi/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9cc0db11516a6834)

[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

### 第七輪舊版與附件復核

舊版《御題棉花圖》的墨拓、藍拓與石刻拓並圖木刻印本各立一組，與繪本分列。《一個博物學家在華西》另收威爾遜相關文書 13 張。

[御题棉花图](https://old.shuge.org/ebook/yu-ti-mian-hua-tu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/82c8872ac28c62d1) · [一个博物学家在华西](https://old.shuge.org/ebook/a-naturalist-in-western-china/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d8c2ec1bf47d02e4)

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`

### 第六輪來源複核

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`

逐件複核 229 件，向既有 5 套增補 96 件，133 件仍缺版本或獨立發佈依據。累計開放 6,900 / 13,490 件（51.15%），未開放 6,590 件。京張路上卷的 92 幅按順序、尺寸和灰階縮圖比對。克利夫蘭藏卷使用館方 CC0 記錄，另 3 件 PDF 依書格分列藏本或分冊核准。

| 分類 | 套數 | 補充前件數 | 新增件數 | 涉及套數 | 目前件數 | 最近新增日期 |
|---|---:|---:|---:|---:|---:|---|
| 古籍 | 1200 | 2594 | 3 | 3 | 2597 | 2026-12-28 |
| 稿鈔本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 繪畫 | 437 | 2338 | 1 | 1 | 2339 | 2026-12-28 |
| 書法 | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| 碑拓 | 50 | 754 | 0 | 0 | 754 | 2026-12-28 |
| 輿圖 | 14 | 296 | 0 | 0 | 296 | 2026-12-28 |
| 影像 | 88 | 280 | 92 | 1 | 372 | 2026-12-28 |
| 全站 | 1970 | 6804 | 96 | 5 | 6900 | 2026-12-28 |

| 書格原頁及撰稿人 | 新增件數 | 站內書目 |
|---|---:|---|
| [京张路工撮影](https://old.shuge.org/ebook/jing-zhang-lu-gong-cuo-ying/) · 未曾 | 92 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8f9e3fb5931a0afe) |
| [御选唐宋诗醇](https://www.shuge.org/view/yu_xuan_tang_song_shi_chun/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6a53892d38f06af4) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [古今小说](https://www.shuge.org/view/gu_jin_xiao_shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c83049416c310386) |
| [新刻江湖历览杜骗新书](https://www.shuge.org/view/du_pian_xin_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/77368286faa49171) |

[Library of Congress · 2021668851](https://www.loc.gov/item/2021668851/) · [Cleveland Museum of Art · 1977.5 · CC0](https://www.clevelandart.org/art/1977.5) · [国立公文書館 · 二次利用](https://www.digital.archives.go.jp/secondary-use)

內容主題依題名和來源關鍵詞整理，20 個主題可交叉統計。4,244 套中 3,165 套至少有一家可辨的現藏機構，1,079 套待考。36 套有 71 條遞藏事件。並列機構可能各藏不同版本，不代表先後轉藏。空陣列表示暫無可靠事件。成書和開放日期不算入藏時間。

### 第五輪版本複核

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

逐件核對 895 件，31 套既有書目增補 86 件。累計開放 6,804 / 13,490 件（50.44%），仍有 6,686 件未開放。按書格原頁單列的版本、圖幅、卷次和容量核准，原頁只列 PDF 時不據此開放獨立影像。

| 分類 | 套數 | 補充前件數 | 新增件數 | 涉及套數 | 目前件數 | 最近新增日期 |
|---|---:|---:|---:|---:|---:|---|
| 古籍 | 1200 | 2565 | 29 | 22 | 2594 | 2026-12-28 |
| 稿鈔本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 繪畫 | 437 | 2334 | 4 | 3 | 2338 | 2026-12-28 |
| 書法 | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| 碑拓 | 50 | 704 | 50 | 5 | 754 | 2026-12-28 |
| 輿圖 | 14 | 293 | 3 | 1 | 296 | 2026-12-28 |
| 影像 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 全站 | 1970 | 6718 | 86 | 31 | 6804 | 2026-12-28 |

| 書格原頁及撰稿人 | 新增件數 | 站內書目 |
|---|---:|---|
| [万寿山五百罗汉图](https://old.shuge.org/ebook/wan-shou-shan-wu-bai-luo-han-tu/) · 未曾 | 39 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a5510b5263a7e9e1) |
| [颜勤礼碑](https://old.shuge.org/ebook/yan-qinli-bei/) · 未曾 | 7 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d68f017bbf9f72ed) |
| [说文解字系传](https://www.shuge.org/view/shuo_wen_jie_zi_ji_chuan/) · 未曾 | 4 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a57d155395fc8247) |
| [皇朝礼器图式](https://www.shuge.org/view/huang_chao_li_qi_tu_shi/) · 未曾 | 4 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/de25428e7179e88a) |
| [地图综要](https://www.shuge.org/view/di_tu_zong_yao/) · 未曾 | 3 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c1d356f4b00b5b6c) |
| [历代石刻墓志拓片.选辑](https://old.shuge.org/ebook/li-dai-shi-ke-mu-zhi-ta-pian/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/455d5d23f5238ab0) |
| [二刻拍案惊奇](https://old.shuge.org/ebook/er-ke-pai-an-jing-qi/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/1636357addc51323) |
| [九马图卷](https://www.shuge.org/view/jiu_ma_tu_juan/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/25fc750c3cc92e4d) |
| [重校韩夫人题红记](https://old.shuge.org/ebook/ti-hong-ji/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/fdea0d48f276b861) |
| [重订出像附释标注琵琶记](https://old.shuge.org/ebook/xin-ke-chong-ding-chu-xiang-fu-shi-biao-zhu-pi-pa-ji/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/ea1259eefc0ee5cc) |
| [喻世明言](https://old.shuge.org/ebook/yu-shi-ming-yan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/db882a3bf8e41d3e) |
| [一个澳大利亚人在中国](https://old.shuge.org/ebook/an-australian-in-china/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c17c5b82d3c42c69) |
| [石鼓砚拓本](https://old.shuge.org/ebook/shi-gu-yan-tuo-ben/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/92053dced3bcf34c) |
| [醒世恒言](https://old.shuge.org/ebook/xing-shi-heng-yan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d9c1dd6453bc0277) |
| [镌像古本西游证道书](https://www.shuge.org/view/juan_xiang_gu_ben_xi_you_zheng_dao_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f61633f6920d39f1) |
| [新撰醋葫芦小说](https://old.shuge.org/ebook/xin-zhuan-cu-hu-lu-xiao-shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/641ad7118cd8c4ec) |
| [今古奇观](https://old.shuge.org/ebook/jin-gu-qi-guan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9c2b3273aba2b58f) |
| [All men are brothers](https://old.shuge.org/ebook/all-men-are-brothers/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/b9d3dd7ba74ba997) |
| [樱华八十图](https://old.shuge.org/ebook/ying-hua-ba-shi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/683835f3be2b0b44) |
| [吴郡名贤图传赞](https://www.shuge.org/view/wu_jun_ming_xian_tu_zhuan_zan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/32a3845c1311591f) |
| [神佛在中国](https://old.shuge.org/ebook/von-chinas-gottern/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/3815572016698b92) |
| [四种争奇](https://old.shuge.org/ebook/si-zhong-zheng-qi/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/10f97c16cb1331b2) |
| [狐媚丛谈](https://www.shuge.org/view/hu_mei_cong_tan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/b09ea0ac8cf782da) |
| [明宣宗行乐图卷](https://old.shuge.org/ebook/ming-xuan-zong-xing-le-tu-juan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d4e5895311c0c411) |
| [新镌全像一见赏心编](https://old.shuge.org/ebook/yi-jian-shang-xin-bian/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/dfefc46a9aedf11e) |
| [新镌批评绣像玉娇梨小传](https://old.shuge.org/ebook/yu-jiao-li/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8134129743e0b879) |
| [贯华堂第六才子书](https://old.shuge.org/ebook/guan-hua-tang-di-liu-cai-zi-shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/0d553a3b7c0c22a9) |
| [新编剿闯小说](https://old.shuge.org/ebook/xin-bian-jiao-chuang-xiao-shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/57c6154360030599) |
| [摘锦奇音](https://old.shuge.org/ebook/zhai-jin-qi-yin/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/db69c8336b52df18) |
| [科罗曼德海岸植物图谱](https://old.shuge.org/ebook/plants-of-the-coast-of-coromande/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/cf9134d5cc09916c) |
| [南巡盛典](https://www.shuge.org/view/nan_xun_sheng_dian/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/e740f8939faea0b6) |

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
