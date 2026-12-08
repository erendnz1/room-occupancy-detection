"""Combine the three UCI files into a chronological CSV with source labels."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "raw" / "uci_occupancy"
SPLITS = ("datatraining", "datatest", "datatest2")
OUTPUT_PATH = PROJECT_ROOT / "dataset.csv"


def main() -> None:
    frames: list[pd.DataFrame] = []
    for split in SPLITS:
        source_path = DATA_DIR / f"{split}.txt"
        if not source_path.exists():
            raise FileNotFoundError(
                f"{source_path} is missing. Run scripts/download_dataset.py first."
            )

        frame = pd.read_csv(source_path, parse_dates=["date"])
        # The UCI text files contain an unnamed row index; it is not a sensor feature.
        frame = frame.reset_index(drop=True)
        frame["source_split"] = split
        frames.append(frame)

    combined = pd.concat(frames, ignore_index=True)
    combined = combined.sort_values("date", kind="stable").reset_index(drop=True)
    combined.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(combined):,} rows × {len(combined.columns)} columns to {OUTPUT_PATH}")
    print("Rows by original UCI file:")
    print(combined["source_split"].value_counts().reindex(SPLITS).to_string())


if __name__ == "__main__":
    main()
