#!/usr/bin/env python3
"""
HBM2 memory configuration for the CAD Memory Technology Study.

Creates a RISC-V O3CPU system backed by GEM5's built-in HBM memory controller.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Add configs directory to Python path for imports
CONFIGS_DIR = Path(__file__).resolve().parent
if str(CONFIGS_DIR) not in sys.path:
    sys.path.insert(0, str(CONFIGS_DIR))

from m5.objects import HBM_1000_4H_1x128

from riscv_cpu import create_riscv_system, run_simulation


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run gem5 with HBM2 memory")
    parser.add_argument("binary", help="Path to the benchmark ELF binary")
    parser.add_argument("--cpu-clock", default="2GHz", help="CPU clock frequency")
    parser.add_argument("--mem-size", default="4GB", help="Total memory size")
    parser.add_argument(
        "--max-ticks", type=int, default=None, help="Optional maximum tick limit"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Use GEM5's built-in HBM memory controller
    mem_ctrl = HBM_1000_4H_1x128()

    system = create_riscv_system(
        binary_path=args.binary,
        memory_controller=mem_ctrl,
        cpu_clock=args.cpu_clock,
        mem_size=args.mem_size,
    )

    run_simulation(system, max_ticks=args.max_ticks)


if __name__ == "__m5_main__":
    main()
