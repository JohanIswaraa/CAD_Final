# Performance Tuning Guide

## Table of Contents

- [Overview](#overview)
- [Simulation Performance Optimization](#simulation-performance-optimization)
  - [CPU Model Selection](#cpu-model-selection)
  - [Cache Configuration](#cache-configuration)
  - [Checkpoint and Fast-Forward](#checkpoint-and-fast-forward)
  - [Parallel Execution](#parallel-execution)
- [Benchmark Optimization](#benchmark-optimization)
  - [Reducing Iteration Counts](#reducing-iteration-counts)
  - [Compiler Optimizations](#compiler-optimizations)
  - [Memory Access Patterns](#memory-access-patterns)
- [Memory Configuration Tuning](#memory-configuration-tuning)
  - [DRAMSim3 Parameters](#dramsim3-parameters)
  - [Memory Timing](#memory-timing)
  - [Bandwidth Optimization](#bandwidth-optimization)
- [Docker and System Optimization](#docker-and-system-optimization)
  - [Resource Allocation](#resource-allocation)
  - [Volume Optimization](#volume-optimization)
  - [Build Optimization](#build-optimization)
- [Analysis and Reporting Performance](#analysis-and-reporting-performance)
- [Best Practices](#best-practices)

---

## Overview

This guide provides strategies to optimize the performance of GEM5 simulations, benchmark execution, and analysis workflows for the CAD Memory Technology Study project. Implementing these optimizations can reduce simulation time from hours to minutes.

### Quick Wins

1. **Use SimpleCPU for initial testing** (10-100x faster)
2. **Reduce benchmark iteration counts** during development
3. **Allocate sufficient RAM to Docker** (16GB recommended)
4. **Run experiments in parallel** across multiple machines
5. **Use checkpoints** to skip initialization phases

---

## Simulation Performance Optimization

### CPU Model Selection

GEM5 provides multiple CPU models with different accuracy/speed tradeoffs.

#### AtomicSimpleCPU (Fastest, Least Accurate)

**Speed:** 10-100x faster than O3CPU
**Use Case:** Initial development, debugging, sanity checks

```python
from m5.objects import AtomicSimpleCPU

system.cpu = AtomicSimpleCPU()
system.mem_mode = "atomic"  # Must use atomic mode
```

**Pros:**
- Extremely fast simulations
- Good for testing configurations
- Minimal memory usage

**Cons:**
- No timing accuracy
- No pipeline modeling
- Not suitable for performance comparisons

---

#### TimingSimpleCPU (Moderate Speed, Moderate Accuracy)

**Speed:** 5-20x faster than O3CPU
**Use Case:** Quick performance estimates, large-scale experiments

```python
from m5.objects import TimingSimpleCPU

system.cpu = TimingSimpleCPU()
system.mem_mode = "timing"
```

**Pros:**
- Reasonable timing accuracy
- Much faster than O3CPU
- Cache and memory interactions modeled

**Cons:**
- Simplified pipeline
- No out-of-order execution
- May miss performance bottlenecks

---

#### O3CPU (Slowest, Most Accurate)

**Speed:** Baseline (1x)
**Use Case:** Final experiments, detailed analysis, publication results

```python
from m5.objects import O3CPU

system.cpu = O3CPU()
system.mem_mode = "timing"
```

**Pros:**
- Accurate pipeline modeling
- Out-of-order execution
- Realistic performance metrics

**Cons:**
- Very slow simulations
- High memory usage
- Long build times

---

#### Recommended Workflow

```bash
# Phase 1: Development (AtomicSimpleCPU)
# Test configurations, debug issues, verify functionality

# Phase 2: Validation (TimingSimpleCPU)
# Quick performance sweep, identify trends

# Phase 3: Publication (O3CPU)
# Final accurate results for paper/report
```

---

### Cache Configuration

Smaller caches simulate faster but may not reflect realistic performance.

#### Development Configuration (Fast)

```python
system = create_riscv_system(
    binary_path=binary,
    memory_controller=mem_ctrl,
    l1i_size="8kB",   # Smaller
    l1d_size="8kB",
    l2_size="128kB",
    cpu_clock="4GHz"  # Higher clock to reduce ticks
)
```

**Simulation Speed:** 2-5x faster
**Accuracy:** Lower (unrealistic cache sizes)

---

#### Production Configuration (Accurate)

```python
system = create_riscv_system(
    binary_path=binary,
    memory_controller=mem_ctrl,
    l1i_size="32kB",  # Realistic
    l1d_size="32kB",
    l2_size="1MB",
    cpu_clock="2GHz"  # Realistic frequency
)
```

**Simulation Speed:** Baseline
**Accuracy:** High (realistic configurations)

---

### Checkpoint and Fast-Forward

Skip initialization and focus simulation on regions of interest.

#### Creating Checkpoints

```python
import m5

# Fast-forward through initialization (1 billion ticks)
print("Fast-forwarding initialization...")
exit_event = m5.simulate(1000000000)

# Take checkpoint
print("Creating checkpoint...")
m5.checkpoint("checkpoints/after_init")

# Reset statistics
m5.stats.reset()

# Run region of interest
print("Running measurement phase...")
exit_event = m5.simulate()
```

#### Using Checkpoints

```bash
# First run: create checkpoint
/opt/gem5/build/RISCV/gem5.opt \
    --outdir=results/checkpoint \
    configs/ddr4_config.py \
    benchmarks/build/tinyml.elf

# Subsequent runs: restore checkpoint
/opt/gem5/build/RISCV/gem5.opt \
    --outdir=results/ddr4 \
    -r 1 \  # Restore checkpoint 1
    configs/ddr4_config.py \
    benchmarks/build/tinyml.elf
```

**Speed Improvement:** Skip 30-70% of simulation time

---

### Parallel Execution

Run multiple simulations simultaneously.

#### GNU Parallel

```bash
#!/bin/bash
# run_parallel.sh

export -f run_single_simulation

parallel -j 4 run_single_simulation ::: ddr4 ddr5 hbm2 ::: tinyml conv2d

function run_single_simulation() {
    memory=$1
    benchmark=$2
    python3 scripts/run_single_experiment.py \
        --memory-type $memory \
        --benchmark $benchmark \
        --config configs/${memory}_config.py \
        --output results/${memory}/${benchmark}_${memory}.json
}
```

#### Python Multiprocessing

```python
import multiprocessing as mp
from itertools import product

def run_experiment(args):
    memory_type, benchmark = args
    # Run simulation...
    return results

memory_types = ["ddr4", "ddr5", "hbm2"]
benchmarks = ["tinyml", "conv2d"]
experiments = list(product(memory_types, benchmarks))

with mp.Pool(processes=4) as pool:
    results = pool.map(run_experiment, experiments)
```

**Speed Improvement:** Linear with number of cores (up to available resources)

---

## Benchmark Optimization

### Reducing Iteration Counts

Adjust loop counts for faster development cycles.

#### TinyML Benchmark

```c
// benchmarks/tinyml/tinyml.c

// Development configuration (FAST)
#define INFERENCE_LOOP_COUNT 10  // Reduced from 250

// Production configuration (ACCURATE)
#define INFERENCE_LOOP_COUNT 250
```

**Speed Improvement:** 25x faster for development

---

#### Conv2D Benchmark

```c
// benchmarks/conv2d/conv2d.c

// Development: smaller sizes
size_t width = 64;      // Default: 128
size_t height = 64;
size_t iterations = 8;  // Default: 64

// Production: full sizes
size_t width = 128;
size_t height = 128;
size_t iterations = 64;
```

Or pass as command-line arguments:

```bash
# Fast development run
benchmarks/build/conv2d.elf 64 64 3 8

# Full production run
benchmarks/build/conv2d.elf 128 128 3 64
```

**Speed Improvement:** 4-8x faster for development

---

### Compiler Optimizations

#### Optimization Levels

**Development Build (Fast Compile):**
```makefile
CFLAGS = -O0 -g -std=c11
```
- Fast compilation
- Good for debugging
- Slow execution

**Production Build (Fast Execution):**
```makefile
CFLAGS = -O3 -std=c11 -march=rv64gc
```
- Slower compilation
- Optimized code
- Fast execution

**Aggressive Optimization:**
```makefile
CFLAGS = -O3 -flto -ffast-math -funroll-loops -march=rv64gc -mtune=sifive-7
```
- Maximum performance
- May change behavior
- Use with caution

---

#### Link-Time Optimization (LTO)

```makefile
CFLAGS = -O3 -flto
LDFLAGS = -flto -fuse-linker-plugin
```

**Speed Improvement:** 10-30% faster execution

---

### Memory Access Patterns

Optimize data layout for better cache utilization.

#### Poor Locality (Slow)

```c
// Column-major access (bad for caches)
for (int i = 0; i < height; i++) {
    for (int j = 0; j < width; j++) {
        sum += matrix[j][i];  // Strided access
    }
}
```

#### Good Locality (Fast)

```c
// Row-major access (cache-friendly)
for (int i = 0; i < height; i++) {
    for (int j = 0; j < width; j++) {
        sum += matrix[i][j];  // Sequential access
    }
}
```

#### Data Alignment

```c
// Ensure cache line alignment
#define CACHE_LINE_SIZE 64

typedef struct __attribute__((aligned(CACHE_LINE_SIZE))) {
    float data[16];
} aligned_data_t;
```

---

## Memory Configuration Tuning

### DRAMSim3 Parameters

#### Fast Configuration (Development)

```ini
# dramsim3/configs/fast_ddr4.ini

# Reduce timing parameters
tCK = 1.25          # Faster clock (800 MHz)
tRCD = 10           # Reduced from realistic 14
tRP = 10            # Reduced from realistic 14
tRAS = 20           # Reduced from realistic 32

# Simplify channel configuration
num_channels = 1    # Single channel
num_ranks = 1       # Single rank
```

**Speed Improvement:** 1.5-2x faster

---

#### Accurate Configuration (Production)

```ini
# Use default DRAMSim3 configs
# /opt/dramsim3/configs/DDR4_8Gb_x8_3200.ini

# Realistic timing parameters
tCK = 0.625         # 1600 MHz
tRCD = 14
tRP = 14
tRAS = 32

# Realistic channel configuration
num_channels = 2
num_ranks = 2
```

---

### Memory Timing

Trade accuracy for speed during development.

```python
# Fast memory (unrealistic but fast simulation)
class FastDRAMInterface:
    tRCD = 1
    tCL = 1
    tRP = 1
    tRAS = 4

# Realistic memory (accurate but slow simulation)
class RealisticDDR4:
    tRCD = 14
    tCL = 14
    tRP = 14
    tRAS = 32
```

---

### Bandwidth Optimization

#### Single Channel vs Multi-Channel

```ini
# Single channel (faster simulation, lower bandwidth)
num_channels = 1
channel_width = 64

# Multi-channel (slower simulation, higher bandwidth)
num_channels = 4
channel_width = 64
```

**Rule of Thumb:**
- Use single channel for development
- Use multi-channel for production measurements

---

## Docker and System Optimization

### Resource Allocation

#### docker-compose.yml Optimization

```yaml
services:
  cad-experiment:
    image: cad-experiment:latest
    mem_limit: 16g           # Allocate sufficient RAM
    memswap_limit: 16g       # Prevent swapping
    cpus: 8                  # Allocate multiple cores
    shm_size: 2g             # Shared memory for IPC
    ulimits:
      nofile:
        soft: 65536
        hard: 65536
    environment:
      - OMP_NUM_THREADS=8    # OpenMP parallelism
```

---

#### System-Level Tuning

```bash
# Increase file descriptor limit
ulimit -n 65536

# Disable CPU frequency scaling for consistent results
sudo cpupower frequency-set --governor performance

# Disable transparent huge pages
echo never | sudo tee /sys/kernel/mm/transparent_hugepage/enabled

# Increase shared memory
sudo sysctl -w kernel.shmmax=17179869184
sudo sysctl -w kernel.shmall=4194304
```

---

### Volume Optimization

#### Use tmpfs for Temporary Files

```yaml
services:
  cad-experiment:
    volumes:
      - ./benchmarks:/workspace/benchmarks
      - ./configs:/workspace/configs
      - ./scripts:/workspace/scripts
      - type: tmpfs                    # RAM-based filesystem
        target: /workspace/results
        tmpfs:
          size: 4g
      - type: tmpfs
        target: /workspace/logs
        tmpfs:
          size: 2g
```

**Speed Improvement:** 2-5x faster I/O for results

**Note:** Copy results to persistent storage after experiments complete

---

### Build Optimization

#### Multi-Stage Build Caching

```dockerfile
# Cache Python dependencies separately
FROM base as python-deps
RUN pip3 install --no-cache-dir numpy pandas matplotlib

# Cache GEM5 build
FROM base as gem5-builder
COPY --from=cache /opt/gem5/build /opt/gem5/build

# Final stage
FROM base as final
COPY --from=python-deps /usr/local/lib/python3.10 /usr/local/lib/python3.10
COPY --from=gem5-builder /opt/gem5 /opt/gem5
```

---

#### Reduce Build Context

```
# .dockerignore
results/
logs/
*.pyc
__pycache__/
.git/
*.md
docs/
```

**Speed Improvement:** Faster Docker builds and context copying

---

## Analysis and Reporting Performance

### Efficient Data Loading

#### Load Only Required Data

```python
import pandas as pd

# Slow: Load entire dataset
df = pd.read_csv("results/all_results.csv")

# Fast: Load specific columns
df = pd.read_csv(
    "results/all_results.csv",
    usecols=["memory_type", "sim_seconds", "avg_bandwidth"]
)

# Faster: Use Parquet format
df.to_parquet("results/all_results.parquet")
df = pd.read_parquet("results/all_results.parquet")
```

---

### Parallel Analysis

```python
import multiprocessing as mp
import pandas as pd

def analyze_file(filepath):
    df = pd.read_json(filepath)
    # Perform analysis
    return results

files = glob.glob("results/**/*.json", recursive=True)

with mp.Pool(processes=4) as pool:
    results = pool.map(analyze_file, files)

summary = pd.concat(results)
```

---

### Plotting Optimization

```python
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend (faster)

import matplotlib.pyplot as plt

# Pre-allocate figure size
fig, ax = plt.subplots(figsize=(10, 6), dpi=100)

# Reduce number of data points for line plots
df_sampled = df[::10]  # Every 10th point

# Save to file instead of showing
plt.savefig("plot.png", bbox_inches='tight')
plt.close(fig)  # Free memory
```

---

## Best Practices

### Development Workflow

1. **Quick Iteration Phase:**
   - Use AtomicSimpleCPU
   - Reduce benchmark iterations (10x)
   - Small cache sizes
   - Single memory channel
   - Fast timing parameters

2. **Validation Phase:**
   - Use TimingSimpleCPU
   - Moderate benchmark iterations (5x)
   - Medium cache sizes
   - Test all memory types

3. **Production Phase:**
   - Use O3CPU
   - Full benchmark iterations (1x)
   - Realistic configurations
   - Multiple runs for statistics

---

### Profiling Simulations

```bash
# Profile GEM5 execution
perf record -g /opt/gem5/build/RISCV/gem5.opt \
    configs/ddr4_config.py \
    benchmarks/build/tinyml.elf

perf report

# Profile Python scripts
python3 -m cProfile -o profile.stats scripts/analyze_results.py
python3 -m pstats profile.stats
```

---

### Performance Monitoring

```python
# Add timing instrumentation
import time

start = time.time()
# ... simulation or analysis ...
end = time.time()

print(f"Completed in {end - start:.2f} seconds")
```

---

### Resource Monitoring

```bash
# Monitor Docker container resources
docker stats cad-experiment

# Monitor host resources
htop
iotop
```

---

## Performance Comparison

| Configuration | Simulation Time | Accuracy | Use Case |
|---------------|----------------|----------|----------|
| AtomicSimpleCPU + Fast Params | 1 minute | Low | Development |
| TimingSimpleCPU + Medium Params | 10 minutes | Medium | Validation |
| O3CPU + Realistic Params | 2 hours | High | Production |

---

## Summary

### Quick Reference Card

```bash
# Fast development iteration
# - AtomicSimpleCPU
# - 10x fewer iterations
# - Small caches
# Expected time: 1-5 minutes per run

# Validation sweep
# - TimingSimpleCPU
# - 5x fewer iterations
# - Medium caches
# Expected time: 10-30 minutes per run

# Production experiments
# - O3CPU
# - Full iterations
# - Realistic configurations
# Expected time: 1-4 hours per run
```

---

## See Also

- [API Documentation](API.md) - Configuration details
- [Troubleshooting Guide](TROUBLESHOOTING.md) - Common issues
- [README.md](../README.md) - Quick start guide
