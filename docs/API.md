# API Documentation

## Overview

This document provides detailed API documentation for the CAD Memory Technology Study project. The project consists of several Python modules and shell scripts that work together to run GEM5 simulations with different memory configurations.

## Table of Contents

- [Configuration Modules](#configuration-modules)
  - [riscv_cpu.py](#riscv_cpupy)
  - [ddr4_config.py](#ddr4_configpy)
  - [ddr5_config.py](#ddr5_configpy)
  - [hbm2_config.py](#hbm2_configpy)
- [Scripts](#scripts)
  - [run_single_experiment.py](#run_single_experimentpy)
  - [analyze_results.py](#analyze_resultspy)
  - [generate_plots.py](#generate_plotspy)
  - [generate_report.py](#generate_reportpy)
  - [detect_regressions.py](#detect_regressionspy)
- [Shell Scripts](#shell-scripts)
  - [run_experiment.sh](#run_experimentsh)
  - [build_benchmarks.sh](#build_benchmarkssh)

---

## Configuration Modules

### riscv_cpu.py

**Location:** `configs/riscv_cpu.py`

**Purpose:** Provides utility functions for creating RISC-V O3CPU systems with cache hierarchies for GEM5 simulations.

#### Classes

##### `L1ICache(Cache)`

L1 instruction cache configuration.

**Attributes:**
- `assoc` (int): Associativity level (default: 2)
- `tag_latency` (int): Tag access latency in cycles (default: 2)
- `data_latency` (int): Data access latency in cycles (default: 2)
- `response_latency` (int): Response latency in cycles (default: 2)
- `mshrs` (int): Miss Status Holding Registers (default: 4)
- `tgts_per_mshr` (int): Targets per MSHR (default: 16)

**Methods:**
- `connect_cpu(cpu: O3CPU)`: Connect cache to CPU's instruction port
- `connect_bus(bus: L2XBar)`: Connect cache to L2 bus

##### `L1DCache(Cache)`

L1 data cache configuration.

**Attributes:**
- `assoc` (int): Associativity level (default: 4)
- `tag_latency` (int): Tag access latency in cycles (default: 2)
- `data_latency` (int): Data access latency in cycles (default: 2)
- `response_latency` (int): Response latency in cycles (default: 2)
- `mshrs` (int): Miss Status Holding Registers (default: 16)
- `tgts_per_mshr` (int): Targets per MSHR (default: 16)

**Methods:**
- `connect_cpu(cpu: O3CPU)`: Connect cache to CPU's data port
- `connect_bus(bus: L2XBar)`: Connect cache to L2 bus

##### `L2Cache(Cache)`

Shared L2 cache configuration.

**Attributes:**
- `assoc` (int): Associativity level (default: 8)
- `tag_latency` (int): Tag access latency in cycles (default: 12)
- `data_latency` (int): Data access latency in cycles (default: 12)
- `response_latency` (int): Response latency in cycles (default: 12)
- `mshrs` (int): Miss Status Holding Registers (default: 32)
- `tgts_per_mshr` (int): Targets per MSHR (default: 16)

**Methods:**
- `connect_cpu_side(bus: L2XBar)`: Connect cache to CPU-side bus
- `connect_mem_side(bus: SystemXBar)`: Connect cache to memory-side bus

#### Functions

##### `create_riscv_system()`

Creates a RISC-V O3CPU system suitable for syscall emulation mode.

**Parameters:**
- `binary_path` (str): Path to the RISC-V binary to execute
- `memory_controller`: A configured GEM5 memory controller instance (e.g., DRAMSim3)
- `cpu_clock` (str, optional): CPU clock frequency (default: "2GHz")
- `cpu_voltage` (str, optional): Voltage domain level (default: "1.0V")
- `mem_size` (str, optional): System memory size (default: "4GB")
- `l1i_size` (str, optional): L1 instruction cache size (default: "32kB")
- `l1d_size` (str, optional): L1 data cache size (default: "32kB")
- `l2_size` (str, optional): L2 cache size (default: "1MB")

**Returns:**
- `System`: Configured GEM5 System object

**Example:**
```python
from riscv_cpu import create_riscv_system
from m5.objects import DRAMSim3

dram = DRAMSim3()
system = create_riscv_system(
    binary_path="/workspace/benchmarks/build/tinyml.elf",
    memory_controller=dram,
    cpu_clock="2GHz",
    mem_size="4GB"
)
```

##### `run_simulation()`

Instantiates and executes a GEM5 system.

**Parameters:**
- `system` (System): Configured GEM5 System object
- `max_ticks` (int, optional): Maximum number of ticks to simulate (default: None, unlimited)

**Returns:** None

**Example:**
```python
from riscv_cpu import run_simulation

run_simulation(system, max_ticks=1000000000)
```

---

### ddr4_config.py

**Location:** `configs/ddr4_config.py`

**Purpose:** Creates a RISC-V system with DDR4 memory using DRAMSim3.

#### Functions

##### `build_memory_controller()`

Builds a DRAMSim3 DDR4 memory controller.

**Parameters:**
- `device_config` (str): Path to DDR4 device configuration file
- `system_config` (str): Path to system interconnect configuration file
- `output_dir` (Path): Directory for DRAMSim3 output files

**Returns:**
- `DRAMSim3`: Configured DDR4 memory controller

##### `parse_args()`

Parses command-line arguments for DDR4 configuration.

**Returns:**
- `argparse.Namespace`: Parsed arguments

**Command-line Options:**
- `binary`: Path to benchmark ELF binary (required)
- `--cpu-clock`: CPU clock frequency (default: "2GHz")
- `--mem-size`: Total memory size (default: "4GB")
- `--max-ticks`: Maximum tick limit (optional)
- `--device-config`: DRAMSim3 DDR4 device config file (default: from env or built-in)
- `--system-config`: DRAMSim3 system config file (default: from env or built-in)
- `--output-dir`: DRAMSim3 output directory (default: "logs/dramsim3/ddr4")

##### `main()`

Main entry point for DDR4 configuration script.

**Usage:**
```bash
/opt/gem5/build/RISCV/gem5.opt configs/ddr4_config.py benchmarks/build/tinyml.elf
```

---

### ddr5_config.py

**Location:** `configs/ddr5_config.py`

**Purpose:** Creates a RISC-V system with DDR5 memory using DRAMSim3.

Similar to `ddr4_config.py` but configured for DDR5 memory. See [ddr4_config.py](#ddr4_configpy) for detailed API.

**Default Configuration:**
- Device: DDR5_16Gb_x8_6400
- Output directory: "logs/dramsim3/ddr5"

---

### hbm2_config.py

**Location:** `configs/hbm2_config.py`

**Purpose:** Creates a RISC-V system with HBM2 memory using DRAMSim3.

Similar to `ddr4_config.py` but configured for HBM2 memory. See [ddr4_config.py](#ddr4_configpy) for detailed API.

**Default Configuration:**
- Device: HBM2_8Hi_4Gb_x128_2Gbps
- Output directory: "logs/dramsim3/hbm2"

---

## Scripts

### run_single_experiment.py

**Location:** `scripts/run_single_experiment.py`

**Purpose:** Runs a single GEM5 experiment with specified memory type and benchmark.

#### Functions

##### `run_gem5_simulation()`

Executes a GEM5 simulation with the specified parameters.

**Parameters:**
- `memory_type` (str): Memory type ("ddr4", "ddr5", or "hbm2")
- `benchmark` (str): Benchmark name ("tinyml" or "conv2d")
- `config_file` (str): Path to GEM5 configuration file
- `output_file` (str): Path to output JSON file

**Returns:**
- `dict` or `None`: Performance metrics dictionary, or None if simulation failed

**Metrics Returned:**
- `sim_seconds`: Simulated time in seconds
- `execution_time`: Real wall-clock execution time
- `memory_type`: Memory type used
- `benchmark`: Benchmark name
- `icache_miss_rate`: L1 instruction cache miss rate
- `dcache_miss_rate`: L1 data cache miss rate
- `bytes_read`: Total bytes read from memory
- `bytes_written`: Total bytes written to memory
- `avg_bandwidth`: Average memory bandwidth (GB/s)
- `avg_latency`: Average memory latency (ns)

##### `extract_metrics()`

Extracts performance metrics from GEM5 stats.txt file.

**Parameters:**
- `stats_file` (str): Path to GEM5 stats.txt file

**Returns:**
- `dict`: Performance metrics dictionary

##### `main()`

Command-line entry point.

**Usage:**
```bash
python3 scripts/run_single_experiment.py \
    --memory-type ddr4 \
    --benchmark tinyml \
    --config configs/ddr4_config.py \
    --output results/ddr4/tinyml_ddr4.json
```

---

### analyze_results.py

**Location:** `scripts/analyze_results.py`

**Purpose:** Aggregates and analyzes experiment results from JSON files.

**Usage:**
```bash
python3 scripts/analyze_results.py \
    --input-dir results \
    --output-dir results/analysis
```

**Outputs:**
- CSV summary of all experiments
- JSON aggregated results
- Statistical analysis

---

### generate_plots.py

**Location:** `scripts/generate_plots.py`

**Purpose:** Generates performance comparison charts from experiment results.

**Usage:**
```bash
python3 scripts/generate_plots.py \
    --input-dir results \
    --output-dir results/analysis
```

**Generated Plots:**
- Execution time comparison
- Bandwidth utilization
- Latency distribution
- Cache miss rate comparison

---

### generate_report.py

**Location:** `scripts/generate_report.py`

**Purpose:** Produces a Markdown report summarizing experiment results.

**Usage:**
```bash
python3 scripts/generate_report.py \
    --input-dir results \
    --output results/analysis/report.md
```

---

### detect_regressions.py

**Location:** `scripts/detect_regressions.py`

**Purpose:** Compares baseline results against current results to detect performance regressions.

**Usage:**
```bash
python3 scripts/detect_regressions.py \
    --baseline results_baseline \
    --current results
```

---

## Shell Scripts

### run_experiment.sh

**Location:** `run_experiment.sh`

**Purpose:** Main experiment runner script for the project.

#### Commands

##### `build`

Builds the Docker image with GEM5 and DRAMSim3.

```bash
./run_experiment.sh build
```

##### `compile`

Compiles benchmarks for RISC-V architecture.

```bash
./run_experiment.sh compile
```

##### `run`

Runs all experiments (DDR4, DDR5, HBM2 with TinyML and Conv2D). Automatically compiles benchmarks first.

```bash
./run_experiment.sh run
```

##### `analyze`

Analyzes collected results and generates reports.

```bash
./run_experiment.sh analyze
```

##### `shell`

Starts an interactive shell inside the Docker container.

```bash
./run_experiment.sh shell
```

##### `jupyter`

Starts Jupyter notebook for interactive analysis.

```bash
./run_experiment.sh jupyter
```

##### `clean`

Cleans up Docker containers and images.

```bash
./run_experiment.sh clean
```

##### `help`

Shows help message with available commands.

```bash
./run_experiment.sh help
```

---

### build_benchmarks.sh

**Location:** `scripts/build_benchmarks.sh`

**Purpose:** Compiles benchmark programs for RISC-V architecture.

**Usage:**
```bash
./scripts/build_benchmarks.sh
```

**Features:**
- Automatically detects RISC-V toolchain
- Supports both riscv64-linux-gnu-gcc and riscv64-unknown-elf-gcc
- Cleans previous builds
- Verifies compiled binaries
- Provides colored status output

**Output:**
- `benchmarks/build/tinyml.elf`
- `benchmarks/build/conv2d.elf`

---

## Environment Variables

### Docker Environment

- `GEM5_HOME`: Path to GEM5 installation (default: `/opt/gem5`)
- `DRAMSIM3_HOME`: Path to DRAMSim3 installation (default: `/opt/dramsim3`)
- `RISCV_CROSS_COMPILE`: RISC-V cross-compiler prefix (default: `riscv64-linux-gnu-`)

### Configuration Overrides

#### DDR4
- `DDR4_DEVICE_CONFIG`: Path to DDR4 device configuration file
- `DDR_SYSTEM_CONFIG`: Path to system interconnect configuration file
- `DRAMSIM3_OUTPUT_DIR`: DRAMSim3 output directory

#### DDR5
- `DDR5_DEVICE_CONFIG`: Path to DDR5 device configuration file
- `DDR_SYSTEM_CONFIG`: Path to system interconnect configuration file
- `DRAMSIM3_OUTPUT_DIR`: DRAMSim3 output directory

#### HBM2
- `HBM2_DEVICE_CONFIG`: Path to HBM2 device configuration file
- `DDR_SYSTEM_CONFIG`: Path to system interconnect configuration file
- `DRAMSIM3_OUTPUT_DIR`: DRAMSim3 output directory

---

## Return Codes

### Shell Scripts

- `0`: Success
- `1`: General error
- `2`: Missing dependencies
- `3`: Build failure
- `4`: Simulation failure

### Python Scripts

- `0`: Success
- `1`: General error or simulation failure

---

## See Also

- [README.md](../README.md) - Project overview and quick start
- [Troubleshooting Guide](TROUBLESHOOTING.md) - Common issues and solutions
- [Performance Tuning Guide](PERFORMANCE_TUNING.md) - Optimization tips
