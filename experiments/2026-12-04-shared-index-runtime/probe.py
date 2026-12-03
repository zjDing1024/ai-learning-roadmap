"""Independent runtime checks for two held-out RAG benchmark answers."""
import itertools
import json
import math
import platform
import sqlite3

values = [2, 3, 4]
with_seed = list(itertools.accumulate(values, initial=1))
without_seed = list(itertools.accumulate(values))
terms = list(map(math.isqrt, with_seed))
python_result = {
    "running_sums": with_seed,
    "integer_square_roots": terms,
    "answer": sum(terms),
    "without_initial": sum(map(math.isqrt, without_seed)),
}
assert python_result == {
    "running_sums": [1, 3, 6, 10],
    "integer_square_roots": [1, 1, 2, 3],
    "answer": 7,
    "without_initial": 6,
}

cte = "WITH l(id) AS (VALUES (1), (2), (3)), r(id, v) AS (VALUES (1, 7), (1, NULL), (2, 0))"
db = sqlite3.connect(":memory:")
try:
    results = {}
    for join in ("LEFT", "INNER"):
        source = f"FROM l {join} JOIN r ON l.id = r.id"
        observed = db.execute(f"{cte} SELECT l.id, r.id, r.v {source} ORDER BY l.id, r.v").fetchall()
        counts = db.execute(f"{cte} SELECT count(*), count(r.v), count(*) - count(r.v) {source}").fetchone()
        results[join] = {"rows": observed, "counts": counts}
finally:
    db.close()
assert results == {
    "LEFT": {"rows": [(1, 1, None), (1, 1, 7), (2, 2, 0), (3, None, None)], "counts": (4, 2, 2)},
    "INNER": {"rows": [(1, 1, None), (1, 1, 7), (2, 2, 0)], "counts": (3, 2, 1)},
}

print(json.dumps({"python": platform.python_version(), "sqlite": sqlite3.sqlite_version,
                  "python_case": python_result, "sqlite_case": results},
                 ensure_ascii=False, separators=(",", ":"), sort_keys=True))
