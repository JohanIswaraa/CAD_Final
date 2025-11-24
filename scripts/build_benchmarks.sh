#!/bin/bash
# Build script for RISC-V benchmarks
# This script compiles benchmarks for RISC-V architecture using cross-compilation

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Get the directory of this script
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
BENCHMARK_DIR="$PROJECT_ROOT/benchmarks"

# Check if RISC-V toolchain is available
if command -v riscv64-linux-gnu-gcc &> /dev/null; then
    CROSS_COMPILE="riscv64-linux-gnu-"
    print_status "Using RISC-V toolchain: ${CROSS_COMPILE}gcc"
elif command -v riscv64-unknown-elf-gcc &> /dev/null; then
    CROSS_COMPILE="riscv64-unknown-elf-"
    print_status "Using RISC-V toolchain: ${CROSS_COMPILE}gcc"
else
    print_error "RISC-V toolchain not found. Please install riscv64-linux-gnu-gcc or riscv64-unknown-elf-gcc"
    exit 1
fi

# Build benchmarks
print_status "Building benchmarks..."
cd "$BENCHMARK_DIR"

# Clean previous builds
print_status "Cleaning previous builds..."
make clean

# Build all benchmarks
print_status "Compiling benchmarks for RISC-V..."
CROSS_COMPILE="$CROSS_COMPILE" make all

# Verify builds
print_status "Verifying built binaries..."
if [ -f "build/tinyml.elf" ]; then
    print_success "tinyml.elf built successfully"
    file build/tinyml.elf
else
    print_error "Failed to build tinyml.elf"
    exit 1
fi

if [ -f "build/conv2d.elf" ]; then
    print_success "conv2d.elf built successfully"
    file build/conv2d.elf
else
    print_error "Failed to build conv2d.elf"
    exit 1
fi

print_success "All benchmarks built successfully!"
