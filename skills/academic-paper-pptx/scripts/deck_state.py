#!/usr/bin/env python3
"""Version fingerprints and explicit approval receipts for a static HTML deck.
This is a conservative source-change gate, not a browser or visual validator.
Keep receipts and exports outside the dedicated source directory.
"""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re

def digest(value):
    return hashlib.sha256(value).hexdigest()

class SlideParser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.offsets = [0]
        for m in re.finditer("\n", text):
            self.offsets.append(m.end())
        self.active = None
        self.spans = []
        self.ids = set()
        self.feed(text)
        self.close()
        if self.active or not self.spans:
            raise ValueError("Unclosed slide or no .slide roots")

    def source_offset(self):
        line, col = self.getpos()
        return self.offsets[line-1] + col

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        slide = "slide" in (a.get("class") or "").split()
        if slide:
            sid = a.get("data-slide-id") or ""
            if self.active or not re.fullmatch(r"[A-Za-z0-9_-]+", sid) or sid in self.ids:
                raise ValueError("Nested, missing, invalid or duplicate slide ID: " + sid)
            if tag not in ("section", "div", "article"):
                raise ValueError("Slide root must be section, div or article")
            self.ids.add(sid)
            self.active = [tag, sid, self.source_offset(), 1]
        elif self.active and self.active[0] == tag:
            self.active[3] += 1

    def handle_startendtag(self, tag, attrs):
        if "slide" in (dict(attrs).get("class") or "").split():
            raise ValueError("Slide cannot be self-closing")

    def handle_endtag(self, tag):
        if self.active and tag == self.active[0]:
            self.active[3] -= 1
            if self.active[3] == 0:
                _, sid, start, _ = self.active
                end = self.text.index(">", self.source_offset()) + 1
                self.spans.append((sid, start, end))
                self.active = None

def capture(root, entry="deck.html"):
    root = Path(root).resolve()
    if not root.is_dir():
        raise ValueError("Source directory does not exist")
    files = {}
    for p in sorted(root.rglob("*")):
        if p.is_symlink():
            raise ValueError("Symlink in source: " + str(p))
        if p.is_file():
            files[p.relative_to(root).as_posix()] = digest(p.read_bytes())
    if entry not in files:
        raise ValueError("Entry must be a regular file in the source directory")
    text = (root / entry).read_text(encoding="utf-8")
    parser = SlideParser(text)
    shared, slides, prev = [], {}, 0
    for sid, start, end in parser.spans:
        shared.append(text[prev:start])
        prev = end
        slides[sid] = digest(text[start:end].encode())
    shared.append(text[prev:])
    # Any shared markup, CSS, script or asset change invalidates all pages.
    common = {"markup": shared, "assets": {k:v for k,v in files.items() if k != entry}}
    return {"entry":entry, "files":files, "order":list(slides), "slides":slides,
            "shared":digest(json.dumps(common, sort_keys=True).encode())}

def compare(old, new, locked=()):
    before, after = old["slides"], new["slides"]
    if any(s not in before for s in locked):
        raise ValueError("Unknown locked slide")
    order_changed = old["order"] != new["order"]
    shared_changed = old["shared"] != new["shared"] or old["entry"] != new["entry"]
    all_ids = set(before) | set(after)
    changed = all_ids if shared_changed or order_changed else {s for s in all_ids if before.get(s) != after.get(s)}
    return {"changed":sorted(changed), "full_review":shared_changed or order_changed,
            "locked_conflicts":sorted(set(locked) & changed)}

def outside(root, path):
    p = Path(path).resolve()
    if p.is_relative_to(Path(root).resolve()):
        raise ValueError("Receipt/output must be outside source directory")
    return p

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def save_new(path, value):
    with Path(path).open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")

def freeze(root, reviewed, approval, entry="deck.html"):
    if not approval.strip():
        raise ValueError("Record explicit user approval")
    current = capture(root, entry)
    if current != reviewed:
        raise ValueError("Source changed after review; review again")
    return {"approval":approval, "snapshot":current}

def verify(root, receipt):
    return bool(receipt.get("approval", "").strip()) and capture(root, receipt["snapshot"]["entry"]) == receipt["snapshot"]

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["capture","compare","freeze","verify"])
    p.add_argument("root")
    p.add_argument("--entry", default="deck.html")
    p.add_argument("--baseline")
    p.add_argument("--out")
    p.add_argument("--lock", action="append", default=[])
    p.add_argument("--approval", default="")
    a = p.parse_args()
    try:
        if a.command in ("capture", "freeze") and not a.out:
            raise ValueError("--out required")
        if a.command != "capture" and not a.baseline:
            raise ValueError("--baseline required")
        if a.out:
            outside(a.root, a.out)
        if a.baseline:
            outside(a.root, a.baseline)
        if a.command == "capture":
            result = capture(a.root, a.entry)
        elif a.command == "compare":
            result = compare(load(a.baseline), capture(a.root, a.entry), a.lock)
        elif a.command == "freeze":
            result = freeze(a.root, load(a.baseline), a.approval, a.entry)
        else:
            result = {"verified":verify(a.root, load(a.baseline))}
        if a.out:
            save_new(a.out, result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 2 if result.get("locked_conflicts") or result.get("verified") is False else 0
    except (OSError, ValueError, KeyError, TypeError) as e:
        p.exit(2, str(e) + "\n")

if __name__ == "__main__":
    raise SystemExit(main())
