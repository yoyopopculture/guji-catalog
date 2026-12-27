<!-- doc:README:en -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · **English** · [Français](../fr/README.md) · **[Compare six languages](../../parallel/README.md)**

**Guide** · [Design](DESIGN.md) · [Data dictionary](DATA.md) · [Data licence](RIGHTS.md) · [MIT licence](MIT.md) · [Original licence](../../../LICENSE)

<!-- content -->
# YoyoPop · Guji Catalog

Start with a catalogue record to compare when and where different editions were produced, examine the evidence and open the digital copies. The catalogue draws on both Shuge sites and covers rare books, manuscripts, paintings, calligraphy, rubbings, maps and photographs.

[Current Shuge collection](https://www.shuge.org/collections/) · [Earlier Shuge catalogue](https://old.shuge.org/ebooks/) · [Read on YoyoPop](https://culture.yoyopop.net/guji/shuge/) · [Data dictionary and checks](DATA.md) · [Data licence](RIGHTS.md)

## Open repositories

[GitHub](https://github.com/yoyopopculture/guji-catalog) and [Gitee](https://gitee.com/YoyoPop/guji-catalog) publish identical records, edition comparisons and search tools. Compare the latest commit IDs on `main`. See [snapshot.json](../../../snapshot.json) for the data date and checksums.

## Snapshot of 27 December 2026

| Level | Count | Counting rule |
| --- | ---: | --- |
| Listings | 2,246 | 774 across 65 new pages and 1,472 across 165 old pages, including repeated entries |
| Distinct records | 2,015 | By canonical URL. Of 774 new and 1,464 old records, 223 occur in both |
| Matched sets | 1,970 | At least one approved item per set. The other 45 records have public metadata only |
| Description groups | 2,142 | Grouped by edition and production details, with 2,147 statements of origin or publication |
| Digital items | 6,589 | 3,852 PDFs, 2,602 JPEGs, 99 TIFFs and 36 PNGs |

A shared title does not establish identity. [《史記》](https://www.shuge.org/view/song_ben_shi_ji/) dates to the Western Han, while the recorded printing dates to the Qingyuan era of the Southern Song. [《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) has separate groups for Qing China and Edo Japan. [《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) distinguishes the age of the caves, the photographic exposure and the album publication year.

## Coverage and review rounds

All 2,015 distinct public Shuge records are included. Of these, 1,970 (97.77%) have at least one approved item and 45 have metadata only. Of 13,490 inventoried files, cumulative approvals rose from 1,034 (7.66%) to 4,620 (34.25%) and then 6,589 (48.84%). Derivatives and system files count toward the denominator, so the percentage cannot measure completeness of works.

Round two added 3,586 items. It cleared 309 of 310 pending records (1,692 items), added 1,197 from the old catalogue (1,875 items) and supplemented initial records with 19 items. Round three added 1,969 items (1,909 JPEG, 54 PDF, 6 TIFF) to 62 existing records. The number of matched records stayed constant. Of 8,870 pending files, 6,901 remain. The dataset distributes metadata for approved files only.

[Files outside the public collection](https://culture.yoyopop.net/guji/shuge/?info=restricted) · Each file has one primary reason. Of these, 361 are withheld or restricted, 1,581 unclassified and 4,959 fall into the seven groups below.

| Reason | Files | Next check |
| --- | ---: | --- |
| Related record, file or edition pending | 1,025 | Prioritize edition, volume, image order, dimensions and size (215 PDFs and 810 images) |
| Archives and video | 30 | Inspect 28 ZIP contents and check provenance and rights for 2 MP4s |
| Same title as an unpublished entry | 1,375 | Verify edition, holding institution and publication status |
| Berkeley rubbings | 1,415 | Check each accession number, publication evidence and terms |
| Monochrome and mobile derivatives | 1,046 | Identify separately only when provenance and permissions are clear |
| Identical copies | 32 | Link to existing records without double counting |
| System, index and documentation files | 36 | Retain for administration |

Candidates still need approval. Only aggregate figures are provided for these files. Individual records and downloads are excluded.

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
