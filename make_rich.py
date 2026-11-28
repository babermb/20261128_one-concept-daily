#!/usr/bin/env python3
"""Generate governed records for the rich 18-section concepts and build the
three-group rotation schedule across six disciplines."""
import json, os, re, hashlib, datetime
from rich_content import RICH as R1
from rich_content2 import RICH2 as R2
RICH = R1 + R2

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
IDX = os.path.join(ROOT, "content_index.json")

PREFIX = {"cybersecurity": "CYB", "ai": "AI", "strategy": "STR",
          "leadership": "LDR", "consulting": "CON", "psychology": "PSY"}

# Three rotating groups. Each pairs a technical discipline with a human one.
GROUPS = {
    1: ["cybersecurity", "leadership"],
    2: ["ai", "consulting"],
    3: ["strategy", "psychology"],
}
GROUP_OF = {d: g for g, ds in GROUPS.items() for d in ds}

STATES = ["draft", "evidence_checked", "domain_reviewed", "approved",
          "scheduled", "published", "superseded", "withdrawn"]


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def words(c):
    t = " ".join([c["definition"], c["thirty_sec"], c["real_example"], c["history"],
                  c["personal"], c["workplace"], c["misconception"]]
                 + c["why_matters"] + c["signs"] + c["risks"] + c["actions"] + c["if_affected"])
    return len(t.split())


recs = json.load(open(IDX))
existing = {r["id"] for r in recs}
counters = {}
for r in recs:
    d = r["discipline"]
    counters[d] = max(counters.get(d, 0), r["day"])

new = []
for c in RICH:
    d = c["discipline"]
    counters[d] = counters.get(d, 0) + 1
    n = counters[d]
    w = words(c)
    rec = {
        "id": f"{PREFIX[d]}-{n:03d}",
        "slug": slugify(c["title"]),
        "day": n,
        "discipline": d,
        "group": GROUP_OF[d],
        "format": "rich",
        "title": c["title"],
        "level": c["level"],
        "tags": c["tags"],
        "read_mins": max(4, round(w / 200)),
        "word_count": w,
        # 18 sections
        "definition": c["definition"],
        "thirty_sec": c["thirty_sec"],
        "diagram": c["diagram"],
        "diagram_caption": c["diagram_caption"],
        "real_example": c["real_example"],
        "history": c["history"],
        "why_matters": c["why_matters"],
        "signs": c["signs"],
        "personal": c["personal"],
        "workplace": c["workplace"],
        "risks": c["risks"],
        "actions": c["actions"],
        "if_affected": c["if_affected"],
        "misconception": c["misconception"],
        "facts_status": "PENDING SOURCED EVIDENCE",
        "related": c["related"],
        "quiz": c["quiz"],
        "sources": c["sources"],
        # governance
        "status": "draft",
        "lifecycle_states": STATES,
        "drafted_by": "AI-assisted (A01)",
        "drafted_at": "2026-11-27",
        "evidence_checked_by": None, "evidence_checked_at": None,
        "domain_reviewed_by": None, "domain_reviewed_at": None,
        "approved_by": None, "approved_at": None,
        "display_author": None,
        "superseded_by": None, "withdrawn_reason": None,
        "version": "0.1",
        "last_reviewed": None,
        "next_review": None,
    }
    sub = {k: rec[k] for k in ("title", "definition", "thirty_sec", "why_matters", "actions")}
    rec["content_hash"] = hashlib.sha256(json.dumps(sub, sort_keys=True).encode()).hexdigest()[:16]
    assert rec["id"] not in existing, f"ID collision {rec['id']}"
    new.append(rec)
    with open(os.path.join(CONTENT, f'{rec["id"]}.json'), "w") as f:
        json.dump(rec, f, indent=2)

# tag existing records with format + group
for r in recs:
    r.setdefault("format", "v1")
    r["group"] = GROUP_OF[r["discipline"]]

allrecs = recs + new
json.dump(allrecs, open(IDX, "w"), indent=2)

print(f"{len(new)} rich concepts drafted (status=draft, awaiting G3 approval)")
for r in new:
    print(f"  {r['id']}  group {r['group']}  {r['word_count']:4d} words  {r['read_mins']} min  {r['title']}")

# ---- rotation schedule
print("\nTHREE-GROUP ROTATION")
for g, ds in GROUPS.items():
    print(f"  Group {g}: {', '.join(ds)}")

start = datetime.date(2026, 11, 25)
print("\n  Day  Date         Group  Disciplines publishing")
for i in range(12):
    d = start + datetime.timedelta(days=i)
    g = (i % 3) + 1
    print(f"  {i+1:3d}  {d.isoformat()}  {g}      {', '.join(GROUPS[g])}")

pub = [r for r in allrecs if r["status"] == "published"]
print(f"\nTotal records: {len(allrecs)}  (published {len(pub)}, draft {len(allrecs)-len(pub)})")
print("Runway at 2 concepts/day:", round(len(pub) / 2, 1), "days from 25 Nov")
