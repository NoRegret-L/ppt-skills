import importlib.util
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[2] / "skills/academic-paper-pptx/scripts/deck_state.py"
spec = importlib.util.spec_from_file_location("deck_state", SCRIPT)
state = importlib.util.module_from_spec(spec)
spec.loader.exec_module(state)

class DeckStateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "source"
        self.root.mkdir()
        self.entry = self.root / "deck.html"
        self.a = '<section class="slide" data-slide-id="a"><div>Evidence A</div></section>'
        self.b = '<section class="slide" data-slide-id="b">Evidence B</section>'
        self.write(self.a + self.b)
        self.old = state.capture(self.root)

    def write(self, body):
        self.entry.write_text("<html><body>"+body+"</body></html>", encoding="utf-8")

    def test_local_change_and_lock(self):
        self.write(self.a + self.b.replace("Evidence B", "Revised B"))
        new = state.capture(self.root)
        self.assertEqual(state.compare(self.old,new,["a"])["changed"], ["b"])
        self.assertEqual(state.compare(self.old,new,["a"])["locked_conflicts"], [])
        self.assertEqual(state.compare(self.old,new,["b"])["locked_conflicts"], ["b"])

    def test_shared_asset_invalidates_every_page(self):
        (self.root/"theme.css").write_text("body {color:black}")
        result = state.compare(self.old,state.capture(self.root),["a"])
        self.assertTrue(result["full_review"])
        self.assertEqual(result["locked_conflicts"],["a"])

    def test_reordering_requires_full_review(self):
        self.write(self.b + self.a)
        self.assertTrue(state.compare(self.old,state.capture(self.root))["full_review"])

    def test_duplicate_and_missing_ids_rejected(self):
        for body in (self.a+self.a, '<section class="slide">X</section>'):
            self.write(body)
            with self.assertRaises(ValueError):
                state.capture(self.root)

    def test_unclosed_root_rejected(self):
        self.write('<section class="slide" data-slide-id="a">X')
        with self.assertRaises(ValueError):
            state.capture(self.root)

    def test_freeze_and_stale_receipt(self):
        receipt = state.freeze(self.root,self.old,"User approved revision 1")
        self.assertTrue(state.verify(self.root,receipt))
        self.write(self.a)
        self.assertFalse(state.verify(self.root,receipt))
        with self.assertRaises(ValueError):
            state.freeze(self.root,self.old,"User approved revision 1")

    def test_approval_required(self):
        with self.assertRaises(ValueError):
            state.freeze(self.root,self.old," ")

    def test_receipts_must_be_outside_source(self):
        with self.assertRaises(ValueError):
            state.outside(self.root,self.root/"receipt.json")

    def test_symlinks_rejected(self):
        (self.root/"alias").symlink_to(self.entry)
        with self.assertRaises(ValueError):
            state.capture(self.root)

if __name__ == "__main__":
    unittest.main()
