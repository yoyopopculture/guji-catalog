<!-- doc:README:zh-Hans -->
**简体中文** · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [English](../en/README.md) · [Français](../fr/README.md) · **[六语对照](../../parallel/README.md)**

**使用说明** · [设计](DESIGN.md) · [数据字典](DATA.md) · [数据授权](RIGHTS.md) · [MIT 许可](MIT.md) · [许可原文](../../../LICENSE)

<!-- content -->
# 悠游泡泡古籍资料库 · Guji Catalog

从一条书目查到不同版本的制作年代、来源国、著录依据及可阅读的原件。收录书格新旧站公开著录，古籍、稿钞本、书画、碑拓、舆图和影像一并编目。

[书格新版资源集](https://www.shuge.org/collections/) · [书格旧版目录](https://old.shuge.org/ebooks/) · [悠游泡泡在线阅读](https://culture.yoyopop.net/guji/shuge/) · [数据字典与查核方法](DATA.md) · [数据授权](RIGHTS.md)

## 开源项目

[GitHub](https://github.com/yoyopopculture/guji-catalog) 和 [Gitee](https://gitee.com/YoyoPop/guji-catalog) 同步发布同一份书目、版本对照及检索工具。在两站的 `main` 分支查看最新提交编号，即可核对版本。数据内容的日期和校验值以 [snapshot.json](../../../snapshot.json) 为准。

## 2026-12-27 快照

| 层级 | 数量 | 计数单位 |
| --- | ---: | --- |
| 目录条目 | 2,246 | 新版 65 页 774 条，旧版 165 页 1,472 条，含重复索引 |
| 独立著录 | 2,015 | 规范网址去重。新版 774 条，旧版 1,464 条，其中 223 条重叠 |
| 已对照原件 | 1,970 | 每套至少有一件核准原件。其余 45 条仅有公开书目 |
| 著录分组 | 2,142 | 依照原件的版本与制作信息分组，含 2,147 笔制作地或出版记载 |
| 数字原件 | 6,589 | PDF 3,852 件、JPEG 2,602 件、TIFF 99 件、PNG 36 件 |

同名不代表同一著录。例见[《史记》](https://www.shuge.org/view/song_ben_shi_ji/)，原著属西汉，所录版本为南宋庆元年间刊本。[《毛诗品物图考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/)包含中国清代与日本江户时代两组，[《天龙山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/)分列石窟年代、拍摄时间和影集出版年。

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
