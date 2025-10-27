#!/usr/bin/env python3
"""
Aggregate metrics from experiment result JSON files and emit summary tables.

Outputs include:
  * latest_runs.csv  - raw concatenated metrics per experiment
  * summary_metrics.csv - aggregate statistics (mean/min/max/std) by benchmark/memory
  * summary.txt - human-readable recap of key figures
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

import pandas as pd


NUMERIC_EXCLUDE = {"memory_type", "benchmark", "config", "output_path"}


@dataclass
class ResultRecord:
    memory_type: str
    benchmark: str
    payload: dict
    source: Path


def find_json_results(root: Path) -> Iterable[Path]:
    for path in sorted(root.rglob("*.json")):
        if path.is_file():
            yield path


def load_records(root: Path) -> List[ResultRecord]:
    records: List[ResultRecord] = []
    for json_path in find_json_results(root):
        try:
            payload = json.loads(json_path.read_text())
        except json.JSONDecodeError:
            continue

        memory = payload.get("memory_type") or json_path.parent.name
        benchmark = payload.get("benchmark") or json_path.stem.split("_")[0]

        payload.setdefault("memory_type", memory)
        payload.setdefault("benchmark", benchmark)
        payload["source_file"] = str(json_path)

        records.append(ResultRecord(memory, benchmark, payload, json_path))
    return records


def build_dataframe(records: List[ResultRecord]) -> pd.DataFrame:
    if not records:
        return pd.DataFrame()
    rows = [rec.payload for rec in records]
    df = pd.DataFrame(rows)
    for column in df.columns:
        if column in NUMERIC_EXCLUDE:
            continue
        df[column] = pd.to_numeric(df[column], errors="ignore")
    return df


def aggregate_metrics(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return df
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    grouped = (
        df.groupby(["benchmark", "memory_type"], dropna=True)[numeric_cols]
        .agg(["mean", "min", "max", "std"])
        .reset_index()
    )
    grouped.columns = [
        "_".join(col).rstrip("_")
        if isinstance(col, tuple)
        else col
        for col in grouped.columns.to_flat_index()
    ]
    return grouped


def write_summary_text(df: pd.DataFrame, summary_df: pd.DataFrame, output_dir: Path) -> None:
    lines: List[str] = []
    if df.empty:
        lines.append("No experiment results were found.")
    else:
        lines.append("Experiment Summary")
        lines.append("==================")
        lines.append(f"Total runs: {len(df)}")
        lines.append("")
        for benchmark in sorted(df["benchmark"].unique()):
            lines.append(f"Benchmark: {benchmark}")
            sub = df[df["benchmark"] == benchmark]
            for memory in sorted(sub["memory_type"].unique()):
                lines.append(f"  Memory: {memory}")
                subset = sub[sub["memory_type"] == memory]
                if "execution_time" in subset:
                    lines.append(
                        f"    Execution time (s) avg={subset['execution_time'].mean():.3f} "
                        f"min={subset['execution_time'].min():.3f} "
                        f"max={subset['execution_time'].max():.3f}"
                    )
                if "avg_bandwidth" in subset:
                    lines.append(
                        f"    Avg bandwidth (MB/s) avg={subset['avg_bandwidth'].mean():.2f}"
                    )
                if "avg_latency" in subset:
                    lines.append(
                        f"    Avg latency (ns) avg={subset['avg_latency'].mean():.2f}"
                    )
            lines.append("")

    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "summary.txt").write_text("\n".join(lines))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Analyze experiment results")
    parser.add_argument(
        "--input-dir",
        default="results",
        help="Directory containing JSON result files",
    )
    parser.add_argument(
        "--output-dir",
        default="results/analysis",
        help="Directory for summary outputs",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_dir = Path(args.input_dir).resolve()
    output_dir = Path(args.output_dir).resolve()

    records = load_records(input_dir)
    df = build_dataframe(records)

    if df.empty:
        print(f"No valid JSON results found under {input_dir}")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "summary.txt").write_text("No experiment results were found.")
        return

    df.to_csv(output_dir / "latest_runs.csv", index=False)

    summary_df = aggregate_metrics(df)
    summary_df.to_csv(output_dir / "summary_metrics.csv", index=False)

    write_summary_text(df, summary_df, output_dir)

    print(f"Wrote analysis artifacts to {output_dir}")


if __name__ == "__main__":
    main()
