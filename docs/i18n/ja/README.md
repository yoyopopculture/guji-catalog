<!-- doc:README:ja -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · **日本語** · [한국어](../ko/README.md) · [English](../en/README.md) · [Français](../fr/README.md) · **[6言語対照](../../parallel/README.md)**

**利用案内** · [設計](DESIGN.md) · [データ辞書](DATA.md) · [利用条件](RIGHTS.md) · [MITライセンス](MIT.md) · [英語原文](../../../LICENSE)

<!-- content -->
# 悠遊泡泡（YoyoPop）古典籍データベース · Guji Catalog

## サイト全体の公開メタデータ

| 収録点数 | 閲覧可能 | 独自目録で閲覧可能 | 書誌のみ | 資料記録 | 閲覧可能資料 | 独自資料 | 既存書誌への追加 | 閲覧停止 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,519 | 4,244 | 2,274 | 275 | 11,824 | 11,813 | 4,355 | 522 | 11 |

閲覧区分は閲覧サイトのものです。資料記録には閲覧停止分も含みます。書格の未照合44件は別枠です。原本、画像、保存場所は提供しません。

<!-- catalog:categories -->

## 分類別の総数と追加数

括弧内は書格の元目録からの累計追加数です。既存の書誌への追加は資料数だけに反映します。複数の分類に属する記録は各分類に計上し、全体では重複を除きます。

| 分類 | 収録書誌 | 資料記録 | 閲覧可能な書誌 | 閲覧可能な資料 |
| --- | ---: | ---: | ---: | ---: |
| 古典籍 | 2,311 (+1,111) | 3,987 (+1,346) | 2,169 (+970) | 3,981 (+1,343) |
| 稿鈔本 | 204 (+154) | 486 (+141) | 183 (+133) | 486 (+141) |
| 絵画 | 1,336 (+899) | 3,641 (+1,302) | 1,258 (+821) | 3,636 (+1,301) |
| 書跡 | 231 (+88) | 329 (+99) | 220 (+77) | 329 (+99) |
| 拓本 | 210 (+159) | 2,262 (+1,505) | 202 (+151) | 2,262 (+1,505) |
| 地図 | 122 (+108) | 431 (+135) | 117 (+103) | 431 (+135) |
| 写真 | 117 (+29) | 722 (+350) | 107 (+19) | 722 (+350) |
| **全体** | **4,519 (+2,548)** | **11,824 (+4,877)** | **4,244 (+2,274)** | **11,813 (+4,873)** |

<!-- /catalog:categories -->

一つの書誌から各版の制作年代、制作国、記述の根拠を調べ、デジタル資料を閲覧できます。書格の新旧両サイトの公開書誌を基に、古典籍、稿本・写本、書画、碑拓、地図、写真を収録しています。

[書格の新コレクション](https://www.shuge.org/collections/) · [書格の旧目録](https://old.shuge.org/ebooks/) · [YoyoPopで閲覧](https://culture.yoyopop.net/guji/shuge/) · [データ辞書と検証方法](DATA.md) · [データの利用条件](RIGHTS.md)

## 公開リポジトリ

[GitHub](https://github.com/yoyopopculture/guji-catalog) と [Gitee](https://gitee.com/YoyoPop/guji-catalog) に同じ書誌、版の対応情報、検索ツールを公開します。両サイトの `main` の最新コミットIDを比較できます。データの基準日とチェックサムは [snapshot.json](../../../snapshot.json) をご覧ください。

## 2026年12月28日時点の収録内容 · 書格の出典目録

| 区分 | 件数 | 数え方 |
| --- | ---: | --- |
| 目録項目 | 2,246 | 新目録65ページに774件、旧目録165ページに1,472件。重複を含む |
| 個別書誌 | 2,015 | 正規URLで重複を除外。新774件と旧1,464件のうち223件が共通 |
| 原資料と照合済みの書誌 | 1,971 | 各組で少なくとも1点を照合済み。ほか44件は出典書誌のみ |
| 記述グループ | 2,210 | 版と制作情報で分類。制作地または出版に関する記述は2,215件 |
| デジタル資料 | 6,947 | PDF 3,940点、JPEG 2,871点、TIFF 100点、PNG 36点 |

同じ書名でも別の書誌があります。[《史記》](https://www.shuge.org/view/song_ben_shi_ji/) の成立は前漢ですが、収録版は南宋の慶元年間の刊本です。[《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) は中国の清代と日本の江戸時代の二群に分かれます。[《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) では石窟の年代、撮影時期、写真集の出版年を区別します。

## サイトと目録の収録範囲

閲覧サイト、修復評価基盤、本データセットは同じ[公開スナップショット](../../../data/site.json)を使います。全7分類には独自に整理した書誌も含み、総数では重複を除きます。オフライン版の「全站七類統計」で登録組数、閲覧可能組数、閲覧可能点数、[非公開点数](https://culture.yoyopop.net/guji/shuge/?info=restricted)を確認できます。整理済みの複製とシステムファイルは別に集計します。

```sql
SELECT category, catalogued, readable, files, remaining FROM site_stats;
```

## 照合履歴

以下の8回分は過去の照合記録です。閲覧停止となった資料もあるため、現在の状態は各資料の `items.access` でご確認ください。

### 第3回までの記録

書格の公開ページを重複排除した 2,015 件をすべて収録し、1,971 件（97.82%）に承認済みの資料があり、44 件は書誌のみです。棚卸しした 13,490 ファイルのうち、承認済みは累計 1,034 件（7.66%）、4,620 件（34.25%）、6,589 件（48.84%）と増えました。分母には派生版と管理ファイルも含まれ、全巻の揃い具合は示しません。

第2回は 3,586 件を追加しました。保留 310 点のうち 309 点（1,692 件）、旧目録から 1,197 点（1,875 件）、初回分への補足 19 件です。第3回は既存の 62 点に 1,969 件（JPEG 1,909、PDF 54、TIFF 6）を追加し、対応書誌数は変わりません。保留 8,870 件のうち 6,901 件が残りました。承認済み資料についてはメタデータのみを配布します。

### 第8回　所蔵本と付録の照合

6 書目に PDF 31 件、計 9,720 ページを追加しました。天津図書館所蔵『古逸叢書』25 件には別途登録済みの『急就篇』を含めません。別冊挿絵 100 図は本文の画像と個別に照合しました。

[鸡峰普济方](https://www.shuge.org/view/ji_feng_pu_ji_fang/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/aca5f3ef5da71633) · [书集传](https://www.shuge.org/view/shu_ji_zhuan/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/385947f51b3dca87) · [新定九宫大成南北词宫谱](https://www.shuge.org/view/xin_ding_jiu_gong_da_cheng/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/86f743bcf7756855) · [精镌合刻三国水浒全传](https://old.shuge.org/ebook/he-ke-san-guo-shui-hu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2b2e3f9fed4a3a1d) · [古逸丛书](https://www.shuge.org/view/gu_yi_cong_shu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a0514e1a97d4aeaf) · [南北宋志传通俗演义题评](https://old.shuge.org/ebook/nan-bei-song-zhi-zhuan-tong-su-yan-yi/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9cc0db11516a6834)

[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

### 第7回　旧版と付録の照合

旧版『御題棉花図』の墨拓、藍拓、石刻拓と木版画を併用した版をそれぞれ別の組とし、絵画版と区別しました。『一個博物学家在華西』にはウィルソン関連文書の画像13点を追加しました。

[御题棉花图](https://old.shuge.org/ebook/yu-ti-mian-hua-tu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/82c8872ac28c62d1) · [一个博物学家在华西](https://old.shuge.org/ebook/a-naturalist-in-western-china/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d8c2ec1bf47d02e4)

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`

### 第6回の出典照合

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`

229 点を照合し、既存の 5 件に 96 点を追加。133 点は版または個別公開の根拠が不足しています。全 13,490 点中 6,900 点（51.15%）を公開し、6,590 点は未公開です。京張鉄道の上巻 92 点は順序・寸法・白黒の縮小画像を比較しました。クリーブランドの巻物は所蔵館の CC0 記録、PDF 3 点は書格が別記した所蔵本・分冊に基づきます。

| 分類 | 書誌数 | 追加前の点数 | 追加点数 | 対象書誌数 | 現在の点数 | 最終追加日 |
|---|---:|---:|---:|---:|---:|---|
| 古典籍 | 1200 | 2594 | 3 | 3 | 2597 | 2026-12-28 |
| 稿本・写本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 絵画 | 437 | 2338 | 1 | 1 | 2339 | 2026-12-28 |
| 書跡 | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| 拓本 | 50 | 754 | 0 | 0 | 754 | 2026-12-28 |
| 地図 | 14 | 296 | 0 | 0 | 296 | 2026-12-28 |
| 写真 | 88 | 280 | 92 | 1 | 372 | 2026-12-28 |
| 総計 | 1970 | 6804 | 96 | 5 | 6900 | 2026-12-28 |

| 書格の原ページと執筆者 | 追加点数 | 書誌 |
|---|---:|---|
| [京张路工撮影](https://old.shuge.org/ebook/jing-zhang-lu-gong-cuo-ying/) · 未曾 | 92 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8f9e3fb5931a0afe) |
| [御选唐宋诗醇](https://www.shuge.org/view/yu_xuan_tang_song_shi_chun/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6a53892d38f06af4) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [古今小说](https://www.shuge.org/view/gu_jin_xiao_shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c83049416c310386) |
| [新刻江湖历览杜骗新书](https://www.shuge.org/view/du_pian_xin_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/77368286faa49171) |

[Library of Congress · 2021668851](https://www.loc.gov/item/2021668851/) · [Cleveland Museum of Art · 1977.5 · CC0](https://www.clevelandart.org/art/1977.5) · [国立公文書館 · 二次利用](https://www.digital.archives.go.jp/secondary-use)

題名と出典の索引語に基づく 20 主題は重複可能です。4,244 件中 3,165 件で少なくとも一つの現所蔵機関を特定し、1,079 件は未詳です。36 件に 71 件の来歴を記録しました。複数の機関は別の伝本を含み、移管順を示しません。空の配列は来歴未確認を示します。成立・公開日は収蔵日と区別します。

### 第5回の版の照合

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

895 点を個別に照合し、既存の 31 件の書誌に 86 点を追加しました。公開済みは 13,490 点中 6,804 点（50.44%）、未公開は 6,686 点です。書格の原ページにある版、画像の寸法、巻の順序と容量を確認しました。PDF の記載だけでは個別画像を公開しません。

| 分類 | 書誌数 | 追加前の点数 | 追加点数 | 対象書誌数 | 現在の点数 | 最終追加日 |
|---|---:|---:|---:|---:|---:|---|
| 古典籍 | 1200 | 2565 | 29 | 22 | 2594 | 2026-12-28 |
| 稿本・写本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 絵画 | 437 | 2334 | 4 | 3 | 2338 | 2026-12-28 |
| 書跡 | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| 拓本 | 50 | 704 | 50 | 5 | 754 | 2026-12-28 |
| 地図 | 14 | 293 | 3 | 1 | 296 | 2026-12-28 |
| 写真 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 総計 | 1970 | 6718 | 86 | 31 | 6804 | 2026-12-28 |

| 書格の原ページと執筆者 | 追加点数 | 書誌 |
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
