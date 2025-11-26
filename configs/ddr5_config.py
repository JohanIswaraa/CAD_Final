#!/usr/bin/env python3
"""
DDR5 memory configuration for the CAD Memory Technology Study.

Creates a RISC-V O3CPU system backed by GEM5's built-in DDR5 memory controller.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Add configs directory to Python path for imports
CONFIGS_DIR = Path(__file__).resolve().parent
if str(CONFIGS_DIR) not in sys.path:
    sys.path.insert(0, str(CONFIGS_DIR))

# Try to import DDR5, fall back to LPDDR5 or higher-speed DDR4 if not available
try:
    from m5.objects import DDR5_4400_4x8 as DDR5Memory
    DDR5_TYPE = "DDR5_4400_4x8"
except ImportError:
    try:
        from m5.objects import DDR5_6400_4x8 as DDR5Memory
        DDR5_TYPE = "DDR5_6400_4x8"
    except ImportError:
        try:
            from m5.objects import LPDDR5_5500_1x16_8B_BL32 as DDR5Memory
            DDR5_TYPE = "LPDDR5_5500_1x16_8B_BL32"
        except ImportError:
            try:
                from m5.objects import LPDDR5_6400_1x16_BG_BL32 as DDR5Memory
                DDR5_TYPE = "LPDDR5_6400_1x16_BG_BL32"
            except ImportError:
                # Fall back to high-speed DDR4 as last resort
                from m5.objects import DDR4_2400_16x4 as DDR5Memory
                DDR5_TYPE = "DDR4_2400_16x4 (DDR5 not available)"

from riscv_cpu import create_riscv_system, run_simulation


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run gem5 with DDR5 memory")
    parser.add_argument("binary", help="Path to the benchmark ELF binary")
    parser.add_argument("--cpu-clock", default="2GHz", help="CPU clock frequency")
    parser.add_argument("--mem-size", default="4GB", help="Total memory size")
    parser.add_argument(
        "--max-ticks", type=int, default=None, help="Optional maximum tick limit"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    print(f"Using memory type: {DDR5_TYPE}")

    # Use GEM5's built-in DDR5 memory controller
    mem_ctrl = DDR5Memory()

    system = create_riscv_system(
        binary_path=args.binary,
        memory_controller=mem_ctrl,
        cpu_clock=args.cpu_clock,
        mem_size=args.mem_size,
    )

    run_simulation(system, max_ticks=args.max_ticks)


if __name__ == "__m5_main__":
    main()
