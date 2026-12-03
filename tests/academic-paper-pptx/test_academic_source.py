import importlib.util
from pathlib import Path
import tempfile
import unittest
import hashlib

SCRIPT=Path(__file__).resolve().parents[2]/"skills/academic-paper-pptx/scripts/qa_academic_source.py"
spec=importlib.util.spec_from_file_location("source_qa",SCRIPT)
qa=importlib.util.module_from_spec(spec)
spec.loader.exec_module(qa)

class SourceTests(unittest.TestCase):
    def setUp(self):
        t=tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root=Path(t.name)
        self.source={"claims":{"c":{"title":"Mechanism","evidence_ids":["e"]}},
                     "items":[{"id":"p","kind":"paragraph","claim_id":"c","source":"Paper §1","text":"A mechanism. A result.","emphasis":[{"text":"mechanism","role":"mechanism"}]},
                              {"id":"q","kind":"equation","claim_id":"c","source":"Paper Eq. 1","latex":"x^2"}]}
        self.ledger=[{"id":"e","source":"Paper","location":"§1","verified_against_source":True}]
    def test_source_structure(self):
        self.assertEqual(qa.inspect(self.source,self.ledger,self.root)["status"],"PASS_STRUCTURAL_ONLY")
    def test_unverified_evidence(self):
        self.ledger[0]["verified_against_source"]=False
        self.assertEqual(qa.inspect(self.source,self.ledger,self.root)["status"],"FAIL")
    def test_missing_mapping(self):
        self.source["claims"]["c"]["evidence_ids"]=["absent"]
        self.assertEqual(qa.inspect(self.source,self.ledger,self.root)["status"],"FAIL")
    def test_invalid_semantic_emphasis(self):
        for term in ("absent","A mechanism. A result."):
            self.source["items"][0]["emphasis"]=[{"text":term,"role":"result"}]
            self.assertEqual(qa.inspect(self.source,self.ledger,self.root)["status"],"FAIL")
    def test_order_and_lossless_split(self):
        blocks=[{"source_id":"p","kind":"paragraph","text":"A mechanism. "},
                {"source_id":"p","kind":"paragraph","text":"A result."},
                {"source_id":"q","kind":"equation","latex":"x^2"}]
        self.assertEqual(qa.inspect_order(self.source,blocks),[])
        self.assertTrue(qa.inspect_order(self.source,list(reversed(blocks))))
        blocks[0]["text"]="A mech"
        blocks[1]["text"]="anism. A result."
        self.assertTrue(qa.inspect_order(self.source,blocks))
    def test_figure_hash(self):
        asset=self.root/"figure.png"
        asset.write_bytes(b"synthetic fixture")
        self.source["items"].append({"id":"fig","kind":"figure","claim_id":"c","source_kind":"paper","source_locator":"Fig. 1","caption":"Figure","asset":"figure.png","sha256":hashlib.sha256(asset.read_bytes()).hexdigest()})
        self.assertEqual(qa.inspect(self.source,self.ledger,self.root)["status"],"PASS_STRUCTURAL_ONLY")
        asset.write_bytes(b"changed")
        self.assertEqual(qa.inspect(self.source,self.ledger,self.root)["status"],"FAIL")

if __name__=="__main__":
    unittest.main()
