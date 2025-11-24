#!/usr/bin/env python3
"""
DDR4 memory configuration for the CAD Memory Technology Study.

Creates a RISC-V O3CPU system backed by a DRAMSim3 DDR4 memory controller.
The default DRAMSim3 configuration paths follow the layout produced by the
project Docker image (`/opt/dramsim3/configs`). Override the defaults with
environment variables if your installation places the INI files elsewhere.

Environment overrides:
  * DDR4_DEVICE_CONFIG - path to the DDR4 DRAMSim3 device configuration
  * DDR_SYSTEM_CONFIG  - path to the DRAMSim3 system interconnect configuration
  * DRAMSIM3_OUTPUT_DIR - working directory for DRAMSim3 debug / output files
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

# Add configs directory to Python path for imports
CONFIGS_DIR = Path(__file__).resolve().parent
if str(CONFIGS_DIR) not in sys.path:
    sys.path.insert(0, str(CONFIGS_DIR))

from m5.objects import DRAMSim3

from riscv_cpu import create_riscv_system, run_simulation

# Default INI files bundled with the Docker image; override via CLI/env if needed.
DEFAULT_DEVICE_CONFIG = "/opt/dramsim3/configs/DDR4_8Gb_x8_3200.ini"
DEFAULT_SYSTEM_CONFIG = "/opt/dramsim3/configs/system.ini"
# Store DRAMSim3 bookkeeping separate from gem5 stats for easier collection.
DEFAULT_OUTPUT_DIR = "logs/dramsim3/ddr4"


def _maybe_set(simobj, attr: str, value) -> None:
    if value is None:
        return
    if hasattr(simobj, attr):
        setattr(simobj, attr, value)


def build_memory_controller(
    device_config: str, system_config: str, output_dir: Path
) -> DRAMSim3:
    controller = DRAMSim3()
    _maybe_set(controller, "device_config", device_config)
    _maybe_set(controller, "device_file", device_config)
    _maybe_set(controller, "system_config", system_config)
    _maybe_set(controller, "config_file", system_config)
    _maybe_set(controller, "work_dir", str(output_dir))
    _maybe_set(controller, "trace_file", "")
    return controller


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run gem5 with DDR4 memory")
    parser.add_argument("binary", help="Path to the benchmark ELF binary")
    parser.add_argument("--cpu-clock", default="2GHz", help="CPU clock frequency")
    parser.add_argument("--mem-size", default="4GB", help="Total memory size")
    parser.add_argument(
        "--max-ticks", type=int, default=None, help="Optional maximum tick limit"
    )
    parser.add_argument(
        "--device-config",
        default=os.environ.get("DDR4_DEVICE_CONFIG", DEFAULT_DEVICE_CONFIG),
        help="DRAMSim3 DDR4 device configuration file",
    )
    parser.add_argument(
        "--system-config",
        default=os.environ.get("DDR_SYSTEM_CONFIG", DEFAULT_SYSTEM_CONFIG),
        help="DRAMSim3 system interconnect configuration file",
    )
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("DRAMSIM3_OUTPUT_DIR", DEFAULT_OUTPUT_DIR),
        help="Directory for DRAMSim3 output / debug files",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    output_dir = Path(args.output_dir).expanduser().resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    mem_ctrl = build_memory_controller(args.device_config, args.system_config, output_dir)

    system = create_riscv_system(
        binary_path=args.binary,
        memory_controller=mem_ctrl,
        cpu_clock=args.cpu_clock,
        mem_size=args.mem_size,
    )

    run_simulation(system, max_ticks=args.max_ticks)


if __name__ == "__m5_main__":
    main()
