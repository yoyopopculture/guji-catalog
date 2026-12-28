import csv
import hashlib
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import catalog as c
import explorer
import sync_site as sync


class TestCatalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = c.build()

    def test_source_overlap(self):
        a = c.totals(self.db)
        self.assertEqual(a["new_records"] + a["old_records"] - a["books"],
                         self.db.execute("select count(*) from (select book_id from listings group by book_id having count(distinct series)=2)").fetchone()[0])
        self.assertEqual(a["matched"] + a["source_only"], a["books"])
        self.assertEqual(
            self.db.execute(
                "SELECT count(*) FROM books WHERE status='source_only' AND reader_url IS NOT NULL"
            ).fetchone()[0],
            0,
        )

    def test_same_title_different_records(self):
        found = self.db.execute(
            "SELECT status FROM books WHERE source_title='史记'"
        ).fetchall()
        self.assertEqual(set(found), {("matched",), ("source_only",)})

    def test_dates_are_distinct(self):
        work, item = self.db.execute(
            "SELECT work_period,item_period FROM books WHERE title='史記'"
        ).fetchone()
        self.assertEqual((work, item), ("西漢", "南宋慶元年間"))
        event, period, exposure = self.db.execute(
            "SELECT event,period,item_period FROM production p JOIN books b ON b.id=p.book_id WHERE title='天龍山石窟'"
        ).fetchone()
        self.assertEqual(event, "出版")
        self.assertIn("1922", period)
        self.assertNotEqual(exposure, period)

    def test_countries_by_group(self):
        r = self.db.execute(
            "SELECT DISTINCT country,scope FROM item_origins i JOIN books b ON b.id=i.book_id WHERE b.title='毛詩品物圖考'"
        ).fetchall()
        self.assertEqual(set(r), {("中國", "domestic"), ("日本", "foreign")})

    def test_notes_and_review(self):
        row = self.db.execute(
            "SELECT description,source_keywords,source_features,source_byline FROM books "
            "WHERE source_title='问经堂印谱'"
        ).fetchone()
        self.assertIn("全书共三集", row[0])
        self.assertIn("蓝印本", row[1])
        self.assertIn("单鱼尾", row[2])
        self.assertEqual(row[3], "未曾")
        self.assertIn("問經堂印譜", {r[1] for r in c.search(self.db, "九百三十五方印")})
        data = json.loads((c.ROOT / "snapshot.json").read_text(encoding="utf-8"))["coverage"]
        self.assertEqual(sum(data["batches"].values()), 6947)
        self.assertEqual(self.db.execute(
            "SELECT count(*), count(DISTINCT book_id), count(review_evidence) "
            "FROM items WHERE review_batch='recheck'"
        ).fetchone(), (129, 10, 129))
        self.assertEqual(self.db.execute(
            "SELECT count(*), count(DISTINCT book_id), count(review_evidence) "
            "FROM items WHERE review_batch='versions'"
        ).fetchone(), (86, 31, 86))
        self.assertEqual(self.db.execute(
            "SELECT count(DISTINCT book_id) FROM items WHERE review_batch='supplement'"
        ).fetchone()[0], 62)
        self.assertEqual(self.db.execute(
            "SELECT count(*), count(DISTINCT book_id), count(review_evidence) "
            "FROM items WHERE review_batch='sources'"
        ).fetchone(), (96, 5, 96))
        records = sync.load_site((c.ROOT / "data/site.json").read_bytes())["books"]
        expected = {r["id"]: (r["topics"], r["custodians"], r["custody_history"]) for r in records}
        self.assertEqual(len(expected), 1971)
        self.assertTrue(all(all(fields) for fields in expected.values()))
        actual = self.db.execute(
            "SELECT id,topics,custodians,custody_history FROM books WHERE status='matched'"
        )
        self.assertEqual({key: tuple(values) for key, *values in actual}, expected)
        self.assertEqual(self.db.execute(
            "SELECT book_id,format,count(*),count(DISTINCT group_id),count(review_evidence) "
            "FROM items WHERE review_batch='attachments' GROUP BY book_id,format ORDER BY book_id"
        ).fetchall(), [("82c8872ac28c62d1", "pdf", 3, 3, 3), ("d8c2ec1bf47d02e4", "jpeg", 13, 1, 13)])
        self.assertEqual(self.db.execute(
            "SELECT count(*),count(DISTINCT book_id),count(DISTINCT group_id),count(review_evidence) "
            "FROM items WHERE review_batch='holdings' AND format='pdf'"
        ).fetchone(), (31, 6, 6, 31))
        data["totals"]["filed"] += 1
        with self.assertRaisesRegex(ValueError, "inventory balance"):
            c.check_coverage(self.db, data)

    def test_projection(self):
        site = sync.load_site((c.ROOT / "data/site.json").read_bytes())
        stats = self.db.execute("SELECT * FROM site_stats").fetchall()
        self.assertEqual(len(stats), 8)
        for kind, sets, readable, files, remaining, version in stats:
            row = site["totals"] if kind == "全站去重" else site["kinds"][kind]
            self.assertEqual((sets, readable, files, remaining), tuple(row[k] for k in sync.METRICS))
            self.assertEqual(version, site["version"])
        self.assertEqual(len(site["books"]), 1971)
        self.assertEqual(sum(len(b["files"]) for b in site["books"]), 6947)
        rows = self.db.execute("SELECT id,item_period,access,rights_note FROM items").fetchall()
        self.assertEqual(set(rows), {(f["id"], f["item_period"], f["access"], f["rights_note"])
                                    for b in site["books"] for f in b["files"]})
        self.assertEqual(self.db.execute(
            "SELECT count(*) FROM books WHERE access='catalog_only' AND status='source_only'"
        ).fetchone()[0], 44)
        self.assertEqual(self.db.execute(
            "SELECT count(*) FROM books WHERE description LIKE '%主本製作年代為%書格所附%'"
        ).fetchone()[0], 6)
        def rehash():
            site.pop("version")
            content = json.dumps(site, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            site["version"] = hashlib.sha256(content.encode()).hexdigest()
            return sync.encode(site)

        site["books"][0]["files"][0]["access"] = "invalid"
        with self.assertRaisesRegex(ValueError, "site version"):
            sync.load_site(sync.encode(site))
        with self.assertRaisesRegex(ValueError, "item access"):
            sync.load_site(rehash())
        site["books"][0]["files"][0]["path"] = "not public"
        with self.assertRaisesRegex(ValueError, "item fields"):
            sync.load_site(rehash())
        with self.assertRaisesRegex(ValueError, "duplicate field"):
            sync.load_site('{"files":[],"files":[]}')
        site["kinds"]["古籍"]["remaining"] += 1
        with self.assertRaisesRegex(ValueError, "remaining total"):
            sync.check_stats(site["totals"], site["kinds"])

    def test_source_boundary(self):
        first = json.loads((c.ROOT / "data/site.json").read_bytes())["books"][0]
        with self.assertRaisesRegex(ValueError, "unexpected or duplicate book"):
            sync.project([], [], {"books": [first]})
        book = {"id": first["id"], "status": "matched"}
        with self.assertRaisesRegex(ValueError, "unexpected or duplicate item"):
            sync.project([book], [], {"books": [first]})
        with self.assertRaisesRegex(ValueError, "incomplete source cohort"):
            sync.project([book], [], {"books": []})

    def test_search(self):
        self.assertIn(
            "澄衷蒙學堂字課圖說", {r[1] for r in c.search(self.db, "字课图说")}
        )
        self.assertTrue(c.search(self.db, "醫說"))
        self.assertEqual(c.search(self.db, "' OR 1=1 --"), [])

    def test_boundaries(self):
        for value in (
            "=SUM(A2)",
            " +1",
            "@x",
            "bad\ncell",
            "https://example.org",
            "/srv/test",
        ):
            with self.assertRaises(ValueError):
                c.safe({"title": value})
        with self.assertRaises(ValueError):
            c.insert(
                self.db,
                "books",
                {
                    "id": "0" * 16,
                    "source_url": "https://invalid/",
                    "status": "source_only",
                },
            )
        with self.assertRaises(ValueError):
            c.insert(self.db, "items", {"path": "hidden"})

    def test_missing_item(self):
        with self.assertRaises(ValueError):
            with self.db:
                self.db.execute(
                    "DELETE FROM items WHERE id=(SELECT min(id) FROM items)"
                )
                c.validate(self.db)

    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)
            c.export(self.db, dest)
            with (dest / "bibliography.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(len(list(csv.DictReader(f))), c.totals(self.db)["books"])
            db = sqlite3.connect(dest / "guji.sqlite3")
            self.assertEqual(c.totals(db), c.totals(self.db))
            db.close()

    def test_html(self):
        db = c.build()
        content = explorer.render(db)
        db.close()
        records = json.loads(
            content.split('type="application/json">')[1].split("</script>")[0]
        )
        self.assertEqual(len(records), c.totals(self.db)["books"])
        self.assertEqual(sum(b["item_count"] for b in records), c.totals(self.db)["items"])
        self.assertNotIn("%%SNAPSHOT%%", content)
        self.assertNotIn("%%STATS%%", content)
        self.assertEqual(sum(len(g["items"]) for b in records for g in b["groups"].values()), 6947)
