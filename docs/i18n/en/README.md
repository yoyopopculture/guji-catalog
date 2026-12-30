<!-- doc:README:en -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · **English** · [Français](../fr/README.md) · **[Compare six languages](../../parallel/README.md)**

**Guide** · [Design](DESIGN.md) · [Data dictionary](DATA.md) · [Data licence](RIGHTS.md) · [MIT licence](MIT.md) · [Original licence](../../../LICENSE)

<!-- content -->
# YoyoPop · Guji Catalog

## Public metadata across the library

| Titles | Readable titles | Locally catalogued, readable | Catalogue only | Item records | Readable items | Local items | Additions to Shuge titles | Withdrawn items |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,519 | 4,244 | 2,274 | 275 | 11,824 | 11,813 | 4,355 | 522 | 11 |

Access labels describe the reading site. Item counts include withdrawn editions. The 44 additional Shuge listings without a match are outside the site total. No originals, images or storage locations are included.

<!-- catalog:categories -->

## Totals and additions by category

Parentheses show cumulative additions to the original Shuge catalogue. New items for an existing title increase only the item count. Each category includes shared records. Site totals count each record once.

| Category | Titles | Item records | Readable titles | Readable items |
| --- | ---: | ---: | ---: | ---: |
| Rare books | 2,311 (+1,111) | 3,987 (+1,346) | 2,169 (+970) | 3,981 (+1,343) |
| Manuscripts | 204 (+154) | 486 (+141) | 183 (+133) | 486 (+141) |
| Paintings | 1,336 (+899) | 3,641 (+1,302) | 1,258 (+821) | 3,636 (+1,301) |
| Calligraphy | 231 (+88) | 329 (+99) | 220 (+77) | 329 (+99) |
| Rubbings | 210 (+159) | 2,262 (+1,505) | 202 (+151) | 2,262 (+1,505) |
| Maps | 122 (+108) | 431 (+135) | 117 (+103) | 431 (+135) |
| Photographs | 117 (+29) | 722 (+350) | 107 (+19) | 722 (+350) |
| **Site total** | **4,519 (+2,548)** | **11,824 (+4,877)** | **4,244 (+2,274)** | **11,813 (+4,873)** |

<!-- /catalog:categories -->

Start with a catalogue record to compare when and where different editions were produced, examine the evidence and open the digital copies. The catalogue draws on both Shuge sites and covers rare books, manuscripts, paintings, calligraphy, rubbings, maps and photographs.

[Current Shuge collection](https://www.shuge.org/collections/) · [Earlier Shuge catalogue](https://old.shuge.org/ebooks/) · [Read on YoyoPop](https://culture.yoyopop.net/guji/shuge/) · [Data dictionary and checks](DATA.md) · [Data licence](RIGHTS.md)

## Open repositories

[GitHub](https://github.com/yoyopopculture/guji-catalog) and [Gitee](https://gitee.com/YoyoPop/guji-catalog) publish identical records, edition comparisons and search tools. Compare the latest commit IDs on `main`. See [snapshot.json](../../../snapshot.json) for the data date and checksums.

## Snapshot of 28 December 2026 · Shuge source catalogue

| Level | Count | Counting rule |
| --- | ---: | --- |
| Listings | 2,246 | 774 across 65 new pages and 1,472 across 165 old pages, including repeated entries |
| Distinct records | 2,015 | By canonical URL. Of 774 new and 1,464 old records, 223 occur in both |
| Matched sets | 1,971 | At least one item was matched per set. A further 44 records have source metadata only |
| Description groups | 2,210 | Grouped by edition and production details, with 2,215 statements of origin or publication |
| Digital items | 6,947 | 3,940 PDFs, 2,871 JPEGs, 100 TIFFs and 36 PNGs |

A shared title does not establish identity. [《史記》](https://www.shuge.org/view/song_ben_shi_ji/) dates to the Western Han, while the recorded printing dates to the Qingyuan era of the Southern Song. [《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) has separate groups for Qing China and Edo Japan. [《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) distinguishes the age of the caves, the photographic exposure and the album publication year.

## Site and catalogue coverage

The reading site, conservation platform and dataset share a [public snapshot](../../../data/site.json). Seven categories include locally catalogued sets. Overall counts remove overlaps. Expand 全站七類統計 in the offline browser for catalogued and readable sets, readable files and [unavailable files](https://culture.yoyopop.net/guji/shuge/?info=restricted). Filed copies and system files are counted separately.

```sql
SELECT category, catalogued, readable, files, remaining FROM site_stats;
```

## Review history

The following eight rounds document past reviews. Check `items.access` for current availability. Some previously matched files may be suspended.

### First three rounds

All 2,015 distinct public Shuge records are included. Of these, 1,971 (97.82%) have at least one approved item and 44 have metadata only. Of 13,490 inventoried files, cumulative approvals rose from 1,034 (7.66%) to 4,620 (34.25%) and then 6,589 (48.84%). Derivatives and system files count toward the denominator, so the percentage cannot measure completeness of works.

Round two added 3,586 items. It cleared 309 of 310 pending records (1,692 items), added 1,197 from the old catalogue (1,875 items) and supplemented initial records with 19 items. Round three added 1,969 items (1,909 JPEG, 54 PDF, 6 TIFF) to 62 existing records. The number of matched records stayed constant. Of 8,870 pending files, 6,901 remain. The dataset distributes metadata for approved files only.

### Round eight · Library copies and supplements

Six titles gain 31 PDFs totalling 9,720 pages. The 25 Tianjin Library files for Gu Yi Cong Shu exclude Ji Jiu Pian, already catalogued separately. Each of the 100 images in the separate illustration volume matches an image in the text volumes.

[鸡峰普济方](https://www.shuge.org/view/ji_feng_pu_ji_fang/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/aca5f3ef5da71633) · [书集传](https://www.shuge.org/view/shu_ji_zhuan/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/385947f51b3dca87) · [新定九宫大成南北词宫谱](https://www.shuge.org/view/xin_ding_jiu_gong_da_cheng/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/86f743bcf7756855) · [精镌合刻三国水浒全传](https://old.shuge.org/ebook/he-ke-san-guo-shui-hu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2b2e3f9fed4a3a1d) · [古逸丛书](https://www.shuge.org/view/gu_yi_cong_shu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a0514e1a97d4aeaf) · [南北宋志传通俗演义题评](https://old.shuge.org/ebook/nan-bei-song-zhi-zhuan-tong-su-yan-yi/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9cc0db11516a6834)

[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

### Round seven · Earlier editions and attachments

The earlier cotton illustrations record has three separate groups for black rubbings, blue rubbings and rubbings with woodblock prints. The painted edition remains separate. A Naturalist in Western China gains 13 images of Wilson’s papers.

[御题棉花图](https://old.shuge.org/ebook/yu-ti-mian-hua-tu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/82c8872ac28c62d1) · [一个博物学家在华西](https://old.shuge.org/ebook/a-naturalist-in-western-china/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d8c2ec1bf47d02e4)

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`

### Sixth source review

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`

Of 229 files checked individually, 96 join five existing records. For 133, the edition or basis for separate release remains unclear. Open files now total 6,900 of 13,490 (51.15%), with 6,590 withheld. We compared order, dimensions and grayscale thumbnails for 92 railway photographs from volume one. The scroll is documented by Cleveland’s CC0 record. Shuge lists the three PDFs as separate copies or sections.

| Category | Records | Previous items | Added items | Records affected | Current items | Last addition |
|---|---:|---:|---:|---:|---:|---|
| Rare books | 1200 | 2594 | 3 | 3 | 2597 | 2026-12-28 |
| Manuscripts | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| Paintings | 437 | 2338 | 1 | 1 | 2339 | 2026-12-28 |
| Calligraphy | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| Rubbings | 50 | 754 | 0 | 0 | 754 | 2026-12-28 |
| Maps | 14 | 296 | 0 | 0 | 296 | 2026-12-28 |
| Photographs | 88 | 280 | 92 | 1 | 372 | 2026-12-28 |
| Total | 1970 | 6804 | 96 | 5 | 6900 | 2026-12-28 |

| Original Shuge page and author | Added items | Catalogue |
|---|---:|---|
| [京张路工撮影](https://old.shuge.org/ebook/jing-zhang-lu-gong-cuo-ying/) · 未曾 | 92 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8f9e3fb5931a0afe) |
| [御选唐宋诗醇](https://www.shuge.org/view/yu_xuan_tang_song_shi_chun/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6a53892d38f06af4) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [古今小说](https://www.shuge.org/view/gu_jin_xiao_shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c83049416c310386) |
| [新刻江湖历览杜骗新书](https://www.shuge.org/view/du_pian_xin_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/77368286faa49171) |

[Library of Congress · 2021668851](https://www.loc.gov/item/2021668851/) · [Cleveland Museum of Art · 1977.5 · CC0](https://www.clevelandart.org/art/1977.5) · [国立公文書館 · 二次利用](https://www.digital.archives.go.jp/secondary-use)

The 20 overlapping topics derive from titles and source keywords. Of 4,244 records, 3,165 identify at least one current holder and 1,079 are unresolved. There are 71 documented custody events for 36 records. Institutions may hold separate copies. Their order does not imply transfers. An empty array means no verified event. Creation and publication dates are distinct from acquisition dates.

### Fifth review of editions

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

We checked 895 files individually and added 86 items to 31 existing records. Of 13,490 files, 6,804 (50.44%) are now open and 6,686 remain outside the collection. We checked editions, image dimensions, volume order and sizes against Shuge’s listings. A PDF listing alone does not establish that separate images were released.

| Category | Records | Previous items | Added items | Records affected | Current items | Last addition |
|---|---:|---:|---:|---:|---:|---|
| Rare books | 1200 | 2565 | 29 | 22 | 2594 | 2026-12-28 |
| Manuscripts | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| Paintings | 437 | 2334 | 4 | 3 | 2338 | 2026-12-28 |
| Calligraphy | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| Rubbings | 50 | 704 | 50 | 5 | 754 | 2026-12-28 |
| Maps | 14 | 293 | 3 | 1 | 296 | 2026-12-28 |
| Photographs | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| Total | 1970 | 6718 | 86 | 31 | 6804 | 2026-12-28 |

| Original Shuge page and author | Added items | Catalogue |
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

### Fourth review

On 2026-12-28 we checked 1,055 files and added 129 items (116 JPEGs and 13 PDFs) to 10 existing records. The total is 6,718 of 13,490 files (49.80%) across the same 1,970 records. Of the 6,772 remaining files, 895 await edition checks. One duplicate diagram moved to identical copies. Only the central directories of 28 ZIPs were checked. Two MP4s had collection references only. All 30 remain excluded.

In Beijing time, items.review_batch values initial, catalog and supplement correspond to 2026-12-27, and recheck to 2026-12-28. Each category includes all its records. The total counts each record and item once. Adding files to existing records leaves the record count unchanged.

| Category | Records | Previous items | Added items | Records affected | Current items | Last addition |
|---|---:|---:|---:|---:|---:|---|
| Rare books | 1200 | 2554 | 11 | 5 | 2565 | 2026-12-28 |
| Manuscripts | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| Paintings | 437 | 2303 | 31 | 3 | 2334 | 2026-12-28 |
| Calligraphy | 143 | 229 | 1 | 1 | 230 | 2026-12-28 |
| Rubbings | 50 | 618 | 86 | 1 | 704 | 2026-12-28 |
| Maps | 14 | 293 | 0 | 0 | 293 | 2026-12-27 |
| Photographs | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| Total | 1970 | 6589 | 129 | 10 | 6718 | 2026-12-28 |

| Original Shuge page and author | Added items | Catalogue |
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

## Getting started

Read [books.jsonl](../../../data/books.jsonl) directly, one UTF-8 JSON object per line. Run the commands below from the repository root with Python 3.9 or later and its standard library. No network, account or production database is required.

```bash
python3 scripts/catalog.py --search 医说
python3 scripts/catalog.py --out dist
python3 scripts/explorer.py
python3 -m unittest discover -s tests
```

Alternatively run `make build`. Double-click `dist/index.html` to search and compare editions offline. Only source and reading links need a connection. Import `dist/bibliography.csv` with IDs set to text to keep leading zeros, or open `dist/guji.sqlite3` with SQLite.

### Compare production locations for one work

```sql
SELECT b.title, b.work_period, p.country, p.period, p.evidence
FROM books b JOIN production p ON p.book_id=b.id
WHERE b.source_title='毛诗品物图考'
ORDER BY p.country;
```

### Count files and bytes by format

```sql
SELECT format, count(*) AS files, sum(bytes) AS total_bytes
FROM items GROUP BY format;
```

## Verification and corrections

We captured the public listings and detail pages on the same day, checked every source URL and title, matched sets to the reader and checked each file against the approved index, size, modification time and format signature. We did not inspect every page. A matching header cannot establish file integrity or completeness of a volume. For withdrawals or rights changes consult the current holding institution and reader.

Report the record ID, field, proposed value and verifiable source. Keep originals, account details, internal paths, download credentials and unpublished material out of issues and commits.

## Licensing

[CC BY 4.0](RIGHTS.md) covers the compilation. [MIT](../../../LICENSE) covers code and its documentation. No images, originals or complete web pages are included. This release conveys no institutional permission to republish originals. YoyoPop maintains the project independently of Shuge.

## Weekly check of originals

Every Monday, Beijing time, we compare approved originals with their records. The nas_check entry in snapshot.json keeps this check separate from catalog acquisition and first publication dates. checked_on gives the date. verified counts files whose size and modification time match the approved record. changed and missing list the items.id values for files that differ or could not be found, respectively. We do not hash entire files or inspect individual pages in this check. New files and replacements require separate approval.
