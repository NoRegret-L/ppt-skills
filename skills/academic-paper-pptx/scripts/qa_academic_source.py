#!/usr/bin/env python3
"""Structural checks adapted from V3.7 source/evidence/semantic/figure gates.

Checks recorded provenance, never scholarly truth. The source plan is approved
content, not a claim that each item is a verbatim quotation from the paper.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROLES={"mechanism","result","limitation","term"}

def nonempty(v):
    return isinstance(v,str) and bool(v.strip())

def check_marks(item):
    text=item.get("text","")
    marks=item.get("emphasis",[])
    if not isinstance(text,str) or not isinstance(marks,list):
        return ["Invalid text or emphasis list"]
    issues,occupied=[],[]
    for mark in marks:
        if not isinstance(mark,dict):
            issues.append("Invalid emphasis mark")
            continue
        term,role=mark.get("text"),mark.get("role")
        if role not in ROLES:
            issues.append("Unknown semantic role")
        if not nonempty(term):
            issues.append("Blank emphasis")
            continue
        if term.strip()==text.strip() or re.search(r"[。！？!?](?:$|[^”’])",term):
            issues.append("Whole sentence/paragraph emphasis: "+term)
        if text.count(term)!=1:
            issues.append("Emphasis anchor must occur exactly once: "+term)
            continue
        start=text.index(term)
        end=start+len(term)
        if any(max(start,a)<min(end,b) for a,b in occupied):
            issues.append("Overlapping emphasis: "+term)
        occupied.append((start,end))
    return issues

def inspect(source,ledger,base):
    issues=[]
    if not isinstance(ledger,list) or not ledger:
        raise ValueError("Evidence ledger must be a nonempty array")
    records={}
    for row in ledger:
        rid=row.get("id")
        if not nonempty(rid) or rid in records:
            issues.append("Missing/duplicate evidence ID")
            continue
        records[rid]=row
        if row.get("verified_against_source") is not True:
            issues.append("Evidence not verified: "+rid)
        # V3.7 has both paper-version/locator and source/location records.
        if not (nonempty(row.get("source")) or (nonempty(row.get("paper_id")) and nonempty(row.get("paper_version")))):
            issues.append("Missing source identity: "+rid)
        if not (nonempty(row.get("location")) or nonempty(row.get("locator"))):
            issues.append("Missing source location: "+rid)
        if "slide_text" in row:
            for field in ("source_excerpt","claim","slide_text","placement"):
                if not nonempty(row.get(field)):
                    issues.append("Missing supplemental "+field+": "+rid)
    claims=source.get("claims",{})
    if not isinstance(claims,dict) or not claims:
        issues.append("Missing claims")
        claims={}
    for cid,claim in claims.items():
        if not nonempty(claim.get("title")):
            issues.append("Missing claim title: "+cid)
        ids=claim.get("evidence_ids")
        if not isinstance(ids,list) or not ids or any(x not in records for x in ids):
            issues.append("Missing evidence mapping: "+cid)
    seen=set()
    items=source.get("items",[])
    if not isinstance(items,list) or not items:
        raise ValueError("Source must contain ordered items")
    for item in items:
        iid=item.get("id")
        if not nonempty(iid) or iid in seen:
            issues.append("Missing/duplicate source item ID")
            continue
        seen.add(iid)
        if item.get("claim_id") not in claims:
            issues.append("Unknown claim: "+iid)
        kind=item.get("kind")
        if kind=="paragraph":
            if not nonempty(item.get("text")) or not nonempty(item.get("source")):
                issues.append("Missing paragraph content/source: "+iid)
            issues.extend(iid+": "+e for e in check_marks(item))
        elif kind=="equation":
            if not nonempty(item.get("latex")) or not nonempty(item.get("source")):
                issues.append("Missing original LaTeX/source: "+iid)
        elif kind=="table":
            if not nonempty(item.get("source")) or not item.get("headers") or not item.get("rows"):
                issues.append("Missing table content/source: "+iid)
        elif kind=="figure":
            if item.get("source_kind") not in ("user","paper","official") or not nonempty(item.get("source_locator")) or not nonempty(item.get("caption")):
                issues.append("Missing figure provenance: "+iid)
            derivation=item.get("derivation","original")
            if derivation=="faithful-redraw":
                if not nonempty(item.get("reason")) or not nonempty(item.get("original_url")):
                    issues.append("Undisclosed redraw: "+iid)
            elif derivation not in ("original","faithful-crop",None):
                issues.append("Unsupported figure derivation: "+iid)
            asset=Path(base)/item.get("asset","")
            if not asset.is_file() or hashlib.sha256(asset.read_bytes()).hexdigest()!=item.get("sha256"):
                issues.append("Figure file missing or SHA-256 mismatch: "+iid)
        else:
            issues.append("Unknown item kind: "+iid)
    return {"status":"FAIL" if issues else "PASS_STRUCTURAL_ONLY","items":len(seen),"evidence":len(records),"issues":issues}

def inspect_order(source,fragments):
    """Check the ordered rendered/extracted content blocks against approved items.
    Fragments are an independently extracted manifest, not a visual rendering.
    Paragraphs may be split only at complete sentence boundaries; other items
    remain atomic. Do not insert fabricated blocks to satisfy the gate.
    """
    original=source["items"]
    by_id={x["id"]:x for x in original}
    order={x["id"]:i for i,x in enumerate(original)}
    ids=[x.get("source_id") for x in fragments]
    if set(ids)!=set(order) or ids!=sorted(ids,key=lambda x:order.get(x,-1)):
        return ["Missing, unknown or reordered source items"]
    issues=[]
    for iid,item in by_id.items():
        blocks=[b for b in fragments if b["source_id"]==iid]
        if any(b.get("kind")!=item["kind"] for b in blocks):
            issues.append("Changed item kind: "+iid)
            continue
        if item["kind"]=="paragraph":
            if "".join(b.get("text","") for b in blocks)!=item["text"]:
                issues.append("Changed paragraph: "+iid)
            for b in blocks[:-1]:
                if not re.search(r"[。！？.!?][”’\"']*\s*$",b.get("text","")):
                    issues.append("Split within sentence: "+iid)
        else:
            fields={"equation":("latex",),"table":("headers","rows"),"figure":("sha256","source_locator")}[item["kind"]]
            if len(blocks)!=1 or any(blocks[0].get(k)!=item.get(k) for k in fields):
                issues.append("Changed or split atomic item: "+iid)
    return issues

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("ledger")
    p.add_argument("--fragments")
    a=p.parse_args()
    try:
        path=Path(a.source)
        source=json.loads(path.read_text(encoding="utf-8"))
        ledger=json.loads(Path(a.ledger).read_text(encoding="utf-8"))
        report=inspect(source,ledger,path.resolve().parent)
        if a.fragments:
            report["issues"].extend(inspect_order(source,json.loads(Path(a.fragments).read_text(encoding="utf-8"))))
            if report["issues"]:
                report["status"]="FAIL"
    except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:
        report={"status":"FAIL","issues":[str(e)]}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    return 0 if report["status"]=="PASS_STRUCTURAL_ONLY" else 2

if __name__=="__main__":
    raise SystemExit(main())
