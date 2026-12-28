"""Build a network-independent browser from the validated snapshot."""

from pathlib import Path
import json
import sqlite3
from catalog import ROOT, build


def render(db):
    db.row_factory = sqlite3.Row
    records = {}
    for r in db.execute("SELECT * FROM books ORDER BY status, title, id"):
        records[r["id"]] = dict(r, listings=[], groups={})
    for r in db.execute("SELECT * FROM listings"):
        records[r["book_id"]]["listings"].append(
            [r["series"], r["page"], r["listing_title"]]
        )
    for r in db.execute(
        "SELECT book_id,group_id,format,count(*) AS n FROM items GROUP BY book_id,group_id,format"
    ):
        g = records[r["book_id"]]["groups"].setdefault(
            r["group_id"], dict(formats=[], places=[], items=[])
        )
        g["formats"].append([r["format"], r["n"]])
    for r in db.execute("SELECT * FROM production ORDER BY group_id,sequence"):
        records[r["book_id"]]["groups"][r["group_id"]]["places"].append(dict(r))
    for r in db.execute("SELECT id,book_id,group_id,item_period,access,rights_note,review_batch,format,bytes FROM items ORDER BY id"):
        records[r["book_id"]]["groups"][r["group_id"]]["items"].append(
            [r["id"], r["item_period"], r["access"], r["rights_note"], r["review_batch"], r["format"], r["bytes"]]
        )
    stats = [dict(r) for r in db.execute("SELECT * FROM site_stats ORDER BY rowid")]
    raw = json.dumps(
        list(records.values()), ensure_ascii=False, separators=(",", ":")
    ).replace("<", r"\u003c")
    return (
        (ROOT / "scripts/explorer.html")
        .read_text(encoding="utf-8")
        .replace("%%STATS%%", json.dumps(stats))
        .replace("%%SNAPSHOT%%", raw)
    )


if __name__ == "__main__":
    dest = Path("dist")
    dest.mkdir(exist_ok=True)
    (dest / "index.html").write_text(render(build()), encoding="utf-8")
