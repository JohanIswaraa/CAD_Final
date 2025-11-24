# Troubleshooting Guide

## Table of Contents

- [Docker Issues](#docker-issues)
  - [Docker Build Failures](#docker-build-failures)
  - [Docker Container Won't Start](#docker-container-wont-start)
  - [Permission Denied Errors](#permission-denied-errors)
- [GEM5 Issues](#gem5-issues)
  - [GEM5 Build Failures](#gem5-build-failures)
  - [Simulation Failures](#simulation-failures)
  - [Python Import Errors](#python-import-errors)
- [Benchmark Compilation Issues](#benchmark-compilation-issues)
  - [RISC-V Toolchain Not Found](#risc-v-toolchain-not-found)
  - [Compilation Errors](#compilation-errors)
- [DRAMSim3 Issues](#dramsim3-issues)
  - [Configuration File Not Found](#configuration-file-not-found)
  - [Memory Model Errors](#memory-model-errors)
- [Performance Issues](#performance-issues)
  - [Slow Simulations](#slow-simulations)
  - [Out of Memory](#out-of-memory)
- [Results and Analysis Issues](#results-and-analysis-issues)
  - [Missing Stats Files](#missing-stats-files)
  - [Analysis Script Errors](#analysis-script-errors)

---

## Docker Issues

### Docker Build Failures

#### Problem: Docker build fails with "no space left on device"

**Symptoms:**
```
ERROR: failed to solve: write /var/lib/docker/tmp/...: no space left on device
```

**Solution:**
1. Check available disk space:
   ```bash
   df -h
   ```

2. Clean up Docker resources:
   ```bash
   ./run_experiment.sh clean
   docker system prune -a --volumes
   ```

3. Remove unused Docker images:
   ```bash
   docker image prune -a
   ```

4. If necessary, increase Docker disk allocation in Docker Desktop settings.

---

#### Problem: GEM5 compilation fails during Docker build

**Symptoms:**
```
ERROR: scons build/RISCV/gem5.opt failed
```

**Solution:**
1. Check if you have enough RAM (minimum 8GB, 16GB recommended):
   ```bash
   free -h
   ```

2. Reduce parallel build jobs in Dockerfile:
   ```dockerfile
   # Change from:
   RUN scons build/RISCV/gem5.opt -j$(nproc)

   # To:
   RUN scons build/RISCV/gem5.opt -j4
   ```

3. Rebuild with more memory allocated to Docker:
   - Docker Desktop: Settings → Resources → Memory (increase to 8GB+)

4. Try building with verbose output:
   ```bash
   docker-compose build --no-cache --progress=plain
   ```

---

#### Problem: Package installation fails during build

**Symptoms:**
```
E: Unable to locate package gcc-riscv64-linux-gnu
```

**Solution:**
1. Update package lists:
   ```dockerfile
   RUN apt-get update && apt-get upgrade -y
   ```

2. For Ubuntu < 20.04, install from source:
   ```dockerfile
   RUN git clone https://github.com/riscv/riscv-gnu-toolchain
   RUN cd riscv-gnu-toolchain && ./configure --prefix=/opt/riscv && make
   ```

3. Verify Ubuntu version in Dockerfile is 22.04 or newer.

---

### Docker Container Won't Start

#### Problem: Container exits immediately after starting

**Symptoms:**
```bash
./run_experiment.sh shell
# Container exits with code 137 or 139
```

**Solution:**
1. Check Docker logs:
   ```bash
   docker-compose logs cad-experiment
   ```

2. Increase memory limit in `docker-compose.yml`:
   ```yaml
   services:
     cad-experiment:
       mem_limit: 16g
       memswap_limit: 16g
   ```

3. Try running with more resources:
   ```bash
   docker run --memory=16g --cpus=4 -it <image-name> /bin/bash
   ```

---

### Permission Denied Errors

#### Problem: Cannot write to directories inside container

**Symptoms:**
```
Permission denied: '/workspace/results/ddr4/'
```

**Solution:**
1. Check if running as correct user:
   ```bash
   docker-compose run --rm cad-experiment whoami
   # Should output: researcher
   ```

2. Fix permissions on host:
   ```bash
   sudo chown -R $USER:$USER results/ logs/ benchmarks/
   ```

3. Or run as root (not recommended):
   ```bash
   docker-compose run --rm --user root cad-experiment /bin/bash
   ```

---

## GEM5 Issues

### GEM5 Build Failures

#### Problem: GEM5 binary not found

**Symptoms:**
```
/opt/gem5/build/RISCV/gem5.opt: No such file or directory
```

**Solution:**
1. Verify GEM5 is built in the container:
   ```bash
   ./run_experiment.sh shell
   ls -la /opt/gem5/build/RISCV/
   ```

2. If missing, rebuild Docker image:
   ```bash
   ./run_experiment.sh clean
   ./run_experiment.sh build
   ```

3. Manually build GEM5 inside container:
   ```bash
   ./run_experiment.sh shell
   cd /opt/gem5
   scons build/RISCV/gem5.opt -j$(nproc)
   ```

---

### Simulation Failures

#### Problem: Simulation exits with "syscall emulation not supported"

**Symptoms:**
```
fatal: syscall ... is not implemented in syscall emulation mode
```

**Solution:**
1. This is expected for some syscalls. The benchmark should still run.

2. If benchmark doesn't complete, try SE mode with full system calls enabled:
   ```python
   # In config file
   system.mem_mode = "timing"
   system.workload = SEWorkload.init_compatible(binary_path)
   ```

3. Check if binary is properly compiled for RISC-V:
   ```bash
   file benchmarks/build/tinyml.elf
   # Should show: ELF 64-bit LSB executable, UCB RISC-V
   ```

---

#### Problem: Simulation hangs or runs forever

**Symptoms:**
- GEM5 runs for hours without completing
- No output in logs

**Solution:**
1. Add max tick limit:
   ```bash
   /opt/gem5/build/RISCV/gem5.opt \
       --outdir=results/test \
       configs/ddr4_config.py \
       --max-ticks 1000000000 \
       benchmarks/build/tinyml.elf
   ```

2. Check if benchmark has infinite loop:
   ```bash
   # Run natively to verify
   cd benchmarks
   make clean
   make tinyml
   ./build/tinyml.elf  # Should complete quickly
   ```

3. Monitor simulation progress:
   ```bash
   tail -f results/ddr4/simout
   ```

---

### Python Import Errors

#### Problem: "No module named 'riscv_cpu'"

**Symptoms:**
```
ImportError: No module named 'riscv_cpu'
```

**Solution:**
1. Verify configs directory is in the correct location:
   ```bash
   ls -la /workspace/configs/riscv_cpu.py
   ```

2. The config files should now include sys.path fix (already implemented in this project):
   ```python
   CONFIGS_DIR = Path(__file__).resolve().parent
   sys.path.insert(0, str(CONFIGS_DIR))
   ```

3. Run GEM5 from project root:
   ```bash
   cd /workspace
   /opt/gem5/build/RISCV/gem5.opt configs/ddr4_config.py benchmarks/build/tinyml.elf
   ```

---

#### Problem: "No module named 'm5'"

**Symptoms:**
```
ImportError: No module named 'm5'
```

**Solution:**
This should only happen when GEM5 is running the config. This is not a problem - GEM5 provides the m5 module at runtime.

If you're trying to run the config directly with Python:
```bash
# DON'T do this:
python3 configs/ddr4_config.py

# DO this instead:
/opt/gem5/build/RISCV/gem5.opt configs/ddr4_config.py benchmarks/build/tinyml.elf
```

---

## Benchmark Compilation Issues

### RISC-V Toolchain Not Found

#### Problem: "riscv64-linux-gnu-gcc: command not found"

**Symptoms:**
```
/bin/sh: 1: riscv64-linux-gnu-gcc: not found
make: *** [build/tinyml.elf] Error 127
```

**Solution:**
1. Install RISC-V toolchain in the container (should be automatic with updated Dockerfile):
   ```bash
   apt-get update
   apt-get install -y gcc-riscv64-linux-gnu g++-riscv64-linux-gnu
   ```

2. Verify installation:
   ```bash
   which riscv64-linux-gnu-gcc
   riscv64-linux-gnu-gcc --version
   ```

3. Set environment variable if needed:
   ```bash
   export CROSS_COMPILE=riscv64-linux-gnu-
   ```

---

### Compilation Errors

#### Problem: "undefined reference to 'expf'" or math library errors

**Symptoms:**
```
undefined reference to `expf'
undefined reference to `fabsf'
```

**Solution:**
1. Add `-lm` flag to link math library. This is already fixed in the Makefile:
   ```makefile
   $(tinyml_BIN): $(tinyml_SRC) | $(OUT_DIR)
   	$(CC) $(CFLAGS) $(ARCH_FLAGS) -lm -o $@ $< $(LDFLAGS) $(LINK_FLAGS)
   ```

2. Verify the fix worked:
   ```bash
   cd /workspace/benchmarks
   CROSS_COMPILE=riscv64-linux-gnu- make tinyml
   ```

---

#### Problem: "cannot find -lstdc++"

**Symptoms:**
```
cannot find -lstdc++
```

**Solution:**
1. Install C++ cross-compiler (already in updated Dockerfile):
   ```bash
   apt-get install -y g++-riscv64-linux-gnu
   ```

2. Or compile as C instead of C++ if not needed:
   ```bash
   # Use .c extension, not .cpp
   mv benchmark.cpp benchmark.c
   ```

---

## DRAMSim3 Issues

### Configuration File Not Found

#### Problem: DRAMSim3 can't find INI files

**Symptoms:**
```
fatal: Could not open device config file: /opt/dramsim3/configs/DDR4_8Gb_x8_3200.ini
```

**Solution:**
1. Check if DRAMSim3 configs exist:
   ```bash
   ./run_experiment.sh shell
   ls -la /opt/dramsim3/configs/
   ```

2. If missing, DRAMSim3 wasn't built properly. Rebuild Docker:
   ```bash
   ./run_experiment.sh clean
   ./run_experiment.sh build
   ```

3. Manually clone and build DRAMSim3:
   ```bash
   cd /opt
   git clone https://github.com/umd-memsys/DRAMSim3.git dramsim3
   cd dramsim3
   make
   ```

4. Override config path:
   ```bash
   export DDR4_DEVICE_CONFIG=/path/to/DDR4_config.ini
   ```

---

### Memory Model Errors

#### Problem: "Invalid memory range" or "range exceeds capacity"

**Symptoms:**
```
fatal: Memory range exceeds capacity
```

**Solution:**
1. Reduce memory size in config:
   ```bash
   /opt/gem5/build/RISCV/gem5.opt configs/ddr4_config.py \
       --mem-size 2GB \
       benchmarks/build/tinyml.elf
   ```

2. Check DRAMSim3 system config:
   ```ini
   # In system.ini
   num_channels = 2
   num_ranks = 2
   # Adjust to match desired memory size
   ```

---

## Performance Issues

### Slow Simulations

#### Problem: Simulations take too long (hours per benchmark)

**Solution:**
1. Reduce benchmark size:
   ```c
   // In tinyml.c or conv2d.c
   #define INFERENCE_LOOP_COUNT 50  // Reduce from 250
   ```

2. Use fast-forward mode:
   ```python
   # In config file
   m5.simulate(1000000)  # Fast-forward 1M ticks
   m5.stats.reset()      # Reset stats
   m5.simulate()         # Run measurement
   ```

3. Use SimpleCPU for initial testing:
   ```python
   from m5.objects import AtomicSimpleCPU
   system.cpu = AtomicSimpleCPU()  # Much faster
   ```

4. Reduce cache sizes for faster simulation:
   ```python
   system = create_riscv_system(
       ...,
       l1i_size="16kB",  # Smaller
       l1d_size="16kB",
       l2_size="256kB"
   )
   ```

---

### Out of Memory

#### Problem: Docker container or host runs out of memory

**Symptoms:**
```
Killed
# Or
GEM5 process killed (exit code 137)
```

**Solution:**
1. Increase Docker memory limit:
   ```yaml
   # In docker-compose.yml
   services:
     cad-experiment:
       mem_limit: 16g
   ```

2. Reduce parallel experiments:
   ```bash
   # Run one memory type at a time instead of all
   ./run_experiment.sh shell
   python3 scripts/run_single_experiment.py --memory-type ddr4 --benchmark tinyml ...
   ```

3. Monitor memory usage:
   ```bash
   docker stats cad-experiment
   ```

4. Close other applications and free up RAM.

---

## Results and Analysis Issues

### Missing Stats Files

#### Problem: "stats.txt not found" when analyzing results

**Symptoms:**
```
Warning: Stats file results/ddr4/stats.txt not found
```

**Solution:**
1. Check if simulation completed successfully:
   ```bash
   ls -la results/ddr4/
   cat results/ddr4/simout
   ```

2. Verify output directory in simulation command:
   ```bash
   /opt/gem5/build/RISCV/gem5.opt \
       --outdir=results/ddr4 \  # Make sure this matches
       configs/ddr4_config.py \
       benchmarks/build/tinyml.elf
   ```

3. Simulation may have failed - check logs:
   ```bash
   cat results/ddr4/simerr
   ```

---

### Analysis Script Errors

#### Problem: "No data to analyze" or empty plots

**Symptoms:**
```
Error: No experiment data found in results/
```

**Solution:**
1. Check if experiments ran successfully:
   ```bash
   find results/ -name "*.json" -type f
   ```

2. Verify JSON output format:
   ```bash
   cat results/ddr4/tinyml_ddr4.json | python3 -m json.tool
   ```

3. Re-run experiments if data is missing:
   ```bash
   ./run_experiment.sh run
   ```

4. Check Python dependencies:
   ```bash
   pip3 install pandas matplotlib numpy seaborn scipy
   ```

---

## Getting More Help

### Enable Debug Output

1. **GEM5 Debug Flags:**
   ```bash
   /opt/gem5/build/RISCV/gem5.opt \
       --debug-flags=Exec,Cache \
       --debug-file=debug.txt \
       configs/ddr4_config.py \
       benchmarks/build/tinyml.elf
   ```

2. **DRAMSim3 Debug:**
   ```ini
   # In DRAMSim3 system.ini
   print_level = 3  # Maximum verbosity
   ```

3. **Script Verbose Mode:**
   ```bash
   bash -x ./run_experiment.sh run
   ```

### Collect Diagnostic Information

```bash
# System info
uname -a
docker --version
docker-compose --version

# GEM5 info
./run_experiment.sh shell
/opt/gem5/build/RISCV/gem5.opt --version

# Toolchain info
riscv64-linux-gnu-gcc --version

# Disk space
df -h

# Memory
free -h
```

### Report Issues

When reporting issues, include:
1. Error messages (full output)
2. Command that caused the error
3. System information (from above)
4. Relevant log files
5. Steps to reproduce

---

## Common Quick Fixes

```bash
# Restart Docker daemon
sudo systemctl restart docker

# Rebuild everything from scratch
./run_experiment.sh clean
docker system prune -a --volumes
./run_experiment.sh build
./run_experiment.sh compile
./run_experiment.sh run

# Fix permissions
sudo chown -R $USER:$USER .

# Clear build artifacts
rm -rf benchmarks/build/
cd benchmarks && make clean

# Reset results
rm -rf results/*
mkdir -p results/{ddr4,ddr5,hbm2}/
```

---

## See Also

- [API Documentation](API.md) - Detailed API reference
- [Performance Tuning Guide](PERFORMANCE_TUNING.md) - Optimization tips
- [README.md](../README.md) - Project overview
