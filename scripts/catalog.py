"""Validate the public snapshot and export a local SQLite database and CSV tables."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import tempfile
from source import uid, detail, notes

ROOT = Path(__file__).resolve().parents[1]
TABLES = ("books", "listings", "production", "items")
ALIAS = {
    "https://www.shuge.org/view/dong_dou_shi_lue/": "https://www.shuge.org/view/dong_du_shi_lue/",
    "https://www.shuge.org/view/san_zhen_tu_shuo": "https://www.shuge.org/view/san_zhen_tu_shuo/",
}
READER = "https://culture.yoyopop.net/guji/shuge/books/"


def require(test, message):
    if not test:
        raise ValueError(message)


def safe(row):
    for key, v in row.items():
        if v is None:
            continue
        if key in ("bytes", "item_count", "page", "sequence"):
            require(type(v) is int, "non-integer " + key)
            continue
        require(isinstance(v, str), "non-text " + key)
        if key in ("id", "book_id", "group_id"):
            require(re.fullmatch("[a-f0-9]{16}", v) or
                    (key != "group_id" and re.fullmatch("ref-[a-z0-9-]{1,48}", v)), "invalid ID")
        if key.endswith("_url"):
            continue
        require(
            not re.search(
                r"[\x00-\x1f]|@|://|(?:^|\s)(?:/mnt/|/srv/|/Users/|/private/)|(?:password|secret|token)\s*[:=]|\b(?:10|192\.168|127)\.[0-9]+\.",
                v,
                re.I,
            ),
            "unsafe text " + key,
        )
        require(not v.lstrip().startswith(("=", "+", "-", "@")), "formula in " + key)


def insert(db, table, row):
    fields = [t[1] for t in db.execute("PRAGMA table_info(" + table + ")")]
    require(set(row) <= set(fields), "unexpected column in " + table)
    safe(row)
    if table == "books":
        if row.get("reference_url"):
            require(row["reference_url"] in {
                "https://asia-archive.si.edu/object/F1939.37/",
                "https://www.clevelandart.org/art/1977.5",
                "https://www.digital.archives.go.jp/secondary-use",
                "https://www.loc.gov/item/2021668851/",
                "https://www.shuge.org/view/gu_jin_xiao_shuo/",
                "https://www.shuge.org/view/yu_xuan_tang_song_shi_chun/",
            }, "collection source")
        if row["status"] in ("matched", "compiled"):
            events = json.loads(row.get("custody_history", "null"))
            require(isinstance(events, list), "history")
            for event in events:
                require(isinstance(event, dict) and set(event) == {"date", "text"}
                        and all(isinstance(x, str) and x.strip() for x in event.values()), "event")
                safe(event)
            require(row.get("topics") and row.get("custodians"), "collection fields")
        if row["status"] in ("compiled", "reference"):
            require(not any(row.get(k) for k in ("source_url", "reference_url", "reader_url")), "unexpected URL")
            require(row["id"].startswith("ref-") == (row["status"] == "reference"), "book namespace")
        else:
            u = row["source_url"]
            require(
                re.fullmatch(
                    r"https://(?:www\.shuge\.org/view|old\.shuge\.org/ebook)/[A-Za-z0-9_%.-]+/",
                    u,
                )
                and uid(u) == row["id"],
                "source mismatch",
            )
            require(
                row.get("reader_url")
                == (READER + row["id"] if row["status"] == "matched" and row["access"] != "catalog_only" else None),
                "reader mismatch",
            )
    if table == "listings":
        u = row["entry_url"].replace("https://new.shuge.org/", "https://www.shuge.org/")
        require(
            re.fullmatch(
                r"https://(?:www\.shuge\.org/view|old\.shuge\.org/ebook)/[A-Za-z0-9_%.-]+/?",
                u,
            )
            and uid(ALIAS.get(u, u)) == row["book_id"],
            "listing mismatch",
        )
    db.execute(
        "INSERT INTO " + table + " VALUES (" + ",".join("?" for f in fields) + ")",
        [row.get(f) for f in fields],
    )


def validate(db):
    require(not db.execute("PRAGMA foreign_key_check").fetchall(), "foreign keys")
    for sql, err in [
        (
            "SELECT id FROM books WHERE item_count<>(SELECT count(*) FROM items WHERE book_id=books.id)",
            "item count",
        ),
        (
            "SELECT id FROM books WHERE status IN ('matched','source_only') EXCEPT SELECT book_id FROM listings",
            "no source listing",
        ),
        (
            "SELECT book_id,group_id FROM items EXCEPT SELECT book_id,group_id FROM production",
            "item without production",
        ),
        (
            "SELECT book_id,group_id FROM production EXCEPT SELECT book_id,group_id FROM items",
            "production without item",
        ),
        (
            "SELECT group_id FROM production GROUP BY group_id HAVING count(DISTINCT book_id)>1 OR max(sequence)<>count(*)",
            "group conflict",
        ),
        (
            "SELECT id FROM books WHERE status='source_only' AND (work_period IS NOT NULL OR item_period IS NOT NULL)",
            "unverified item dates",
        ),
    ]:
        require(not db.execute(sql).fetchone(), err)
    require(db.execute("PRAGMA integrity_check").fetchone() == ("ok",), "integrity")


def check_coverage(db, coverage):
    batches = dict(db.execute("SELECT review_batch,count(*) FROM items GROUP BY review_batch"))
    require(batches == coverage["batches"], "review batches")
    from sync_site import check_stats
    check_stats(coverage["totals"], coverage["kinds"])
    require(coverage["inventory_files"] == coverage["totals"]["scanned"], "scanned count")


def build(verify=True, root=ROOT):
    from sync_site import KINDS, METRICS, load_site, project
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    raw = (root / "data/site.json").read_bytes()
    site = load_site(raw)
    for key, entry in [("全站去重", site["totals"]), *((k, site["kinds"][k]) for k in KINDS)]:
        db.execute("INSERT INTO site_stats VALUES(?,?,?,?,?,?)",
                   (key, *(entry[k] for k in METRICS), site["version"]))
    rows = {}
    for table in TABLES:
        content = (root / "data" / f"{table}.jsonl").read_bytes()
        rows[table] = [json.loads(line) for line in content.splitlines()]
        for row in rows[table]:
            insert(db, table, row)
    db.commit()
    validate(db)
    if verify:
        manifest = json.loads((root / "snapshot.json").read_bytes())
        require(totals(db) == manifest["counts"], "snapshot counts")
        check_coverage(db, manifest["coverage"])
        require(manifest["site_version"] == site["version"] and
                all(manifest["coverage"][k] == site[k] for k in ("kinds", "totals")), "site coverage")
        require(hashlib.sha256(raw).hexdigest() == manifest["sha256"]["site"], "site digest")
        expected = project([dict(b) for b in rows["books"]], [dict(f) for f in rows["items"]], site)
        for name in TABLES:
            if name in expected:
                require(rows[name] == expected[name], "site mismatch " + name)
            data = (root / "data" / f"{name}.jsonl").read_bytes()
            require(hashlib.sha256(data).hexdigest() == manifest["sha256"][name], "digest " + name)
    return db


def totals(db):
    result = {
        name: db.execute("SELECT count(*) FROM " + name).fetchone()[0]
        for name in TABLES
    }
    for key, sql in {
        "matched": "SELECT count(*) FROM books WHERE status='matched'",
        "catalogued": "SELECT count(*) FROM books WHERE status<>'source_only'",
        "compiled": "SELECT count(*) FROM books WHERE status='compiled'",
        "reference": "SELECT count(*) FROM books WHERE status='reference'",
        "source_only": "SELECT count(*) FROM books WHERE status='source_only'",
        "readable_books": "SELECT count(DISTINCT book_id) FROM items WHERE access<>'catalog_only'",
        "readable_items": "SELECT count(*) FROM items WHERE access<>'catalog_only'",
        "groups": "SELECT count(DISTINCT group_id) FROM items",
        "bytes": "SELECT sum(bytes) FROM items",
        "work_dated": "SELECT count(*) FROM books WHERE work_period NOT IN ('待考','')",
        "items_dated": "SELECT count(*) FROM items WHERE item_period<>'待考'",
        "books_with_dated_items": "SELECT count(DISTINCT book_id) FROM items WHERE item_period<>'待考'",
        "new_records": "SELECT count(DISTINCT book_id) FROM listings WHERE series='new'",
        "old_records": "SELECT count(DISTINCT book_id) FROM listings WHERE series='old'",
    }.items():
        result[key] = db.execute(sql).fetchone()[0]
    return result


def export(db, directory):
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as temp:
        d = Path(temp)
        out = sqlite3.connect(d / "guji.sqlite3")
        db.backup(out)
        validate(out)
        out.close()
        for table in (*TABLES, "bibliography", "review", "site_stats"):
            cur = db.execute("SELECT * FROM " + table)
            with (d / (table + ".csv")).open(
                "w", encoding="utf-8-sig", newline=""
            ) as f:
                w = csv.writer(f, lineterminator="\n")
                w.writerow([k[0] for k in cur.description])
                w.writerows(cur)
        for f in d.iterdir():
            f.replace(directory / f.name)


def compare(db, folder):
    for k, u in db.execute("SELECT id,source_url FROM books WHERE source_url IS NOT NULL"):
        page = (folder / k).read_text(encoding="utf-8")
        title, meta = detail(page, u)
        cur = db.execute("SELECT * FROM books WHERE id=?", (k,))
        row = dict(zip((c[0] for c in cur.description), cur.fetchone()))
        extracted = notes(page, row)
        if row["status"] == "matched":
            # Current counts and supplemental evidence are curated separately.
            for data in (row, extracted):
                data["description"] = re.split(
                    "本庫記錄的|本庫已對照|主本製作年代為", data["description"], 1
                )[0]
        for field in ("source_byline", "source_features", "source_keywords", "description"):
            require(row[field] == extracted.get(field), "source drift " + k + " " + field)
        r = db.execute(
            "SELECT source_title,responsibility,imprint,holding,rights_note,legacy_statement FROM books WHERE id=?",
            (k,),
        ).fetchone()
        require(
            r
            == (
                title,
                *(
                    meta.get(f)
                    for f in (
                        "responsibility",
                        "imprint",
                        "holding",
                        "rights_note",
                        "legacy_statement",
                    )
                ),
            ),
            "source drift " + k,
        )


def search(db, term):
    sql = """SELECT DISTINCT b.id,b.title,b.work_period,b.item_period,b.item_count,b.source_url
           FROM books b LEFT JOIN listings l ON b.id=l.book_id LEFT JOIN production p ON b.id=p.book_id
           WHERE instr(b.title,?) OR instr(b.source_title,?) OR instr(l.listing_title,?)
              OR instr(b.responsibility,?) OR instr(b.legacy_statement,?) OR instr(p.country,?)
              OR instr(b.source_keywords,?) OR instr(b.description,?) OR instr(b.source_features,?)
              OR instr(b.site_description,?) OR instr(b.site_rights_note,?) OR instr(b.custodians,?)
              OR instr(b.dating_note,?) OR instr(b.item_period,?) OR instr(b.work_period,?)
              OR EXISTS (SELECT 1 FROM items i WHERE i.book_id=b.id
                         AND (instr(i.rights_note,?) OR instr(i.item_period,?) OR i.id=?))
           ORDER BY b.title,b.id"""
    return db.execute(sql, [term] * 18).fetchall()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out", type=Path, help="write SQLite and CSV files to a dedicated directory"
    )
    parser.add_argument("--search")
    parser.add_argument(
        "--compare", type=Path, help="offline public HTML directory keyed by source ID"
    )
    args = parser.parse_args()
    db = build()
    if args.compare:
        compare(db, args.compare)
    if args.out:
        export(db, args.out)
    if args.search:
        for row in search(db, args.search):
            print(*[s if s is not None else "—" for s in row], sep="\t")
    else:
        print(json.dumps(totals(db), ensure_ascii=False, indent=2))
