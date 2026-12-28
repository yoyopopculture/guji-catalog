<!-- doc:DATA:en -->
[简体中文](../zh-Hans/DATA.md) · [繁體中文](../../DATA.md) · [日本語](../ja/DATA.md) · [한국어](../ko/DATA.md) · **English** · [Français](../fr/DATA.md) · **[Compare six languages](../../parallel/DATA.md)**

[Guide](README.md) · [Design](DESIGN.md) · **Data dictionary** · [Data licence](RIGHTS.md) · [MIT licence](MIT.md) · [Original licence](../../../LICENSE)

<!-- content -->
# Data dictionary and verification

The snapshot uses UTF-8 JSON Lines. Blank source fields may be omitted and export as SQL NULL or empty CSV cells. 待考 indicates a field was examined but evidence was insufficient. A blank, an uncertain date and the absence of approved items are distinct.

## Four datasets

- **books** — One row per canonical source URL. id is the first 16 hexadecimal characters of the SHA-256 of its UTF-8 bytes, for identification only. source_url and source_title retain the link and title. title uses the local display title or falls back to the source. matched records a historical item match, source_only gives only the source. Only matched records have reader_url. item_count counts matched items.
- **listings** — book_id references books.id. series uses new and old for the respective catalogues. page is the page number at capture and may shift. listing_title and entry_url retain the listed title and link, including duplicates or redirects. Cite books.source_url.
- **items** — id identifies an item in this dataset. book_id and group_id identify the record and description group. format, bytes and item_period give format, byte count and production or exposure period. File locations are withheld. IDs are not content checksums.
- **production** — group_id and sequence form the composite primary key. Each group belongs to one record and may have several statements. scope is domestic (within China), foreign or unknown. country identifies the country or polity at production. period retains the source wording, edition_date the independently assessed date, event the action such as publication, and evidence the basis and qualifications. Never infer origin from the author's birthplace, current collection or language.

## Shared records and item access

The `version` in `data/site.json` equals `site_version` in `snapshot.json`. Site counts appear in `totals` and `kinds` and export as `site_stats`. Item details cover the original Shuge matches. Run `python3 scripts/sync_site.py data/site.json` to regenerate the tables, then `make build`.

`books.site_description` and `books.site_rights_note` give the site description and rights note. Book `access` summarizes readable versions on the site. `mixed` means permissions vary. Check `items.access` and `items.rights_note` for each item. `download` allows downloads, `read_only` allows viewing and `catalog_only` lists metadata only. Check reuse terms separately.

## Titles, dates and documentation

books.category, era and subjects record type, classification period and topics. New entries use tags. Old entries retain classifications of matched approved editions, leaving unmatched entries blank. Classification does not date composition. responsibility, imprint, holding and rights_note extract public fields that may cover several editions on one page. legacy_statement retains the earlier title or imprint. Preserve the wording without automatically assigning each statement to a file.

work_label and work_period describe composition, creation or the photographed subject. item_label and item_period date the edition, rubbing or exposure. dating_note records the evidence. See production.event for photographic publication, which may differ from exposure. An author's lifetime, preface, colophon, accession or upload date alone cannot date the work.

Of 1,971 sets, 404 have a period for the work or subject, 1,823 have at least one dated item, 368 have both and 112 have neither. Periods are available for 6,281 items and may be approximate dates, intervals or reign eras.

## Matching procedure

1. Collect public listings from 65 current and 165 earlier pages. Check old links to new.shuge.org on www.shuge.org. Verify redirects for 《東都事略》 and 《宣大山西三鎮圖說》 separately. Preserve the original links in listings. Merge identical canonical URLs only.
2. Compare canonical links and titles on 2,015 detail pages. Extract short fields, strip HTML, selected notes and excess whitespace, and retain title variants. The catalogue and detail pages may reflect different moments.
3. Shuge pages were captured on 2026-12-27. The 6,916 previously checked items are retained, and 31 additions were inspected read-only. This did not verify every page. The dataset contains metadata and sources. It excludes originals and individual records for withheld files.
4. Item IDs use a short digest of book_id and the public attachment ID. Group IDs combine book_id and sorted public attachment IDs in a short digest. Regrouping can change IDs. Several editions may share a record. A group need not represent a distinct physical edition.
5. For 44 sources without approved matches, generate no reader links, items or inferred dates. These sources may be public and may relate to other records.

## Flags and views

| Flags (may overlap) | Meaning | Records |
| --- | --- | ---: |
| title_variant | Listing and detail titles differ, sometimes an individual title within a collection | 21 |
| spacing | Titles agree after normalising whitespace | 1 |
| redirect | Verified redirect | 2 |
| same_title | Same title at different canonical URLs | 77 |
| work_unknown | Work or subject date unresolved | 1,567 |
| item_unknown | At least one item lacks a date | 185 |
| multiple_groups | Multiple edition groups for a single record | 149 |

bibliography summarises records. review contains flagged and source-only records. item_origins joins each item to production statements and repeats items when a group has multiple statements. Count files and bytes directly from items.

For a fresh comparison save lawfully obtained HTML snapshots in a separate directory named by record ID without extensions. Run `python3 scripts/catalog.py --compare /path/to/snapshots`. The tool compares short fields offline without contacting the source. After corrections check publication scope again, record the version and update snapshot.json. SQLite and CSV can be rebuilt offline. Current original files must be checked separately by their custodian.

## Record notes and sources

YoyoPop generates Chinese description notes offline from public Shuge pages. They identify terms in the introduction, related titles, physical clues and matched items. A mention does not establish subject classification. Quantities can concern other editions. source_keywords combines page keywords and categories. source_features records clues about extent, binding or materials for 1,134 records. See source_url for the complete introduction and images.

All 2,015 records have notes, keywords and a source_byline crediting the page writer, distinct from the creators in responsibility. First approval is labelled initial, catalog, supplement, recheck, versions, sources, attachments or holdings. For the fourth round, items.review_evidence gives the relevant checks on title, edition, sequence, dimensions, file size and PDF image structure. Join book_id to books.id for source_title, source_byline and source_url. Cite the page writer 未曾 and the YoyoPop revision. Adding files can change group_id. Match individual items across releases by id.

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

The 20 overlapping topics derive from titles and source keywords. Of 1,971 records, 1,308 identify at least one current holder and 663 are unresolved. There are 71 documented custody events for 36 records. Institutions may hold separate copies. Their order does not imply transfers. An empty array means no verified event. Creation and publication dates are distinct from acquisition dates.
