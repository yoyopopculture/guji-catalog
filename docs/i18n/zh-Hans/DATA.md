<!-- doc:DATA:zh-Hans -->
**简体中文** · [繁體中文](../../DATA.md) · [日本語](../ja/DATA.md) · [한국어](../ko/DATA.md) · [English](../en/DATA.md) · [Français](../fr/DATA.md) · **[六语对照](../../parallel/DATA.md)**

[使用说明](README.md) · [设计](DESIGN.md) · **数据字典** · [数据授权](RIGHTS.md) · [MIT 许可](MIT.md) · [许可原文](../../../LICENSE)

<!-- content -->
# 数据字典与查核方法

本快照用 UTF-8 JSON Lines 保存，空白来源字段可省略。导出后缺字段为 SQL NULL 或空白 CSV 单元格。「待考」表示已处理该字段但证据不足。空白、待考与没有核准原件是三种不同状态。

## 四份资料

- **books**　每个规范来源网址一笔。id 为网址 UTF-8 的 SHA-256 前 16 个十六进制字符，仅作识别。source_url、source_title 保留原站链接和题名。title 为站内显示题名，无站内资料时沿用来源题名。matched 表示曾与原件对照，source_only 只提供来源。reader_url 只用于前者。item_count 为本次对照件数。
- **listings**　book_id 关联 books.id。series 的 new、old 分别对应新旧目录。page 为快照页码，随原站新增可能变动。listing_title 与 entry_url 保留当次目录题名及链接，可能重复或重定向。以 books.source_url 为引用主链接。
- **items**　id 为原件在本数据集的标识符。book_id、group_id 分别表示书目及著录组。format、bytes、item_period 分别为格式、字节数与本件制作或拍摄年代。未提供原件位置。ID 不能用作文件内容摘要。
- **production**　group_id 和 sequence 构成复合主键。每组只属于一条书目，可能有多笔制作记载。scope 取 domestic（中国境内）、foreign（国外）或 unknown（待考）。country 按版本当时国别或政权著录，period 为交代年代的原有表述，edition_date 为另行考定的制作年代，event 指明出版等事件，evidence 为依据与限定。制作地不由作者籍贯、现藏地或语言推算。

## 共用著录与分件权限

`data/site.json` 的 `version` 与 `snapshot.json` 的 `site_version` 相同。全站汇总见 `totals` 和 `kinds`，另导出为 `site_stats`。分件明细只涵盖原有书格对照范围。用 `python3 scripts/sync_site.py data/site.json` 重建对照，再执行 `make build`。

`books.site_description` 与 `books.site_rights_note` 提供站内说明及权利注记。书目 `access` 汇总全站可读版本，`mixed` 表示各件权限不同。分件以 `items.access` 与 `items.rights_note` 为准。可下载为 `download`，仅可阅读为 `read_only`，仅列书目为 `catalog_only`。这些状态只描述站内服务，转载须另查权利说明。

## 题名、年代和文献

books.category、era、subjects 为类型、分类分期和主题。新版依标签，旧版沿用可核准版本的既有分类，没有对照的旧版保留空值。分类分期不等于成书年。responsibility、imprint、holding、rights_note 摘自公开字段，可能包含同页不同版本的资料。legacy_statement 是旧版书名或出版标示。这些字段按来源保留原有文字，并未将每一项自动配给某一份原件。

work_label、work_period 描述成书、创作或所摄对象的年代。item_label、item_period 描述本版制作、拓印或拍摄年代。dating_note 记录判读依据。影像的出版年见 production.event，不以出版年替代拍摄年。不要把作者生卒、序跋、馆藏登记或上网日期直接当成作品年。

1,971 套中，404 套可列作品或对象分期，1,823 套至少一件可列本件年代，两者兼有 368 套，两栏均待考 112 套。共有 6,281 件原件可列本件分期。「可列分期」涵盖约年、时段及年号，不代表精确年份。

## 对照方式

1. 汇总书格新版 65 页、旧版 165 页的公开条目。旧站指向 new.shuge.org 的链接改用 www.shuge.org 核对。另核实《东都事略》与《宣大山西三镇图说》两条重定向，原链接保留于 listings。相同规范网址合并索引，仅同名不合并。
2. 对照 2,015 个详情页的 canonical 和题名。仅提取简短著录字段，去除 HTML、部分注释与多余空白，保留异题。编目快照与页面可能有时间差。
3. 书格详情快照采集于 2026-12-27。原有 6,916 件已核验，新增 31 件经只读检查，未逐页鉴定内容。资料库保留元数据与出处，不分发原件或未核准明细。
4. 原件 ID 由 book_id 和公开附件 ID 组合后取短摘要。著录组由 book_id 及组内公开附件 ID 排序组合后取短摘要。分组改变时 ID 可能改变。多版共用一条书目，著录组不等于独立的物理版本。
5. 对无核准对照的 44 笔来源不生成阅读网址、原件或推定年代。此状态并不表示来源未公开，也不表示与另一条已收书目无关。

## 标记与视图

| flags（可并存） | 说明 | 本版记录数 |
| --- | --- | ---: |
| title_variant | 目录与详情异题，部分是合辑收录的单种 | 21 |
| spacing | 正规化空白后题名一致 | 1 |
| redirect | 确认重定向 | 2 |
| same_title | 同题名但规范网址不同 | 77 |
| work_unknown | 作品或对象年代待考 | 1,567 |
| item_unknown | 至少一件本件年代待考 | 185 |
| multiple_groups | 同一书目有多组版本著录 | 149 |

bibliography 按书目汇总，review 收录带标记或仅有来源的记录，item_origins 将原件与对应制作著录连接。一组多笔制作记载时，item_origins 会重复出现同一原件，容量和件数请直接查 items。

重新验证公开详情时，可将自行合法取得的 HTML 快照按书目 ID 存到独立目录（不加扩展名），执行 `python3 scripts/catalog.py --compare /path/to/snapshots`。程序仅离线核对短字段，不会向来源站发出请求。校正后应重新核对公开范围、记录版本并更新 snapshot.json。现行快照可完全离线重建 SQLite 与 CSV，原件现况核验需要原件保管方另行操作。

## 书目提要与来源

description 是悠游泡泡按书格公开详情离线自动编写的中文检索提要，含原介绍出现的词语、相关题名、形制线索和本库对照情况。词语出现不等于主题判定，数字可能涉及其他版本。source_keywords 来自网页关键词及分类标签，source_features 记录数量、装帧或材料线索（1,134 条有记录）。原文和图片请查 source_url。

2,015 条均有提要、检索词和原页撰稿人 source_byline。书格撰稿人与古籍责任人 responsibility 分开记录。 八轮首次核准批次依次是 initial、catalog、supplement、recheck、versions、sources、attachments 和 holdings。第四轮核对题名、版本、分幅顺序、像素、容量及相关 PDF 的图像结构，items.review_evidence 记录各补件的核准依据。按 book_id 关联 books 的 source_title、source_byline 和 source_url，引用原页撰稿人未曾及悠游泡泡整理版本。新增同版附件后 group_id 可能变化，跨版本请用原件 id 对照。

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

内容主题取自题名和来源关键词，20 个主题可交叉统计。1,971 套中 1,308 套至少有一家可辨的现藏机构，663 套待考。36 套有 71 条递藏事件。并列机构可能各藏不同版本，不代表先后转藏。空数组表示暂无可靠事件。成书和开放日期不算入藏时间。
