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
            require(re.fullmatch("[a-f0-9]{16}", v), "invalid ID")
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
        if row["status"] == "matched":
            events = json.loads(row.get("custody_history", "null"))
            require(isinstance(events, list), "history")
            for event in events:
                require(isinstance(event, dict) and set(event) == {"date", "text"}
                        and all(isinstance(x, str) and x.strip() for x in event.values()), "event")
                safe(event)
            require(row.get("topics") and row.get("custodians"), "collection fields")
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
            == (READER + row["id"] if row["status"] == "matched" else None),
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
            "SELECT id FROM books EXCEPT SELECT book_id FROM listings",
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
    rest = coverage["restricted"]
    other = rest["other"]
    require(set(other) == {"derivative", "support", "archive_video", "duplicate",
                           "title_conflict", "version_pending", "berkeley"}, "review reasons")
    counts = [rest["withheld"], rest["unclassified"], *other.values()]
    require(all(type(n) is int and n >= 0 for n in counts), "restricted counts")
    require(sum(batches.values()) + sum(counts) == coverage["inventory_files"], "inventory balance")


def build(verify=True):
    db = sqlite3.connect(":memory:")
    db.executescript((ROOT / "schema.sql").read_text(encoding="utf-8"))
    for table in TABLES:
        for line in (
            (ROOT / "data" / f"{table}.jsonl").read_text(encoding="utf-8").splitlines()
        ):
            insert(db, table, json.loads(line))
    db.commit()
    validate(db)
    if verify:
        manifest = json.loads((ROOT / "snapshot.json").read_text(encoding="utf-8"))
        require(totals(db) == manifest["counts"], "snapshot counts")
        check_coverage(db, manifest["coverage"])
        for name in TABLES:
            data = (ROOT / "data" / f"{name}.jsonl").read_bytes()
            require(
                hashlib.sha256(data).hexdigest() == manifest["sha256"][name],
                "digest " + name,
            )
    return db


def totals(db):
    result = {
        name: db.execute("SELECT count(*) FROM " + name).fetchone()[0]
        for name in TABLES
    }
    for key, sql in {
        "matched": "SELECT count(*) FROM books WHERE status='matched'",
        "source_only": "SELECT count(*) FROM books WHERE status='source_only'",
        "groups": "SELECT count(DISTINCT group_id) FROM items",
        "bytes": "SELECT sum(bytes) FROM items",
        "work_dated": "SELECT count(*) FROM books WHERE work_period<>'待考'",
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
        for table in (*TABLES, "bibliography", "review"):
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
    for k, u in db.execute("SELECT id,source_url FROM books"):
        page = (folder / k).read_text(encoding="utf-8")
        title, meta = detail(page, u)
        cur = db.execute("SELECT * FROM books WHERE id=?", (k,))
        row = dict(zip((c[0] for c in cur.description), cur.fetchone()))
        extracted = notes(page, row)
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
           FROM books b JOIN listings l ON b.id=l.book_id LEFT JOIN production p ON b.id=p.book_id
           WHERE instr(b.title,?) OR instr(b.source_title,?) OR instr(l.listing_title,?)
              OR instr(b.responsibility,?) OR instr(b.legacy_statement,?) OR instr(p.country,?)
              OR instr(b.source_keywords,?) OR instr(b.description,?) OR instr(b.source_features,?)
           ORDER BY b.title,b.id"""
    return db.execute(sql, [term] * 9).fetchall()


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
