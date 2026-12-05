"""Audit exact component and paragraph overlap; never emit corpus text."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import unicodedata

DATASET_HASH = "8cab31d56a3a1c4ef491b205a8dab3f1ac9c66e472098c6cf1de4e20294f7a4a"


def fold(text):
    return " ".join(text.split())


def fold_metadata(text):
    return fold(unicodedata.normalize("NFKC", text).casefold())


def chosen(path):
    return [p["id"] for p in json.loads(path.read_bytes())["pairs"]]


def summary(groups, old_ids, new_ids):
    def collect(ids):
        components, questions, supports = [], [], []
        candidates = set()
        for ident in ids:
            pair = groups[ident]
            if len(pair) != 2 or {x["answerable"] for x in pair} != {True, False}:
                raise ValueError(f"not a positive/negative pair: {ident}")
            if pair[0]["question"] != pair[1]["question"] or not ident.startswith("2hop__"):
                raise ValueError(f"invalid two-hop group: {ident}")
            positive = next(row for row in pair if row["answerable"])
            decomposition = positive["question_decomposition"]
            component_ids = [str(hop["id"]) for hop in decomposition]
            if len(component_ids) != 2 or "__" + "_".join(component_ids) != ident[4:]:
                raise ValueError(f"component ID mismatch: {ident}")
            components.extend(component_ids)
            questions.extend(fold_metadata(hop["question"]) for hop in decomposition)
            pos_bodies = {p["idx"]: fold(p["paragraph_text"]) for p in positive["paragraphs"]}
            supports.extend(pos_bodies[hop["paragraph_support_idx"]] for hop in decomposition)
            candidates.update(fold(p["paragraph_text"]) for row in pair for p in row["paragraphs"])
        return Counter(components), questions, supports, candidates

    if len(set(old_ids)) != len(old_ids) or len(set(new_ids)) != len(new_ids):
        raise ValueError("duplicate pair IDs in a selection")
    old_c, old_q, _, old_text = collect(old_ids)
    new_c, new_q, new_support, new_text = collect(new_ids)
    old_q = set(old_q)
    return {
        "old_pairs": len(old_ids), "new_pairs": len(new_ids),
        "old_component_ids": len(old_c), "new_component_ids": len(new_c),
        "new_component_ids_reused_within_selection": sum(n > 1 for n in new_c.values()),
        "old_new_component_ids_shared": len(old_c.keys() & new_c.keys()),
        "new_component_question_slots": len(new_q),
        "new_component_question_slots_matching_old": sum(q in old_q for q in new_q),
        "old_new_distinct_component_questions_shared": len(set(new_q) & old_q),
        "new_support_slots": len(new_support),
        "new_support_slots_matching_any_old_candidate": sum(s in old_text for s in new_support),
        "old_distinct_candidate_bodies": len(old_text),
        "new_distinct_candidate_bodies": len(new_text),
        "old_new_distinct_candidate_bodies_shared": len(old_text & new_text),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("old_selection", type=Path)
    parser.add_argument("new_selection", type=Path)
    parser.add_argument("--check", type=Path, help="check against a frozen JSON count summary")
    args = parser.parse_args()
    old_ids, new_ids = chosen(args.old_selection), chosen(args.new_selection)
    target = set(old_ids) | set(new_ids)
    groups = defaultdict(list)
    h = hashlib.sha256()
    with args.dataset.open("rb") as f:
        for line in f:
            h.update(line)
            row = json.loads(line)
            if row["id"] in target:
                groups[row["id"]].append(row)
    if h.hexdigest() != DATASET_HASH:
        raise ValueError("expected the pinned MuSiQue-Full dev JSONL")
    result = summary(groups, old_ids, new_ids)
    if args.check and json.loads(args.check.read_bytes()) != result:
        raise ValueError("overlap counts differ from recorded result")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
