# Changelog

## [Week 1-2 & Week 5-6 Updates] - 2025-11-24

### Week 1-2 Point 3: RISC-V Toolchain Setup ✅

#### Added
- **RISC-V Cross-Compiler Installation** in Dockerfile
  - Added `gcc-riscv64-linux-gnu` and `g++-riscv64-linux-gnu` packages
  - Set `RISCV_CROSS_COMPILE` environment variable
  - Location: `Dockerfile:33-34, 70`

- **Benchmark Build Script** (`scripts/build_benchmarks.sh`)
  - Automatic RISC-V toolchain detection
  - Support for both `riscv64-linux-gnu-gcc` and `riscv64-unknown-elf-gcc`
  - Colored status output
  - Binary verification
  - Clean build process

- **Enhanced Experiment Runner** (`run_experiment.sh`)
  - Added `compile` command to build benchmarks
  - Automatic compilation before running experiments
  - Updated help documentation

#### Fixed
- **Benchmark Path Issues** in `scripts/run_single_experiment.py`
  - Changed from `benchmarks/{benchmark}.elf` to `benchmarks/build/{benchmark}.elf`
  - Added existence check for benchmark binaries
  - Use full path to `gem5.opt`: `/opt/gem5/build/RISCV/gem5.opt`

- **Python Import Issues** in Configuration Files
  - Added sys.path configuration to all config files (`ddr4_config.py`, `ddr5_config.py`, `hbm2_config.py`)
  - Ensures `riscv_cpu` module can be imported correctly

---

### Week 5-6 Point 3: Documentation ✅

#### Added Complete Documentation Suite

1. **API Documentation** (`docs/API.md`)
   - Comprehensive API reference for all modules
   - Configuration module documentation (`riscv_cpu.py`, `ddr4_config.py`, etc.)
   - Script documentation (`run_single_experiment.py`, `analyze_results.py`, etc.)
   - Shell script reference (`run_experiment.sh`, `build_benchmarks.sh`)
   - Environment variable documentation
   - Usage examples and code snippets
   - Return codes reference

2. **Troubleshooting Guide** (`docs/TROUBLESHOOTING.md`)
   - Docker issues (build failures, container issues, permissions)
   - GEM5 issues (build failures, simulation errors, import errors)
   - Benchmark compilation issues (toolchain, compilation errors)
   - DRAMSim3 issues (config files, memory model errors)
   - Performance issues (slow simulations, out of memory)
   - Results and analysis issues
   - Debug output instructions
   - Diagnostic information collection
   - Quick fixes reference

3. **Performance Tuning Guide** (`docs/PERFORMANCE_TUNING.md`)
   - CPU model selection strategies (AtomicSimpleCPU, TimingSimpleCPU, O3CPU)
   - Cache configuration optimization
   - Checkpoint and fast-forward techniques
   - Parallel execution strategies
   - Benchmark optimization (iteration counts, compiler flags)
   - Memory configuration tuning
   - Docker and system optimization
   - Analysis performance improvements
   - Best practices and workflows
   - Performance comparison tables

4. **Updated README.md**
   - Added documentation section with links to all guides
   - Updated TODO list to show completed tasks
   - Added `compile` command to available commands
   - Enhanced troubleshooting section
   - Updated Week 1-2 and Week 5-6 completion status

---

### Problems Fixed

#### 1. Missing RISC-V Toolchain
**Problem:** Docker container didn't have RISC-V cross-compiler installed
**Solution:** Added `gcc-riscv64-linux-gnu` and `g++-riscv64-linux-gnu` to Dockerfile

#### 2. Incorrect Benchmark Paths
**Problem:** Scripts looked for benchmarks in wrong location
**Solution:** Updated paths from `benchmarks/*.elf` to `benchmarks/build/*.elf`

#### 3. Missing gem5.opt Path
**Problem:** Scripts used relative path to gem5.opt which might not work
**Solution:** Changed to absolute path `/opt/gem5/build/RISCV/gem5.opt`

#### 4. Python Import Errors
**Problem:** Config files couldn't import `riscv_cpu` module
**Solution:** Added sys.path configuration to all config files

#### 5. No Build Automation
**Problem:** No automated way to compile benchmarks
**Solution:** Created `build_benchmarks.sh` script and integrated into workflow

#### 6. Missing Documentation
**Problem:** No API docs, troubleshooting guide, or performance tuning guide
**Solution:** Created comprehensive documentation suite in `docs/` directory

---

### File Changes Summary

#### Modified Files
```
Dockerfile                              - Added RISC-V toolchain
run_experiment.sh                       - Added compile command and build automation
scripts/run_single_experiment.py        - Fixed benchmark paths and gem5 path
configs/ddr4_config.py                  - Added sys.path fix
configs/ddr5_config.py                  - Added sys.path fix
configs/hbm2_config.py                  - Added sys.path fix
README.md                               - Updated documentation and TODO lists
```

#### New Files
```
scripts/build_benchmarks.sh             - Benchmark compilation script
docs/API.md                             - API documentation
docs/TROUBLESHOOTING.md                 - Troubleshooting guide
docs/PERFORMANCE_TUNING.md              - Performance tuning guide
CHANGELOG.md                            - This file
```

---

### Testing Checklist

Before using the updated project, verify:

- [ ] Docker builds successfully: `./run_experiment.sh build`
- [ ] Benchmarks compile: `./run_experiment.sh compile`
- [ ] Benchmarks exist: `ls -la benchmarks/build/*.elf`
- [ ] GEM5 configs load: `docker-compose run --rm cad-experiment python3 -m py_compile configs/*.py`
- [ ] Test simulation runs: `./run_experiment.sh shell` then run a quick test

---

### Next Steps

1. **Build Docker Image**
   ```bash
   ./run_experiment.sh build
   ```

2. **Compile Benchmarks**
   ```bash
   ./run_experiment.sh compile
   ```

3. **Run Experiments**
   ```bash
   ./run_experiment.sh run
   ```

4. **Analyze Results**
   ```bash
   ./run_experiment.sh analyze
   ```

---

### Known Limitations

1. **First Docker Build**: Takes 30-60 minutes due to GEM5 compilation
2. **Simulation Time**: O3CPU simulations can take 1-4 hours per benchmark
3. **Memory Requirements**: Minimum 8GB RAM recommended, 16GB+ preferred
4. **DRAMSim3 DDR5 Configs**: May need custom INI files for specific DDR5 variants

---

### Future Enhancements

Potential improvements for future development:

- [ ] Add more TinyML algorithm variants
- [ ] Implement different Conv2D kernel sizes (5x5, 7x7)
- [ ] Create automated performance regression testing
- [ ] Add CI/CD pipeline for automated testing
- [ ] Implement result caching to avoid re-running experiments
- [ ] Add GPU acceleration support for analysis scripts
- [ ] Create web-based dashboard for result visualization

---

### References

- [GEM5 Documentation](https://www.gem5.org/documentation/)
- [DRAMSim3 GitHub](https://github.com/umd-memsys/DRAMSim3)
- [RISC-V Toolchain](https://github.com/riscv-collab/riscv-gnu-toolchain)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)

---

### Contributors

- Project setup and configuration by development team
- Week 1-2 & 5-6 tasks completed on 2025-11-24

---

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
