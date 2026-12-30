<!-- doc:README:zh-Hans -->
**简体中文** · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [English](../en/README.md) · [Français](../fr/README.md) · **[六语对照](../../parallel/README.md)**

**使用说明** · [设计](DESIGN.md) · [数据字典](DATA.md) · [数据授权](RIGHTS.md) · [MIT 许可](MIT.md) · [许可原文](../../../LICENSE)

<!-- content -->
# 悠游泡泡古籍资料库 · Guji Catalog

## 全站公开元数据

| 收录套数 | 可读套数 | 自编可读 | 仅查目 | 分件记录 | 可阅分件 | 自编分件 | 旧目增补 | 停阅分件 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4,519 | 4,244 | 2,274 | 275 | 11,824 | 11,813 | 4,355 | 522 | 11 |

只发布描述数据。分件含停阅版本，访问状态仅指阅读站。另保留 44 条书格原目，不计入全站套数。数据集不提供原件、图片或文件位置。

<!-- catalog:categories -->

## 七类总数与增补

括号内为相对书格原目累计新增的数量。旧目增补分件只增加件数。跨类书目和原件在各类分别统计，全站合计去重。

| 分类 | 收录书目（套） | 原件记录（件） | 可读书目（套） | 可阅原件（件） |
| --- | ---: | ---: | ---: | ---: |
| 古籍 | 2,311 (+1,111) | 3,987 (+1,346) | 2,169 (+970) | 3,981 (+1,343) |
| 稿钞本 | 204 (+154) | 486 (+141) | 183 (+133) | 486 (+141) |
| 绘画 | 1,336 (+899) | 3,641 (+1,302) | 1,258 (+821) | 3,636 (+1,301) |
| 书法 | 231 (+88) | 329 (+99) | 220 (+77) | 329 (+99) |
| 碑拓 | 210 (+159) | 2,262 (+1,505) | 202 (+151) | 2,262 (+1,505) |
| 舆图 | 122 (+108) | 431 (+135) | 117 (+103) | 431 (+135) |
| 影像 | 117 (+29) | 722 (+350) | 107 (+19) | 722 (+350) |
| **全站合计** | **4,519 (+2,548)** | **11,824 (+4,877)** | **4,244 (+2,274)** | **11,813 (+4,873)** |

<!-- /catalog:categories -->

从一条书目查到不同版本的制作年代、来源国、著录依据及可阅读的原件。收录书格新旧站公开著录，古籍、稿钞本、书画、碑拓、舆图和影像一并编目。

[书格新版资源集](https://www.shuge.org/collections/) · [书格旧版目录](https://old.shuge.org/ebooks/) · [悠游泡泡在线阅读](https://culture.yoyopop.net/guji/shuge/) · [数据字典与查核方法](DATA.md) · [数据授权](RIGHTS.md)

## 开源项目

[GitHub](https://github.com/yoyopopculture/guji-catalog) 和 [Gitee](https://gitee.com/YoyoPop/guji-catalog) 同步发布同一份书目、版本对照及检索工具。在两站的 `main` 分支查看最新提交编号，即可核对版本。数据内容的日期和校验值以 [snapshot.json](../../../snapshot.json) 为准。

## 2026-12-28 快照 · 书格来源目录

| 层级 | 数量 | 计数单位 |
| --- | ---: | --- |
| 目录条目 | 2,246 | 新版 65 页 774 条，旧版 165 页 1,472 条，含重复索引 |
| 独立著录 | 2,015 | 规范网址去重。新版 774 条，旧版 1,464 条，其中 223 条重叠 |
| 已对照原件 | 1,971 | 每套曾核对至少一件原件。另有 44 条仅收录来源书目 |
| 著录分组 | 2,210 | 依照原件的版本与制作信息分组，含 2,215 笔制作地或出版记载 |
| 数字原件 | 6,947 | PDF 3,940 件、JPEG 2,871 件、TIFF 100 件、PNG 36 件 |

同名不代表同一著录。例见[《史记》](https://www.shuge.org/view/song_ben_shi_ji/)，原著属西汉，所录版本为南宋庆元年间刊本。[《毛诗品物图考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/)包含中国清代与日本江户时代两组，[《天龙山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/)分列石窟年代、拍摄时间和影集出版年。

## 全站与来源目录的范围

阅读站、修复评估平台与本数据集共用[公开快照](../../../data/site.json)。全站七类统计包含自行整理的书目，跨类套件在总计中去重。离线版展开「全站七类统计」即可查看各类著录套数、可读套数、可读件数及[未开放件数](https://culture.yoyopop.net/guji/shuge/?info=restricted)。已归档的副本和系统文件另计。

```sql
SELECT category, catalogued, readable, files, remaining FROM site_stats;
```

## 历次核对

以下八轮数字记录历次核对进度。现行权限请查各件的 `items.access`。已对照的原件可能已暂停阅览。

### 前三轮核准记录

按书格详情页去重，2,015 条公开著录全部收录，1,971 条能对应至少一件核准原件（97.82%），44 条仅有书目。以盘点的 13,490 个普通文件为分母，三轮累计核准 1,034 件（7.66%）、4,620 件（34.25%）、6,589 件（48.84%）。分母包含衍生版和系统文件，不能用这个比例衡量藏书完整度。

第二轮新增 3,586 件。原待核 310 套中核准 309 套、1,692 件，旧版新增 1,197 套、1,875 件，首轮书目补齐 19 件。第三轮在既有 62 套下新增 1,969 件（1,909 JPEG、54 PDF、6 TIFF），套数未变。原待核 8,870 件扣除该批后余 6,901 件。数据集只提供这些核准原件的元数据。

### 第八轮馆藏附本核对

6 套书新增 31 件 PDF，共 9,720 页。天津图书馆藏《古逸丛书》补入 25 件，《急就篇》已另立书目。附图册的 100 幅插图逐幅对应正文。

[鸡峰普济方](https://www.shuge.org/view/ji_feng_pu_ji_fang/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/aca5f3ef5da71633) · [书集传](https://www.shuge.org/view/shu_ji_zhuan/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/385947f51b3dca87) · [新定九宫大成南北词宫谱](https://www.shuge.org/view/xin_ding_jiu_gong_da_cheng/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/86f743bcf7756855) · [精镌合刻三国水浒全传](https://old.shuge.org/ebook/he-ke-san-guo-shui-hu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2b2e3f9fed4a3a1d) · [古逸丛书](https://www.shuge.org/view/gu_yi_cong_shu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/a0514e1a97d4aeaf) · [南北宋志传通俗演义题评](https://old.shuge.org/ebook/nan-bei-song-zhi-zhuan-tong-su-yan-yi/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9cc0db11516a6834)

[2026-12-28 13:30:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T13%3A30%3A00) · 31 PDF · `items.review_batch = 'holdings'`

### 第七轮旧版与附件复核

旧版《御题棉花图》的墨拓、蓝拓与石刻拓并图木刻印本各立一组，与绘本分列。《一个博物学家在华西》另收威尔逊相关文书 13 张。

[御题棉花图](https://old.shuge.org/ebook/yu-ti-mian-hua-tu/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/82c8872ac28c62d1) · [一个博物学家在华西](https://old.shuge.org/ebook/a-naturalist-in-western-china/) · 未曾 · [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d8c2ec1bf47d02e4)

[2026-12-28 11:34:00 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T11%3A34%3A00) · 3 PDF · 13 JPEG · `items.review_batch = 'attachments'`

### 第六轮来源复核

[2026-12-28 09:30:06 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A30%3A06) · 3 PDF · 93 JPEG · `items.review_batch = 'sources'` · `items.review_evidence`

逐件复核 229 件，向已有 5 套增补 96 件，133 件仍缺版本或独立发布依据。累计开放 6,900 / 13,490 件（51.15%），未开放 6,590 件。京张路上卷的 92 幅按顺序、尺寸和灰度缩略图比对。克利夫兰藏卷使用馆方 CC0 记录，另 3 件 PDF 依据书格分列藏本或分册核准。

| 分类 | 套数 | 补充前件数 | 新增件数 | 涉及套数 | 当前件数 | 最近新增日期 |
|---|---:|---:|---:|---:|---:|---|
| 古籍 | 1200 | 2594 | 3 | 3 | 2597 | 2026-12-28 |
| 稿钞本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 绘画 | 437 | 2338 | 1 | 1 | 2339 | 2026-12-28 |
| 书法 | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| 碑拓 | 50 | 754 | 0 | 0 | 754 | 2026-12-28 |
| 舆图 | 14 | 296 | 0 | 0 | 296 | 2026-12-28 |
| 影像 | 88 | 280 | 92 | 1 | 372 | 2026-12-28 |
| 全站 | 1970 | 6804 | 96 | 5 | 6900 | 2026-12-28 |

| 书格原页及撰稿人 | 新增件数 | 站内书目 |
|---|---:|---|
| [京张路工撮影](https://old.shuge.org/ebook/jing-zhang-lu-gong-cuo-ying/) · 未曾 | 92 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/8f9e3fb5931a0afe) |
| [御选唐宋诗醇](https://www.shuge.org/view/yu_xuan_tang_song_shi_chun/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6a53892d38f06af4) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [古今小说](https://www.shuge.org/view/gu_jin_xiao_shuo/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/c83049416c310386) |
| [新刻江湖历览杜骗新书](https://www.shuge.org/view/du_pian_xin_shu/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/77368286faa49171) |

[Library of Congress · 2021668851](https://www.loc.gov/item/2021668851/) · [Cleveland Museum of Art · 1977.5 · CC0](https://www.clevelandart.org/art/1977.5) · [国立公文書館 · 二次利用](https://www.digital.archives.go.jp/secondary-use)

内容主题取自题名和来源关键词，20 个主题可交叉统计。4,244 套中 3,165 套至少有一家可辨的现藏机构，1,079 套待考。36 套有 71 条递藏事件。并列机构可能各藏不同版本，不代表先后转藏。空数组表示暂无可靠事件。成书和开放日期不算入藏时间。

### 第五轮版本复核

[2026-12-28 09:06:31 (UTC+8)](https://culture.yoyopop.net/guji/shuge/?info=additions&batch=2026-12-28T09%3A06%3A31) · 38 PDF · 47 JPEG · 1 TIFF · `items.review_batch = 'versions'` · `items.review_evidence`

逐件核对 895 件，31 套已有书目增补 86 件。累计开放 6,804 / 13,490 件（50.44%），仍有 6,686 件未开放。按书格原页单列的版本、图幅、卷次和容量核准，原页只列 PDF 时不据此开放独立图像。

| 分类 | 套数 | 补充前件数 | 新增件数 | 涉及套数 | 当前件数 | 最近新增日期 |
|---|---:|---:|---:|---:|---:|---|
| 古籍 | 1200 | 2565 | 29 | 22 | 2594 | 2026-12-28 |
| 稿钞本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 绘画 | 437 | 2334 | 4 | 3 | 2338 | 2026-12-28 |
| 书法 | 143 | 230 | 0 | 0 | 230 | 2026-12-28 |
| 碑拓 | 50 | 704 | 50 | 5 | 754 | 2026-12-28 |
| 舆图 | 14 | 293 | 3 | 1 | 296 | 2026-12-28 |
| 影像 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 全站 | 1970 | 6718 | 86 | 31 | 6804 | 2026-12-28 |

| 书格原页及撰稿人 | 新增件数 | 站内书目 |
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

### 第四轮逐件复核

2026-12-28 复核 1,055 件，10 套已有书目新增 129 件（116 张 JPEG、13 份 PDF）。累计核准 6,718 / 13,490 件（49.80%），1,970 套不变，仍有 6,772 件未开放。待核版本剩 895 件，一份相同图解转入重复项。28 个 ZIP 只查到中央目录，2 个 MP4 只有相关馆藏线索，均未开放。

以北京时间计，items.review_batch 的 initial、catalog、supplement 于 2026-12-27 开放，recheck 于 2026-12-28 开放。跨类书目分计，全站去重。补充已有书目的原件不增加套数。

| 分类 | 套数 | 补充前件数 | 新增件数 | 涉及套数 | 当前件数 | 最近新增日期 |
|---|---:|---:|---:|---:|---:|---|
| 古籍 | 1200 | 2554 | 11 | 5 | 2565 | 2026-12-28 |
| 稿钞本 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 绘画 | 437 | 2303 | 31 | 3 | 2334 | 2026-12-28 |
| 书法 | 143 | 229 | 1 | 1 | 230 | 2026-12-28 |
| 碑拓 | 50 | 618 | 86 | 1 | 704 | 2026-12-28 |
| 舆图 | 14 | 293 | 0 | 0 | 293 | 2026-12-27 |
| 影像 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 全站 | 1970 | 6589 | 129 | 10 | 6718 | 2026-12-28 |

| 书格原页及撰稿人 | 新增件数 | 站内书目 |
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

资料可直接从 [books.jsonl](../../../data/books.jsonl) 读取，每行一笔 UTF-8 JSON。Python 3.9 以上，仅使用标准库。以下指令在项目根目录执行，无须网络、账号或生产数据库。

```bash
python3 scripts/catalog.py --search 医说
python3 scripts/catalog.py --out dist
python3 scripts/explorer.py
python3 -m unittest discover -s tests
```

也可执行 `make build`。双击 `dist/index.html` 即可离线搜寻、比较版本。只有主动点选来源或阅读链接才需联网。电子表格用户可开启 `dist/bibliography.csv`，导入时将标识符指定为文字，以保留开头的零。使用 SQLite 的读者可开启 `dist/guji.sqlite3`。

### 查询同书的不同制作地

```sql
SELECT b.title, b.work_period, p.country, p.period, p.evidence
FROM books b JOIN production p ON p.book_id=b.id
WHERE b.source_title='毛诗品物图考'
ORDER BY p.country;
```

### 以件为单位统计格式和容量

```sql
SELECT format, count(*) AS files, sum(bytes) AS total_bytes
FROM items GROUP BY format;
```

## 查核与勘误

原始目录和详情采同日公开页面快照。已核对每条来源网址与题名，逐套对照阅读平台，逐件检查核准索引、大小、修改时间和文件格式签名。未对原件逐页验证，文件头检查不能证明整件完整或全书无缺。来源撤下或权利异动时，请以目前馆藏及阅读平台为准。

请用书目 ID、字段、修正值及可查来源提出勘误。不要在议题或提交中上传原件、账号资料、内网络径、下载凭证或未公开资料。

## 授权

数据整理采 [CC BY 4.0](RIGHTS.md)，代码及其文档采 [MIT](../../../LICENSE)。数据集不包含影像、古籍原件或完整网页，不代表任何馆藏机构授权转载原件。项目由悠游泡泡整理，与书格各自独立运作。

## 每周原件核对

每周一按北京时间核对已核准原件。snapshot.json 中的 nas_check 单独记录本次核对，不改变书目采集日期或首次开放日期。checked_on 为核对日期，verified 为文件大小和修改时间均符合核准记录的件数。changed 和 missing 分别列出发生变化和未找到的 items.id。核对不包括全文哈希或逐页鉴定。新增文件和替换版本须另行核准。
