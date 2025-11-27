# RAM Configuration Reference

This document details all RAM configurations used in the CAD Memory Technology Study project.

## Configuration File Locations

### DDR5 (Custom Project Configs)
| Configuration | Path |
|---------------|------|
| DDR5-4800 | `configs/dramsim3/ddr5/DDR5_16Gb_x8_4800.ini` |
| DDR5-5600 | `configs/dramsim3/ddr5/DDR5_16Gb_x8_5600.ini` |
| DDR5-6400 | `configs/dramsim3/ddr5/DDR5_16Gb_x8_6400.ini` |

### DDR4 (DRAMSim3 Bundled)
| Configuration | Path |
|---------------|------|
| DDR4-2400 (8Gb x8) | `dramsim3/configs/DDR4_8Gb_x8_2400.ini` |
| DDR4-2666 (8Gb x8) | `dramsim3/configs/DDR4_8Gb_x8_2666.ini` |
| DDR4-3200 (8Gb x8) | `dramsim3/configs/DDR4_8Gb_x8_3200.ini` |

### HBM2 (DRAMSim3 Bundled)
| Configuration | Path |
|---------------|------|
| HBM2 4Gb x128 | `dramsim3/configs/HBM2_4Gb_x128.ini` |
| HBM2 8Gb x128 | `dramsim3/configs/HBM2_8Gb_x128.ini` |

### GEM5 Python Configs (Using DRAMSim3)
| Memory Type | Path | DRAMSim3 Config Used | Default Speed |
|-------------|------|----------------------|---------------|
| DDR4 | `configs/ddr4_config.py` | `DDR4_8Gb_x8_*.ini` | DDR4-3200 |
| DDR5 | `configs/ddr5_config.py` | `DDR5_16Gb_x8_*.ini` | DDR5-6400 |
| HBM2 | `configs/hbm2_config.py` | `HBM2_*Gb_x128.ini` | HBM2-8Gb |

---

## DDR5 Configurations

All DDR5 configs are 16Gb x8 devices with JEDEC JESD79-5A compliant timings.

### Common Parameters (All DDR5 Variants)

| Parameter | Value |
|-----------|-------|
| DRAM Type | DDR5 |
| Density | 16 Gb |
| Device Width | x8 |
| Subchannels | 2 (32-bit each) |
| Channel Width | 64-bit |
| Ranks | 1 |
| Devices per Rank | 8 |
| Bank Groups | 8 |
| Banks per Group | 4 |
| Total Banks | 32 |
| Rows | 65,536 |
| Columns | 256 |
| Burst Length | 16 |
| Scheduler | FR-FCFS |
| Queue Structure | PER_BANK |
| Page Policy | OPEN_PAGE |
| Command Queue Size | 64 |
| Read/Write Queue Size | 64 |
| VDD / VDDQ | 1.10V |
| VPP | 1.80V |

### DDR5-4800

**File:** `configs/dramsim3/ddr5/DDR5_16Gb_x8_4800.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Data Rate | 4800 MT/s | - |
| Memory Frequency | 2400 MHz | - |
| Clock Period (tCK) | 417 ps | 0.417 ns |
| CAS Latency (tCL) | 40 cycles | 16.7 ns |
| CAS Write Latency (tCWL) | 32 cycles | 13.3 ns |
| RAS to CAS Delay (tRCD) | 40 cycles | 16.7 ns |
| Row Precharge (tRP) | 40 cycles | 16.7 ns |
| Row Active Time (tRAS) | 77 cycles | 32.1 ns |
| Row Cycle Time (tRC) | 117 cycles | 48.8 ns |
| Refresh Cycle (tRFC) | 560 cycles | 233.5 ns |
| Refresh Interval (tREFI) | 18720 cycles | 7.8 µs |
| Four Activate Window (tFAW) | 32 cycles | 13.3 ns |
| Max Outstanding Requests | 128 | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 118 |
| IDD2N (Idle) | 70 |
| IDD4R (Read) | 260 |
| IDD4W (Write) | 248 |
| IDD5 (Refresh) | 330 |

---

### DDR5-5600

**File:** `configs/dramsim3/ddr5/DDR5_16Gb_x8_5600.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Data Rate | 5600 MT/s | - |
| Memory Frequency | 2800 MHz | - |
| Clock Period (tCK) | 357 ps | 0.357 ns |
| CAS Latency (tCL) | 46 cycles | 16.4 ns |
| CAS Write Latency (tCWL) | 34 cycles | 12.1 ns |
| RAS to CAS Delay (tRCD) | 45 cycles | 16.1 ns |
| Row Precharge (tRP) | 45 cycles | 16.1 ns |
| Row Active Time (tRAS) | 88 cycles | 31.4 ns |
| Row Cycle Time (tRC) | 133 cycles | 47.5 ns |
| Refresh Cycle (tRFC) | 600 cycles | 214.2 ns |
| Refresh Interval (tREFI) | 21840 cycles | 7.8 µs |
| Four Activate Window (tFAW) | 34 cycles | 12.1 ns |
| Max Outstanding Requests | 160 | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 124 |
| IDD2N (Idle) | 74 |
| IDD4R (Read) | 272 |
| IDD4W (Write) | 262 |
| IDD5 (Refresh) | 344 |

---

### DDR5-6400

**File:** `configs/dramsim3/ddr5/DDR5_16Gb_x8_6400.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Data Rate | 6400 MT/s | - |
| Memory Frequency | 3200 MHz | - |
| Clock Period (tCK) | 312 ps | 0.312 ns |
| CAS Latency (tCL) | 52 cycles | 16.2 ns |
| CAS Write Latency (tCWL) | 36 cycles | 11.2 ns |
| RAS to CAS Delay (tRCD) | 50 cycles | 15.6 ns |
| Row Precharge (tRP) | 50 cycles | 15.6 ns |
| Row Active Time (tRAS) | 96 cycles | 30.0 ns |
| Row Cycle Time (tRC) | 146 cycles | 45.6 ns |
| Refresh Cycle (tRFC) | 640 cycles | 199.7 ns |
| Refresh Interval (tREFI) | 25000 cycles | 7.8 µs |
| Four Activate Window (tFAW) | 36 cycles | 11.2 ns |
| Max Outstanding Requests | 192 | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 130 |
| IDD2N (Idle) | 78 |
| IDD4R (Read) | 286 |
| IDD4W (Write) | 276 |
| IDD5 (Refresh) | 360 |

---

## DDR4 Configurations

All DDR4 configs are 8Gb x8 devices from DRAMSim3's bundled configurations.

### Common Parameters (All DDR4 Variants)

| Parameter | Value |
|-----------|-------|
| Protocol | DDR4 |
| Density | 8 Gb |
| Device Width | x8 |
| Bank Groups | 4 |
| Banks per Group | 4 |
| Total Banks | 16 |
| Rows | 65,536 |
| Columns | 1,024 |
| Burst Length | 8 |
| Bus Width | 64-bit |
| Channels | 1 |
| Channel Size | 16 GB |
| Address Mapping | rochrababgco |
| Queue Structure | PER_BANK |
| Row Buffer Policy | OPEN_PAGE |
| Refresh Policy | RANK_LEVEL_STAGGERED |
| Command Queue Size | 8 |
| Transaction Queue Size | 32 |
| VDD | 1.2V |

---

### DDR4-2400

**File:** `dramsim3/configs/DDR4_8Gb_x8_2400.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Data Rate | 2400 MT/s | - |
| Clock Period (tCK) | 0.83 ns | 0.83 ns |
| CAS Latency (CL) | 17 cycles | 14.1 ns |
| CAS Write Latency (CWL) | 12 cycles | 10.0 ns |
| RAS to CAS Delay (tRCD) | 17 cycles | 14.1 ns |
| Row Precharge (tRP) | 17 cycles | 14.1 ns |
| Row Active Time (tRAS) | 39 cycles | 32.4 ns |
| Refresh Cycle (tRFC) | 420 cycles | 348.6 ns |
| Refresh Interval (tREFI) | 9360 cycles | 7.8 µs |
| Four Activate Window (tFAW) | 26 cycles | 21.6 ns |
| tRRD_S / tRRD_L | 4 / 6 cycles | - |
| tCCD_S / tCCD_L | 4 / 6 cycles | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 48 |
| IDD2N (Idle) | 34 |
| IDD4R (Read) | 135 |
| IDD4W (Write) | 123 |
| IDD5AB (Refresh) | 250 |

---

### DDR4-2666

**File:** `dramsim3/configs/DDR4_8Gb_x8_2666.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Data Rate | 2666 MT/s | - |
| Clock Period (tCK) | 0.75 ns | 0.75 ns |
| CAS Latency (CL) | 19 cycles | 14.3 ns |
| CAS Write Latency (CWL) | 14 cycles | 10.5 ns |
| RAS to CAS Delay (tRCD) | 19 cycles | 14.3 ns |
| Row Precharge (tRP) | 19 cycles | 14.3 ns |
| Row Active Time (tRAS) | 43 cycles | 32.3 ns |
| Refresh Cycle (tRFC) | 467 cycles | 350.3 ns |
| Refresh Interval (tREFI) | 10398 cycles | 7.8 µs |
| Four Activate Window (tFAW) | 28 cycles | 21.0 ns |
| tRRD_S / tRRD_L | 4 / 7 cycles | - |
| tCCD_S / tCCD_L | 4 / 7 cycles | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 51 |
| IDD2N (Idle) | 35 |
| IDD4R (Read) | 146 |
| IDD4W (Write) | 132 |
| IDD5AB (Refresh) | 250 |

---

### DDR4-3200

**File:** `dramsim3/configs/DDR4_8Gb_x8_3200.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Data Rate | 3200 MT/s | - |
| Clock Period (tCK) | 0.63 ns | 0.63 ns |
| CAS Latency (CL) | 22 cycles | 13.9 ns |
| CAS Write Latency (CWL) | 16 cycles | 10.1 ns |
| RAS to CAS Delay (tRCD) | 22 cycles | 13.9 ns |
| Row Precharge (tRP) | 22 cycles | 13.9 ns |
| Row Active Time (tRAS) | 52 cycles | 32.8 ns |
| Refresh Cycle (tRFC) | 560 cycles | 352.8 ns |
| Refresh Interval (tREFI) | 12480 cycles | 7.9 µs |
| Four Activate Window (tFAW) | 34 cycles | 21.4 ns |
| tRRD_S / tRRD_L | 4 / 8 cycles | - |
| tCCD_S / tCCD_L | 4 / 8 cycles | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 57 |
| IDD2N (Idle) | 37 |
| IDD4R (Read) | 168 |
| IDD4W (Write) | 150 |
| IDD5AB (Refresh) | 250 |

---

## HBM2 Configurations

HBM2 (High Bandwidth Memory 2) uses 3D-stacked DRAM dies with through-silicon vias (TSVs).

### Common Parameters (All HBM2 Variants)

| Parameter | Value |
|-----------|-------|
| Protocol | HBM |
| Device Width | 128-bit |
| Bank Groups | 4 |
| Banks per Group | 4 |
| Total Banks | 16 (per channel) |
| Columns | 64 |
| Burst Length | 4 |
| Bus Width | 128-bit per channel |
| Channels | 8 |
| Stacked Dies | 4 |
| Address Mapping | rorabgbachco |
| Queue Structure | PER_BANK |
| Row Buffer Policy | OPEN_PAGE |
| Command Queue Size | 8 |
| Transaction Queue Size | 32 |
| VDD | 1.2V |
| Clock Frequency | 1000 MHz (1 ns tCK) |

---

### HBM2 4Gb x128

**File:** `dramsim3/configs/HBM2_4Gb_x128.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Density | 4 Gb per die | - |
| Total Capacity | 4 GB (8 channels × 512 MB) | - |
| Rows | 16,384 | - |
| Clock Period (tCK) | 1 ns | 1 ns |
| CAS Latency (CL) | 14 cycles | 14 ns |
| CAS Write Latency (CWL) | 4 cycles | 4 ns |
| RAS to CAS Read (tRCDRD) | 14 cycles | 14 ns |
| RAS to CAS Write (tRCDWR) | 14 cycles | 14 ns |
| Row Precharge (tRP) | 14 cycles | 14 ns |
| Row Active Time (tRAS) | 34 cycles | 34 ns |
| Refresh Cycle (tRFC) | 260 cycles | 260 ns |
| Refresh Interval (tREFI) | 3900 cycles | 3.9 µs |
| Per-Bank Refresh (tREFIb) | 128 cycles | 128 ns |
| Four Activate Window (tFAW) | 30 cycles | 30 ns |
| tRRD_S / tRRD_L | 4 / 6 cycles | - |
| tCCD_S / tCCD_L | 1 / 2 cycles | - |
| Channel Size | 512 MB | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 65 |
| IDD2N (Idle) | 40 |
| IDD4R (Read) | 390 |
| IDD4W (Write) | 500 |
| IDD5AB (Refresh) | 250 |

---

### HBM2 8Gb x128

**File:** `dramsim3/configs/HBM2_8Gb_x128.ini`

| Parameter | Value | Absolute Time |
|-----------|-------|---------------|
| Density | 8 Gb per die | - |
| Total Capacity | 8 GB (8 channels × 1 GB) | - |
| Rows | 32,768 | - |
| Clock Period (tCK) | 1 ns | 1 ns |
| CAS Latency (CL) | 14 cycles | 14 ns |
| CAS Write Latency (CWL) | 4 cycles | 4 ns |
| RAS to CAS Read (tRCDRD) | 14 cycles | 14 ns |
| RAS to CAS Write (tRCDWR) | 14 cycles | 14 ns |
| Row Precharge (tRP) | 14 cycles | 14 ns |
| Row Active Time (tRAS) | 34 cycles | 34 ns |
| Refresh Cycle (tRFC) | 260 cycles | 260 ns |
| Refresh Interval (tREFI) | 3900 cycles | 3.9 µs |
| Per-Bank Refresh (tREFIb) | 128 cycles | 128 ns |
| Four Activate Window (tFAW) | 30 cycles | 30 ns |
| tRRD_S / tRRD_L | 4 / 6 cycles | - |
| tCCD_S / tCCD_L | 1 / 2 cycles | - |
| Channel Size | 1 GB | - |

**Power (IDD in mA):**
| Current | Value |
|---------|-------|
| IDD0 (Active) | 65 |
| IDD2N (Idle) | 40 |
| IDD4R (Read) | 390 |
| IDD4W (Write) | 500 |
| IDD5AB (Refresh) | 250 |

---

## Comparison Summary

### Bandwidth Comparison

| Memory Type | Data Rate | Bus Width | Channels | Peak Bandwidth |
|-------------|-----------|-----------|----------|----------------|
| DDR4-2400 | 2400 MT/s | 64-bit | 1 | 19.2 GB/s |
| DDR4-2666 | 2666 MT/s | 64-bit | 1 | 21.3 GB/s |
| DDR4-3200 | 3200 MT/s | 64-bit | 1 | 25.6 GB/s |
| DDR5-4800 | 4800 MT/s | 64-bit | 1 | 38.4 GB/s |
| DDR5-5600 | 5600 MT/s | 64-bit | 1 | 44.8 GB/s |
| DDR5-6400 | 6400 MT/s | 64-bit | 1 | 51.2 GB/s |
| HBM2 | 2000 MT/s | 1024-bit | 8 | 256 GB/s |

### Latency Comparison (Absolute Time)

| Memory Type | CAS Latency | tRCD | tRP | tRAS |
|-------------|-------------|------|-----|------|
| DDR4-2400 | 14.1 ns | 14.1 ns | 14.1 ns | 32.4 ns |
| DDR4-2666 | 14.3 ns | 14.3 ns | 14.3 ns | 32.3 ns |
| DDR4-3200 | 13.9 ns | 13.9 ns | 13.9 ns | 32.8 ns |
| DDR5-4800 | 16.7 ns | 16.7 ns | 16.7 ns | 32.1 ns |
| DDR5-5600 | 16.4 ns | 16.1 ns | 16.1 ns | 31.4 ns |
| DDR5-6400 | 16.2 ns | 15.6 ns | 15.6 ns | 30.0 ns |
| HBM2 | 14.0 ns | 14.0 ns | 14.0 ns | 34.0 ns |

### Power Comparison (Active Read Current)

| Memory Type | VDD | IDD4R (Read) |
|-------------|-----|--------------|
| DDR4-2400 | 1.2V | 135 mA |
| DDR4-2666 | 1.2V | 146 mA |
| DDR4-3200 | 1.2V | 168 mA |
| DDR5-4800 | 1.1V | 260 mA |
| DDR5-5600 | 1.1V | 272 mA |
| DDR5-6400 | 1.1V | 286 mA |
| HBM2 | 1.2V | 390 mA |

---

## Usage

All experiment configurations now use **DRAMSim3** for cycle-accurate memory simulation.

### Running Experiments with DRAMSim3

```bash
# DDR4 with default speed (DDR4-3200)
gem5.opt configs/ddr4_config.py <binary>

# DDR4 with specific speed grade
gem5.opt configs/ddr4_config.py <binary> --ddr4-speed 2400
gem5.opt configs/ddr4_config.py <binary> --ddr4-speed 2666
gem5.opt configs/ddr4_config.py <binary> --ddr4-speed 3200

# DDR5 with default speed (DDR5-6400)
gem5.opt configs/ddr5_config.py <binary>

# DDR5 with specific speed grade
gem5.opt configs/ddr5_config.py <binary> --ddr5-speed 4800
gem5.opt configs/ddr5_config.py <binary> --ddr5-speed 5600
gem5.opt configs/ddr5_config.py <binary> --ddr5-speed 6400

# HBM2 with default density (8Gb)
gem5.opt configs/hbm2_config.py <binary>

# HBM2 with specific density
gem5.opt configs/hbm2_config.py <binary> --hbm2-density 4Gb
gem5.opt configs/hbm2_config.py <binary> --hbm2-density 8Gb
```

### DRAMSim3 Output

Each configuration outputs DRAMSim3 statistics to a separate directory:
- DDR4: `m5out/dramsim3_ddr4/`
- DDR5: `m5out/dramsim3_ddr5/`
- HBM2: `m5out/dramsim3_hbm2/`

You can override the output directory with `--dramsim3-output <path>`.

### Available Command-Line Options

| Config | Option | Choices | Default |
|--------|--------|---------|---------|
| `ddr4_config.py` | `--ddr4-speed` | 2400, 2666, 3200 | 3200 |
| `ddr5_config.py` | `--ddr5-speed` | 4800, 5600, 6400 | 6400 |
| `hbm2_config.py` | `--hbm2-density` | 4Gb, 8Gb | 8Gb |

All configs also support:
- `--cpu-clock`: CPU clock frequency (default: 2GHz)
- `--mem-size`: Total memory size (default: 4GB)
- `--dramsim3-output`: Custom output directory for DRAMSim3 stats
- `--max-ticks`: Maximum simulation ticks
