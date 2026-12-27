import csv
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import catalog as c
import explorer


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
