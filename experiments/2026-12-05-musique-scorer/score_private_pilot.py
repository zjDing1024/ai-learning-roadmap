"""Map an explicitly saved local pilot receipt to official metrics, without printing text."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from probe import REVISION, write_rows


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("scorer_checkout", type=Path)
    cli.add_argument("rag_checkout", type=Path)
    cli.add_argument("dataset", type=Path)
    cli.add_argument("private_receipt", type=Path)
    args = cli.parse_args()
    official = args.scorer_checkout.resolve()
    head = subprocess.check_output(["git", "-C", str(official), "rev-parse", "HEAD"], text=True).strip()
    dirty = subprocess.check_output(["git", "-C", str(official), "status", "--porcelain"], text=True)
    if head != REVISION or dirty:
        raise SystemExit("Use the clean pinned official checkout.")

    exp = args.rag_checkout.resolve() / "experiments/musique-full-paired-v1"
    sys.path.insert(0, str(exp))
    from audit import verify_lock
    from dataset import load, select, plans
    from text_pilot import make_request
    from rag_foundation.generation import strict_json

    verify_lock()
    groups = load(args.dataset)
    selected = select(groups)
    if selected != json.loads((exp / "selection.json").read_bytes()):
        raise SystemExit("Pilot sample selection mismatch.")
    _, packs, members = plans(groups, selected)
    wanted = [m for m in members if m.row["id"] in selected["pilot_pairs"]]
    replies = json.loads(args.private_receipt.read_bytes())
    if [r["ordinal"] for r in replies] != [m.ordinal for m in wanted]:
        raise SystemExit("Missing or misaligned original ordinals.")

    predictions = []
    for m, item in zip(wanted, replies, strict=True):
        request, reverse = make_request(m.row["question"], packs[m.ordinal])
        wire = item["wire"]
        if item["request"] != request or wire["http_status"] != 200:
            raise SystemExit("Request mismatch or incomplete transport.")
        choices = strict_json(wire["body"])["choices"]
        if len(choices) != 1 or choices[0]["finish_reason"] != "stop":
            raise SystemExit("Incomplete generation.")
        reply = strict_json(choices[0]["message"]["content"])
        if (not isinstance(reply, dict) or set(reply) != {"answerable", "answer", "citations"}
                or type(reply["answerable"]) is not bool
                or not (reply["answer"] is None or isinstance(reply["answer"], str))
                or not isinstance(reply["citations"], list)
                or not all(isinstance(i, str) and i in reverse for i in reply["citations"])):
            raise SystemExit("Unmappable typed model reply.")
        local = {m.namespaced(p["idx"]): p["idx"] for p in m.row["paragraphs"]}
        predictions.append({
            "id": m.row["id"],
            "predicted_answerable": reply["answerable"],
            "predicted_answer": reply["answer"] or "",
            "predicted_support_idxs": [local[reverse[i]] for i in reply["citations"]],
        })
    with tempfile.TemporaryDirectory(prefix="musique-scoring-") as dest:
        work = Path(dest)
        pred = write_rows(work / "prediction.jsonl", predictions)
        gold = write_rows(work / "gold.jsonl", [m.row for m in wanted])
        raw = subprocess.check_output([sys.executable, "-B", "evaluate_v1.0.py", str(pred), str(gold)], cwd=official)
    print(json.dumps({"official_revision": REVISION, "pairs": len(wanted) // 2,
                      "metrics": json.loads(raw)}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
