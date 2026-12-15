from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"
for p in (PROCESSED, RESULTS, FIGURES):
    p.mkdir(parents=True, exist_ok=True)

RANDOM_STATE = 42
SAMPLE_SIZE = 100_000
MINSUP_DEPT = 0.01
MINSUP_AISLE = 0.01
MINSUP_PRODUCT = 0.001
MINSUP_GRID = [0.005, 0.002, 0.001, 0.0008, 0.0005]
MIN_CONFIDENCE = 0.1