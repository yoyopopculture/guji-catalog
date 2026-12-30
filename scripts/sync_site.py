"""Apply one verified public site projection to the full metadata catalogue."""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import tempfile

from catalog import READER, ROOT, TABLES, build, require, safe, totals

KINDS = ("古籍", "稿鈔本", "繪畫", "書法", "碑拓", "輿圖", "影像")
METRICS = ("catalogued", "readable", "files", "remaining")
SHARED = ("title", "category", "era", "topics", "custodians", "custody_history",
          "custody_note", "work_period", "item_period", "dating_note", "access")
ACCESS = {"catalog_only", "read_only", "download"}
ORIGIN = {"scope", "country", "period", "editionDate", "event", "evidence"}
SUMMARY = re.compile(r"(?:本庫記錄的[^。]+年代為[^。]*。)?本庫已對照 [0-9]+ 件原件。(?:其中現可閱 [0-9]+ 件。)?")


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "duplicate field")
    return result


def check_stats(totals, kinds):
    require(set(kinds) == set(KINDS), "seven categories")
    for name, row in [("total", totals), *kinds.items()]:
        fields = set(METRICS)
        if name == "total":
            fields.update(("scanned", "system", "filed"))
        require(set(row) == fields and all(type(v) is int and v >= 0 for v in row.values()),
                "invalid statistics")
        require(row["readable"] <= min(row["catalogued"], row["files"]), "readable count")
    require(totals["scanned"] == sum(totals[k] for k in ("files", "remaining", "system", "filed")),
            "inventory balance")
    # Books and their files can belong to more than one category.
    for key in METRICS:
        values = [r[key] for r in kinds.values()]
        require(max(values) <= totals[key] <= sum(values), "category totals")
    require(totals["remaining"] == sum(r["remaining"] for r in kinds.values()), "remaining total")


def load_site(raw):
    site = json.loads(raw, object_pairs_hook=unique)
    require(set(site) == {"version", "books", "totals", "kinds"}, "projection fields")
    version = site.pop("version")
    canonical = json.dumps(site, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    require(hashlib.sha256(canonical.encode()).hexdigest() == version, "site version")
    site["version"] = version
    check_stats(site["totals"], site["kinds"])
    require(isinstance(site["books"], list), "books array")
    for book in site["books"]:
        require(set(book) == {"id", "source", *SHARED, "description", "rights_note", "files"}, "book fields")
        text = {k: v for k, v in book.items() if k != "files"}
        require(all(isinstance(v, str) for v in text.values()), "book text")
        safe(text)
        require(set(book["category"].split("、")) <= set(KINDS), "category")
        require(isinstance(book["files"], list) and book["access"] in ACCESS | {"mixed"}, "book access")
        source = book["source"]
        require(source in ("shuge", "compiled", "reference"), "book source")
        # A matched Shuge book keeps its provenance when its last item is held.
        if source != "shuge":
            require((source == "reference") == (book["access"] == "catalog_only"), "reference access")
        require(book["files"] or source == "reference", "empty book")
        available = set()
        for item in book["files"]:
            require(set(item) == {"id", "item_period", "access", "rights_note", "origins", "source", "format", "bytes"}, "item fields")
            safe({k: v for k, v in item.items() if k != "origins"})
            require(item["access"] in ACCESS and item["item_period"] and
                    isinstance(item["rights_note"], str), "item access or dates")
            require(re.fullmatch("[a-f0-9]{16}", item["id"]) and item["bytes"] > 0, "item identity")
            if source == "shuge":
                require(item["source"] in ("shuge", "addition"), "item source")
            else:
                require(item["source"] == "compiled", "compiled item")
            require(item["source"] == "shuge" or item["access"] != "download", "metadata only")
            require(isinstance(item["origins"], list) and item["origins"], "empty origin")
            for origin in item["origins"]:
                require("scope" in origin and set(origin) <= ORIGIN, "origin fields")
                safe(origin)
                require(all(isinstance(v, str) for v in origin.values()), "origin text")
            if item["access"] != "catalog_only":
                available.add(item["access"])
        access = "mixed" if len(available) > 1 else next(iter(available), "catalog_only")
        require(book["access"] == access, "book and item access conflict")
    books = site["books"]
    totals = site["totals"]
    files = [item for b in books for item in b["files"]]
    require(len(books) == len({b["id"] for b in books}) == totals["catalogued"], "book coverage")
    require(len(files) == len({f["id"] for f in files}), "duplicate item")
    require(sum(f["access"] != "catalog_only" for f in files) == totals["files"], "file coverage")
    require(sum(b["access"] != "catalog_only" for b in books) == totals["readable"], "reading coverage")
    return site


def summary(row, readable):
    # Only replace the generated sentences. Supplementary copy notes are independent evidence.
    parts = []
    if row["item_period"] != "待考":
        parts.append(f"本庫記錄的{row['item_label']}年代為{row['item_period']}。")
    parts.append(f"本庫已對照 {row['item_count']} 件原件。")
    if row["item_count"] != readable:
        parts.append(f"其中現可閱 {readable} 件。")
    text, n = SUMMARY.subn(lambda _: "".join(parts), row["description"])
    require(n == 1, "unexpected source summary")
    return text


def project(books, items, site):
    # Keep the original bibliographic evidence. Rebuild all additions from the
    # current projection so corrections and withdrawals cannot leave stale rows.
    books = [b for b in books if b["status"] in ("matched", "source_only")]
    items = [i for i in items if i["review_batch"] not in ("compiled", "addition")]
    by_id = {r["id"]: r for r in books if r["status"] == "matched"}
    files = {r["id"]: r for r in items}
    for row in books:
        if row["status"] == "source_only":
            row["access"] = "catalog_only"
    production = []
    for book in site["books"]:
        key = book["id"]
        if book["source"] == "shuge":
            require(key in by_id, "unexpected or duplicate book")
            row = by_id.pop(key)
        else:
            row = dict(id=key, status=book["source"], source_title=book["title"],
                       source_byline="悠遊泡泡", source_keywords=book["topics"] or book["category"],
                       description=book["description"], item_label="本件", flags="")
            books.append(row)
        row["item_count"] = len(book["files"])
        row.update({k: book[k] for k in SHARED})
        row.update(site_description=book["description"], site_rights_note=book["rights_note"])
        groups = defaultdict(lambda: defaultdict(list))
        readable = 0
        for f in book["files"]:
            if f["source"] == "shuge":
                require(f["id"] in files, "unexpected or duplicate item")
                item = files.pop(f["id"])
                require(item["book_id"] == key, "item reassigned")
                require((item["format"], item["bytes"]) == (f["format"], f["bytes"]), "source file mismatch")
            else:
                # Separate items unless there is reviewed evidence for a shared group.
                gid = hashlib.sha256(("group:" + key + ":" + f["id"]).encode()).hexdigest()[:16]
                item = dict(id=f["id"], book_id=key, group_id=gid, format=f["format"],
                            bytes=f["bytes"], review_batch=f["source"])
                items.append(item)
            item.update({k: f[k] for k in ("access", "rights_note", "item_period")})
            readable += f["access"] != "catalog_only"
            origins = json.dumps(f["origins"], sort_keys=True, ensure_ascii=False)
            groups[item["group_id"]][origins].append(item)
        if book["source"] == "shuge":
            row["description"] = summary(row, readable)
            if readable:
                row["reader_url"] = READER + key
            else:
                row.pop("reader_url", None)
        for group, partitions in groups.items():
            for origins, part in partitions.items():
                gid = group
                if len(partitions) > 1:
                    # Split a legacy group only when current item evidence differs.
                    seed = "group:" + key + ":" + ",".join(sorted(i["id"] for i in part))
                    gid = hashlib.sha256(seed.encode()).hexdigest()[:16]
                    for item in part:
                        item["group_id"] = gid
                for n, origin in enumerate(json.loads(origins), 1):
                    if "editionDate" in origin:
                        origin["edition_date"] = origin.pop("editionDate")
                    fields = ("scope", "country", "period", "edition_date", "event", "evidence")
                    production.append(dict(group_id=gid, book_id=key, sequence=n,
                                           **{k: origin[k] for k in fields if k in origin}))
        flags = {
            "work_unknown": row["work_period"] == "待考",
            "item_unknown": any(f["item_period"] == "待考" for f in book["files"]),
            "multiple_groups": sum(map(len, groups.values())) > 1,
        }
        keep = [k for k in row["flags"].split(",") if k and k not in flags]
        row["flags"] = ",".join(keep + [k for k in flags if flags[k]])
    require(not by_id and not files, "incomplete source cohort")
    production.sort(key=lambda r: (r["group_id"], r["sequence"]))
    return {"books": books, "items": items, "production": production}


def sync(raw, root=ROOT):
    site = load_site(raw)
    data = root / "data"
    manifest = json.loads((root / "snapshot.json").read_bytes())
    source = {}
    for name in TABLES:
        content = (data / f"{name}.jsonl").read_bytes()
        require(hashlib.sha256(content).hexdigest() == manifest["sha256"][name],
                "source digest " + name)
        source[name] = [json.loads(line) for line in content.splitlines()]
    updates = project(source["books"], source["items"], site)
    with tempfile.TemporaryDirectory(dir=root) as directory:
        stage = Path(directory)
        dest = stage / "data"
        dest.mkdir()
        (dest / "site.json").write_bytes(raw)
        (dest / "listings.jsonl").write_bytes((data / "listings.jsonl").read_bytes())
        for name, rows in updates.items():
            path = dest / f"{name}.jsonl"
            path.write_text("".join(encode(r) + "\n" for r in rows), encoding="utf-8")
            manifest["sha256"][name] = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest["sha256"]["site"] = hashlib.sha256(raw).hexdigest()
        if manifest.get("site_version") != site["version"]:
            prefix, number = manifest["version"].rsplit(".", 1)
            manifest["version"] = f"{prefix}.{int(number)+1}"
        manifest["site_version"] = site["version"]
        if "nas_check" in manifest and "nas_check_scope" not in manifest:
            manifest["nas_check_scope"] = "shuge"
        manifest["coverage"] = dict(inventory_files=site["totals"]["scanned"],
                                    batches=dict(Counter(i["review_batch"] for i in updates["items"])),
                                    totals=site["totals"], kinds=site["kinds"])
        db = build(verify=False, root=stage)
        manifest["counts"] = totals(db)
        db.close()
        snapshot = stage / "snapshot.json"
        snapshot.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        build(root=stage).close()
        for path in [*(dest / f"{name}.jsonl" for name in updates), dest / "site.json", snapshot]:
            path.replace(root / path.relative_to(stage))
    print(manifest["version"], site["version"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projection", type=Path)
    sync(parser.parse_args().projection.read_bytes())
