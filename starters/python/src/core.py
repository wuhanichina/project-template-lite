"""Net active power injection in MW, keyed by bus number."""
import csv
import math
from hashlib import sha256
from pathlib import Path


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def read_rows(path, columns):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != columns:
            raise ValueError(f"{path}: expected {columns}")
        rows = {}
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}: wrong column count at line {reader.line_num}")
            key = int(row["bus_id"])
            if key <= 0 or key in rows:
                raise ValueError(f"{path}: invalid or duplicate bus {key}")
            rows[key] = row
        if not rows:
            raise ValueError(f"{path}: no data")
        return rows


def injections(path):
    rows = read_rows(path, ["bus_id", "generation_mw", "demand_mw"])
    values = {k: float(r["generation_mw"]) - float(r["demand_mw"]) for k, r in rows.items()}
    if not all(map(math.isfinite, values.values())):
        raise ValueError("Nonfinite injection")
    return values


def verify(folder, run_id, input_hash, expected):
    if digest(folder / "input.csv") != input_hash:
        raise ValueError("Input changed")
    rows = read_rows(folder / "output.csv", ["run_id", "bus_id", "injection_mw"])
    if rows.keys() != expected.keys():
        raise ValueError("Bus IDs differ")
    for k, row in rows.items():
        if row["run_id"] != run_id or not math.isclose(
            expected[k], float(row["injection_mw"]), rel_tol=0, abs_tol=1e-9
        ):
            raise ValueError(f"Wrong run or injection at bus {k}")
    return {k: float(rows[k]["injection_mw"]) for k in expected}
