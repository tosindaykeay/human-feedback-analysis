from __future__ import annotations

import argparse, csv, json
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

def analyze(rows: list[dict]) -> dict:
    grouped = defaultdict(list); labels = Counter()
    for row in rows:
        if not all(row.get(k) for k in ("item_id", "annotator", "label")): raise ValueError("item_id, annotator, and label are required")
        grouped[row["item_id"]].append(row); labels[row["label"]] += 1
    pairs = []
    for votes in grouped.values():
        pairs.extend(combinations(votes, 2))
    agreement = sum(a["label"] == b["label"] for a, b in pairs) / len(pairs) if pairs else None
    annotator_counts = defaultdict(Counter)
    for row in rows: annotator_counts[row["annotator"]][row["label"]] += 1
    kappa = None
    if len(annotator_counts) == 2 and pairs:
        a, b = annotator_counts.values(); a_total, b_total = sum(a.values()), sum(b.values())
        expected = sum(a[label] / a_total * b[label] / b_total for label in set(a) | set(b))
        kappa = (agreement - expected) / (1 - expected) if expected != 1 else 1.0
    return {"items": len(grouped), "annotations": len(rows), "label_distribution": dict(labels), "pairwise_agreement": agreement, "cohen_kappa": kappa}

def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("input"); parser.add_argument("--output", default="feedback-report.json"); args = parser.parse_args(argv)
    with Path(args.input).open(encoding="utf-8", newline="") as handle: report = analyze(list(csv.DictReader(handle)))
    Path(args.output).write_text(json.dumps(report, indent=2))
