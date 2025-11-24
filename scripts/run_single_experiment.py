#!/usr/bin/env python3
"""
Single Experiment Runner for CAD Memory Technology Study
Runs a single experiment with specified memory type and benchmark
"""

import argparse
import subprocess
import json
import time
import os
import sys
from pathlib import Path

def run_gem5_simulation(memory_type, benchmark, config_file, output_file):
    """Run GEM5 simulation with specified parameters"""

    # Check if benchmark exists
    benchmark_path = f"benchmarks/build/{benchmark}.elf"
    if not os.path.exists(benchmark_path):
        print(f"Error: Benchmark file not found: {benchmark_path}")
        print("Please run './scripts/build_benchmarks.sh' first to compile benchmarks")
        return None

    # GEM5 command - use full path to gem5.opt
    gem5_cmd = [
        "/opt/gem5/build/RISCV/gem5.opt",
        "--outdir", f"results/{memory_type}",
        config_file,
        benchmark_path
    ]
    
    print(f"Running GEM5 simulation: {' '.join(gem5_cmd)}")
    
    # Run simulation
    start_time = time.time()
    result = subprocess.run(gem5_cmd, capture_output=True, text=True)
    end_time = time.time()
    
    # Check if simulation was successful
    if result.returncode != 0:
        print(f"Error running simulation: {result.stderr}")
        return None
    
    # Extract performance metrics from GEM5 output
    metrics = extract_metrics(f"results/{memory_type}/stats.txt")
    metrics['execution_time'] = end_time - start_time
    metrics['memory_type'] = memory_type
    metrics['benchmark'] = benchmark
    
    # Save results
    with open(output_file, 'w') as f:
        json.dump(metrics, f, indent=2)
    
    return metrics

def extract_metrics(stats_file):
    """Extract performance metrics from GEM5 stats.txt"""
    metrics = {}
    
    try:
        with open(stats_file, 'r') as f:
            for line in f:
                if 'sim_seconds' in line:
                    metrics['sim_seconds'] = float(line.split()[1])
                elif 'system.cpu.icache.overall_miss_rate::total' in line:
                    metrics['icache_miss_rate'] = float(line.split()[1])
                elif 'system.cpu.dcache.overall_miss_rate::total' in line:
                    metrics['dcache_miss_rate'] = float(line.split()[1])
                elif 'system.mem_ctrls.bytes_read::total' in line:
                    metrics['bytes_read'] = int(line.split()[1])
                elif 'system.mem_ctrls.bytes_written::total' in line:
                    metrics['bytes_written'] = int(line.split()[1])
                elif 'system.mem_ctrls.avg_bandwidth::total' in line:
                    metrics['avg_bandwidth'] = float(line.split()[1])
                elif 'system.mem_ctrls.avg_latency::total' in line:
                    metrics['avg_latency'] = float(line.split()[1])
    except FileNotFoundError:
        print(f"Warning: Stats file {stats_file} not found")
    
    return metrics

def main():
    parser = argparse.ArgumentParser(description='Run single experiment')
    parser.add_argument('--memory-type', required=True, choices=['ddr4', 'ddr5', 'hbm2'],
                        help='Memory type to test')
    parser.add_argument('--benchmark', required=True, choices=['tinyml', 'conv2d'],
                        help='Benchmark to run')
    parser.add_argument('--config', required=True, help='GEM5 configuration file')
    parser.add_argument('--output', required=True, help='Output JSON file')
    
    args = parser.parse_args()
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(args.output), exist_ok=True)
    
    # Run experiment
    metrics = run_gem5_simulation(args.memory_type, args.benchmark, args.config, args.output)
    
    if metrics:
        print(f"Experiment completed successfully!")
        print(f"Results saved to: {args.output}")
        print(f"Execution time: {metrics['execution_time']:.2f} seconds")
    else:
        print("Experiment failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()