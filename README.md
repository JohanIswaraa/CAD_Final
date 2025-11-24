# CAD Memory Technology Study

## Project Overview

This study proposes a comparative analysis of DDR4, DDR5, and HBM2 memory technologies to evaluate their performance in terms of time efficiency and bandwidth utilization when running TinyML and convolution2D machine learning algorithms. The experiments are conducted using the GEM5 simulator integrated with DRAMSim3 memory simulator.

## 🎯 Project Goals

- Compare DDR4, DDR5, and HBM2 memory technologies
- Evaluate performance for TinyML and Conv2D algorithms
- Measure execution time, bandwidth, latency, and cache hit rates
- Provide data-driven guidance for RISC-V ML workloads

## 📋 Prerequisites

### System Requirements
- **OS**: Linux (Ubuntu 20.04+ recommended)
- **RAM**: Minimum 8GB (16GB+ recommended for simulations)
- **Storage**: 20GB+ free space
- **CPU**: Multi-core processor (4+ cores recommended)

### Software Requirements
- **Docker** (20.10+)
- **Docker Compose** (1.29+)
- **Git**

### Installation Commands
```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Verify installations
docker --version
docker-compose --version
```

## 🚀 Quick Start

### 1. Clone and Setup
```bash
git clone <your-repo-url>
cd CAD
chmod +x run_experiment.sh
```

### 2. Build Docker Environment
```bash
./run_experiment.sh build
```
*This will take 30-60 minutes for the first build*

### 3. Run Experiments
```bash
# Run all experiments
./run_experiment.sh run

# Or run specific experiment
./run_experiment.sh shell
# Then inside container:
python3 scripts/run_single_experiment.py --memory-type ddr4 --benchmark tinyml --config configs/ddr4_config.py --output results/ddr4/tinyml_ddr4.json
```

### 4. Analyze Results
```bash
./run_experiment.sh analyze
```

## 📁 Project Structure

```
CAD/
├── Dockerfile                 # Multi-stage Docker build
├── docker-compose.yml        # Container orchestration
├── run_experiment.sh         # Main experiment runner
├── .dockerignore             # Docker ignore file
├── README.md                 # This file
├── CADProject.txt           # Original project proposal
│
├── scripts/                  # Experiment automation & analysis
│   ├── run_single_experiment.py
│   ├── analyze_results.py    # Result aggregation
│   ├── detect_regressions.py # Baseline comparisons
│   └── generate_report.py    # Markdown report builder
│
├── configs/                  # GEM5 configurations
│   ├── ddr4_config.py        # [TODO]
│   ├── ddr5_config.py        # [TODO]
│   └── hbm2_config.py        # [TODO]
│
├── benchmarks/               # Test programs
│   ├── tinyml/               # [TODO]
│   │   ├── tinyml.c
│   │   └── Makefile
│   └── conv2d/               # [TODO]
│       ├── conv2d.c
│       └── Makefile
│
├── results/                  # Experiment results
│   ├── ddr4/                 # DDR4 results
│   ├── ddr5/                 # DDR5 results
│   ├── hbm2/                 # HBM2 results
│   └── analysis/             # Analysis outputs
│
└── logs/                     # Experiment logs
```

## 🔧 Available Commands

| Command | Description |
|---------|-------------|
| `./run_experiment.sh build` | Build Docker image with GEM5 and DRAMSim3 |
| `./run_experiment.sh compile` | Compile benchmarks for RISC-V |
| `./run_experiment.sh run` | Run all experiments (DDR4, DDR5, HBM2) |
| `./run_experiment.sh shell` | Start interactive shell in container |
| `./run_experiment.sh jupyter` | Start Jupyter notebook for analysis |
| `./run_experiment.sh analyze` | Analyze collected results |
| `./run_experiment.sh clean` | Clean up Docker resources |
| `./run_experiment.sh help` | Show help message |

## 📈 Analysis Utilities

- `python3 scripts/analyze_results.py --input-dir results --output-dir results/analysis`  
  Aggregate JSON outputs and write CSV/JSON summaries.
- `python3 scripts/detect_regressions.py --baseline results_baseline --current results`  
  Compare a baseline directory against the latest results and flag degradations.
- `python3 scripts/generate_report.py --input-dir results --output results/analysis/report.md`  
  Produce a Markdown summary highlighting top-performing memory configurations.

## 📊 Experiment Configuration

### Memory Types
- **DDR4**: Standard DDR4 configurations (2133-3200 MHz)
- **DDR5**: DDR5 configurations (4800-6400 MHz) - *Custom configs needed*
- **HBM2**: High Bandwidth Memory 2 (1-4 GB stacks)

### Benchmarks
- **TinyML**: Lightweight ML algorithms for edge devices
- **Conv2D**: 2D Convolution operations for image processing

### Metrics Collected
- Execution time (sim_seconds)
- Average bandwidth (GB/s)
- Average memory latency (ns)
- Cache hit rates (L1, L2, L3)
- Row buffer hit rate
- Memory utilization

## 🚧 TODO List

### High Priority (Week 1-2)
- [x] **Create GEM5 configuration files**
  - [x] `configs/ddr4_config.py` - DDR4 memory configuration
  - [x] `configs/ddr5_config.py` - DDR5 memory configuration
  - [x] `configs/hbm2_config.py` - HBM2 memory configuration
  - [x] `configs/riscv_cpu.py` - RISC-V O3CPU configuration

- [x] **Create benchmark programs**
  - [x] `benchmarks/tinyml/tinyml.c` - TinyML algorithm implementation
  - [x] `benchmarks/conv2d/conv2d.c` - Conv2D algorithm implementation
  - [x] `benchmarks/Makefile` - Build system for benchmarks

- [x] **Set up RISC-V toolchain**
  - [x] Install RISC-V GCC compiler
  - [x] Create cross-compilation scripts
  - [x] Test benchmark compilation

### Medium Priority (Week 3-4)
- [x] **Create experiment scripts**
  - [x] `scripts/analyze_results.py` - Results analysis and visualization
  - [x] `scripts/generate_plots.py` - Performance comparison charts
  - [x] `scripts/batch_runner.py` - Batch experiment execution

- [ ] **Add DDR5 memory configurations**
  - [ ] Research DDR5 timing parameters
  - [x] Create DDR5 DRAMSim3 config files
  - [ ] Validate DDR5 configurations

- [x] **Create validation tests**
  - [x] `tests/test_configurations.py` - Validate GEM5 configs
  - [x] `tests/test_benchmarks.py` - Validate benchmark programs
  - [x] `tests/integration_test.py` - End-to-end test

### Low Priority (Week 5-6)
- [x] **Enhance analysis tools**
  - [x] Statistical analysis scripts
  - [x] Performance regression detection
  - [x] Automated report generation

- [ ] **Add more benchmarks**
  - [ ] Additional TinyML algorithms
  - [ ] Different Conv2D kernel sizes
  - [ ] Memory-intensive workloads

- [x] **Documentation**
  - [x] API documentation
  - [x] Troubleshooting guide
  - [x] Performance tuning guide

## 📖 Documentation

### Comprehensive Guides

- **[API Documentation](docs/API.md)** - Detailed API reference for all modules and scripts
- **[Troubleshooting Guide](docs/TROUBLESHOOTING.md)** - Solutions to common issues and problems
- **[Performance Tuning Guide](docs/PERFORMANCE_TUNING.md)** - Optimization strategies for faster simulations

### Quick Troubleshooting

#### Docker Build Fails
```bash
# Check Docker daemon
sudo systemctl status docker

# Clean Docker cache
docker system prune -a

# Rebuild from scratch
./run_experiment.sh clean
./run_experiment.sh build
```

#### GEM5 Simulation Fails
```bash
# Check GEM5 build
docker-compose run --rm cad-experiment ls -la /opt/gem5/build/RISCV/

# Check benchmark compilation
docker-compose run --rm cad-experiment file benchmarks/build/tinyml.elf

# Check configuration syntax
docker-compose run --rm cad-experiment python3 -m py_compile configs/ddr4_config.py
```

#### Memory Issues
```bash
# Increase Docker memory limit
# Edit docker-compose.yml and increase memory limits
# Or run with: docker run --memory=16g ...
```

### Getting Help
1. Check the [Troubleshooting Guide](docs/TROUBLESHOOTING.md) for detailed solutions
2. Check the logs: `docker-compose logs cad-experiment`
3. Run interactive shell: `./run_experiment.sh shell`
4. Check GEM5 documentation: `/opt/gem5/docs/`
5. Check DRAMSim3 documentation: `/opt/dramsim3/README.md`

## 📈 Expected Results

After completing all experiments, you should have:

1. **Performance comparison tables** showing:
   - Execution time for each memory type
   - Bandwidth utilization
   - Memory latency comparisons
   - Cache performance metrics

2. **Visualization charts** showing:
   - Performance vs. memory type
   - Bandwidth vs. workload
   - Latency distribution
   - Cost-performance trade-offs

3. **Analysis report** with:
   - Statistical significance tests
   - Performance recommendations
   - Memory technology selection guidelines
   - Future work suggestions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-feature`
3. Make your changes
4. Test thoroughly: `./run_experiment.sh run`
5. Commit changes: `git commit -m "Add new feature"`
6. Push to branch: `git push origin feature/new-feature`
7. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📚 References

- [GEM5 Simulator Documentation](https://www.gem5.org/documentation/)
- [DRAMSim3 Documentation](https://github.com/umd-memsys/DRAMSim3)
- [RISC-V Instruction Set Manual](https://riscv.org/technical/specifications/)
- [TinyML Foundation](https://www.tinyml.org/)

## 📞 Contact

For questions or issues, please:
1. Check the troubleshooting section above
2. Search existing issues in the repository
3. Create a new issue with detailed description
4. Contact the project maintainers

---

**Happy Experimenting! 🚀**
