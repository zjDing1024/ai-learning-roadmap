"""Run a pinned, unmodified MuSiQue evaluator on four invented controls."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

REVISION = "922ac98f19a201998dbdae6d7f2887a5258dbdeb"


def write_rows(path, rows):
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    return path


def prediction(flag, answer, indices):
    return dict(id="invented-2hop", predicted_answerable=flag,
                predicted_answer=answer, predicted_support_idxs=indices)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scorer_checkout", type=Path)
    checkout = parser.parse_args().scorer_checkout.resolve()
    got = subprocess.check_output(["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True).strip()
    changed = subprocess.check_output(["git", "-C", str(checkout), "status", "--porcelain"], text=True)
    if got != REVISION or changed:
        raise SystemExit("Use the clean pinned official checkout")
    positive = prediction(True, "Pine Ridge", [2, 4])
    withheld = prediction(False, "", [])
    controls = {
        "clean": ([positive, withheld], 1.0),
        "false_flag_with_guess": ([positive, prediction(False, "Oak Ridge", [2])], 1.0),
        "reversed_support_order": ([prediction(True, "Pine Ridge", [4, 2]), withheld], 1.0),
        "wrong_member_order": ([withheld, positive], 0.0),
    }
    record = {}
    with tempfile.TemporaryDirectory() as path:
        work = Path(path)
        gold = write_rows(work / "gold.jsonl", [
            dict(id="invented-2hop", answer="Pine Ridge", answer_aliases=[], answerable=flag,
                 paragraphs=[dict(idx=i, is_supporting=True) for i in ids])
            for flag, ids in ((True, (2, 4)), (False, (2,)))
        ])
        for name, (outputs, expected) in controls.items():
            predictions = write_rows(work / "predictions.jsonl", outputs)
            result = json.loads(subprocess.check_output(
                [sys.executable, "-B", "evaluate_v1.0.py", str(predictions), str(gold)], cwd=checkout))
            for metric in ("group_answer_sufficiency_f1", "group_support_sufficiency_f1"):
                if result[metric] != expected:
                    raise RuntimeError(f"{name} {metric}: {result[metric]}")
            record[name] = result
    print(json.dumps({"official_revision": REVISION, "synthetic_pairs": record},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
