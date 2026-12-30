PRAGMA foreign_keys=ON;
CREATE TABLE books(
 id TEXT PRIMARY KEY NOT NULL, title TEXT NOT NULL, source_title TEXT NOT NULL,
 source_url TEXT UNIQUE, status TEXT NOT NULL CHECK(status IN ('source_only','matched','compiled','reference')),
 reader_url TEXT UNIQUE, item_count INTEGER NOT NULL CHECK(item_count>=0),
 category TEXT, era TEXT, subjects TEXT, topics TEXT, custodians TEXT, custody_history TEXT, custody_note TEXT, reference_url TEXT, responsibility TEXT, imprint TEXT, holding TEXT,
 rights_note TEXT, legacy_statement TEXT, work_label TEXT, work_period TEXT, item_label TEXT,
 item_period TEXT, dating_note TEXT, flags TEXT NOT NULL,
 source_byline TEXT NOT NULL CHECK(length(trim(source_byline))>0),
 source_keywords TEXT NOT NULL CHECK(length(trim(source_keywords))>0),
 source_features TEXT, description TEXT NOT NULL CHECK(length(trim(description))>0),
 access TEXT NOT NULL CHECK(access IN ('download','read_only','mixed','catalog_only')),
 site_description TEXT, site_rights_note TEXT,
 CHECK((status='compiled' AND access='read_only' AND item_count>0 AND source_url IS NULL AND reader_url IS NULL)
    OR (status='reference' AND access='catalog_only' AND source_url IS NULL AND reader_url IS NULL)
    OR (status='source_only' AND access='catalog_only' AND item_count=0 AND reader_url IS NULL)
    OR (status='matched' AND topics IS NOT NULL AND custodians IS NOT NULL AND custody_history IS NOT NULL AND item_count>0 AND work_period IS NOT NULL
        AND (reader_url IS NULL)=(access='catalog_only')
        AND item_period IS NOT NULL AND category IS NOT NULL))
);
CREATE TABLE listings(
 book_id TEXT NOT NULL REFERENCES books, series TEXT NOT NULL CHECK(series IN ('new','old')),
 page INTEGER NOT NULL CHECK(page>0), listing_title TEXT NOT NULL, entry_url TEXT NOT NULL
);
CREATE TABLE production(
 group_id TEXT NOT NULL, book_id TEXT NOT NULL REFERENCES books,
 sequence INTEGER NOT NULL CHECK(sequence>0), scope TEXT NOT NULL CHECK(scope IN ('domestic','foreign','unknown')),
 country TEXT, period TEXT, edition_date TEXT, event TEXT, evidence TEXT,
 PRIMARY KEY(group_id, sequence), CHECK(scope!='foreign' OR length(coalesce(country,''))>0)
);
CREATE TABLE items(
 id TEXT PRIMARY KEY NOT NULL, book_id TEXT NOT NULL REFERENCES books, group_id TEXT NOT NULL,
 format TEXT NOT NULL CHECK(format IN ('pdf','jpeg','png','tiff','zip')),
 bytes INTEGER NOT NULL CHECK(bytes>0), item_period TEXT NOT NULL,
 review_batch TEXT NOT NULL CHECK(review_batch IN ('initial','catalog','supplement','recheck','versions','sources','attachments','holdings','compiled','addition')),
 review_evidence TEXT,
 access TEXT NOT NULL CHECK(access IN ('download','read_only','catalog_only')), rights_note TEXT NOT NULL,
 CHECK((review_batch IN ('recheck','versions','sources','attachments','holdings') AND review_evidence IS NOT NULL AND length(trim(review_evidence))>0)
    OR (review_batch NOT IN ('recheck','versions','sources','attachments','holdings') AND review_evidence IS NULL))
);
CREATE TABLE site_stats(
 category TEXT PRIMARY KEY NOT NULL, catalogued INTEGER NOT NULL, readable INTEGER NOT NULL,
 files INTEGER NOT NULL, remaining INTEGER NOT NULL, site_version TEXT NOT NULL
);
CREATE INDEX by_title ON books(title);
CREATE INDEX by_original_title ON books(source_title);
CREATE INDEX by_listing ON listings(book_id);
CREATE INDEX by_book ON items(book_id,group_id);
CREATE INDEX by_origin ON production(book_id,scope,country);
CREATE VIEW bibliography AS
 SELECT b.*, (SELECT count(DISTINCT i.group_id) FROM items i WHERE i.book_id=b.id) AS group_count,
 (SELECT sum(i.bytes) FROM items i WHERE i.book_id=b.id) AS total_bytes,
 (SELECT group_concat(DISTINCT p.country) FROM production p WHERE p.book_id=b.id) AS countries,
 (SELECT group_concat(DISTINCT l.listing_title) FROM listings l WHERE l.book_id=b.id) AS listing_titles,
 (SELECT count(*) FROM items i WHERE i.book_id=b.id AND i.access<>'catalog_only') AS readable_count
 FROM books b;
CREATE VIEW review AS SELECT * FROM bibliography WHERE flags<>'' OR status='source_only';
CREATE VIEW item_origins AS
 SELECT i.id AS item_id,i.book_id,i.group_id,i.format,i.bytes,i.item_period,p.sequence,p.scope,p.country,
 p.period,p.edition_date,p.event,p.evidence,i.review_batch,i.review_evidence,i.access,i.rights_note
 FROM items i JOIN production p ON (p.book_id=i.book_id AND p.group_id=i.group_id);
