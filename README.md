# ising2d-metropolis

A minimal Python implementation of the 2D Ising model simulation using the Metropolis Monte Carlo algorithm.

## Overview

This project implements a Monte Carlo simulation of the 2D Ising model on a square lattice with periodic boundary conditions. The implementation demonstrates the ferromagnetic phase transition near the critical temperature (T_c ≈ 2.269).

### The Ising Model

The 2D Ising model describes a system of spins on a square lattice where each spin can be either +1 (up) or -1 (down). The energy of the system is determined by the interaction between nearest-neighbor spins:

```
H = -J Σ s_i s_j
```

where J = 1 (ferromagnetic coupling) and the sum runs over all nearest-neighbor pairs.

### Metropolis Algorithm

The Metropolis algorithm is a Markov Chain Monte Carlo method that:

1. Randomly selects a lattice site
2. Proposes flipping the spin
3. Computes the energy change ΔE
4. Accepts the flip with probability:
   - 1 if ΔE ≤ 0
   - exp(-ΔE/T) if ΔE > 0

This process equilibrates the system to the canonical ensemble at temperature T.

## Installation

### Prerequisites

- Python 3.8 or higher
- pip

### Quick Setup

There are two ways to use this project:

#### Option 1: Install the Package (Recommended)

```bash
cd ising2d-metropolis
pip install -e .
```

This installs the package in "editable" mode, making the `ising2d` command available globally.

#### Option 2: Run Without Installation

If you prefer not to install, you can run directly:

```bash
cd ising2d-metropolis
pip install -r requirements.txt
python -m ising2d.cli
```

The tests will also work without installation thanks to the `conftest.py` file.

## Usage

### Basic Usage

Run the simulation with default parameters:

```bash
python -m ising2d.cli
```

Or if installed:

```bash
ising2d
```

### Command-Line Options

```bash
ising2d --L 32 --seed 42 --output results.csv
```

Available options:

- `--L`: Lattice size (default: 32)
- `--seed`: Random seed for reproducibility (default: None)
- `--output`: Output CSV filename (default: results.csv)
- `--n-thermalization`: Number of thermalization sweeps (default: 500)
- `--n-measurement`: Number of measurement sweeps (default: 1000)
- `--T-min`: Minimum temperature (default: 1.5)
- `--T-max`: Maximum temperature (default: 3.5)
- `--n-T`: Number of temperature points (default: 20)

### Example

```bash
# Run with custom lattice size and seed
ising2d --L 64 --seed 12345 --output my_results.csv

# Run with more measurement sweeps for better statistics
ising2d --n-measurement 2000 --output detailed_results.csv
```

## Output

The simulation produces three outputs:

1. **CSV file** (`results.csv`): Contains temperature, mean magnetization, and mean energy per spin
2. **Lattice snapshot** (`lattice_snapshot.png`): Visualization of the spin configuration at T ≈ 2.2
3. **Magnetization plot** (`magnetization_plot.png`): Plot showing the phase transition

## Testing

Run the test suite:

```bash
# From the ising2d-metropolis directory
pytest tests/ -v
```

Or without pytest installed:

```bash
python tests/test_simulation.py
```

The tests work both with and without package installation thanks to automatic path setup.

The tests verify:
- Lattice initialization
- Energy computation for known configurations
- Energy change calculations
- Magnetization measurements
- Periodic boundary conditions
- Monte Carlo dynamics at low and high temperatures

## Performance

### Expected Runtime

On a typical laptop (2-core CPU, 8 GB RAM):
- **Default parameters** (L=32, 20 temperatures): ~2 minutes
- **Smaller lattice** (L=16): ~15-20 seconds
- **Larger lattice** (L=64): ~8-10 minutes

**Note on Python Performance**: Pure Python with NumPy is significantly slower than compiled languages (C++, Rust, Julia) for this type of iterative Monte Carlo simulation. The nested loops in the Metropolis algorithm are inherently loop-bound, and Python's interpreter overhead is substantial.

For production use, Python implementations would typically use:
- **Numba** JIT compilation (can achieve 10-50x speedup with `@njit` decorators)
- **Cython** for critical loops
- **C/C++ extensions** via pybind11 or ctypes

This implementation prioritizes clarity and uses only standard scientific Python libraries (NumPy, Matplotlib).

### Performance Characteristics

- Single-threaded implementation
- O(L²) per Monte Carlo sweep
- No external native dependencies beyond NumPy
- Primarily CPU-bound (random number generation and array operations)

## Project Structure

```
ising2d-metropolis/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── setup.py                     # Package installation script
├── ising2d/                     # Main package
│   ├── __init__.py             # Package initialization
│   ├── simulation.py           # Core Ising model implementation
│   └── cli.py                  # Command-line interface
└── tests/                       # Test suite
    └── test_simulation.py      # Unit tests
```

## Python Ecosystem Notes

### What Felt Easy

- **NumPy**: Excellent for array operations, makes lattice manipulation natural
- **Matplotlib**: Quick and easy plotting with good defaults
- **pytest**: Simple test framework, works out of the box
- **argparse**: Standard library CLI parsing is straightforward
- **Package structure**: Well-established conventions (setup.py, requirements.txt)
- **Development**: Fast iteration with interpreted language

### What Felt Awkward

- **Performance**: Pure Python loops are slow; relied heavily on NumPy for reasonable speed
  - Even with NumPy optimizations, the Monte Carlo loop is significantly slower than compiled languages
  - For serious performance, would need Numba JIT (@njit) or Cython - adds complexity
  - The 30-second performance target is challenging without JIT compilation
- **Type hints**: Optional but helpful; could have used more comprehensive typing
- **Packaging**: Modern Python has multiple ways to do things (setup.py vs pyproject.toml)
- **No built-in random state management**: Had to manage random seed manually across temperature sweeps
- **Global interpreter lock (GIL)**: Prevents true multi-threading for CPU-bound tasks (though this spec requires single-threaded)

### Tooling and Deployment

**Positives:**
- pip and virtual environments are mature and reliable
- pytest makes testing easy with minimal boilerplate
- Rich ecosystem of scientific computing libraries (NumPy, Matplotlib)
- Cross-platform compatibility is excellent

**Could be better:**
- Dependency management can be complex (requirements.txt vs Pipfile vs pyproject.toml)
- Performance tuning requires either dropping to NumPy or using Cython/Numba
- No built-in benchmarking tools (used print statements for timing)

## Physics Results

The simulation successfully reproduces the expected behavior of the 2D Ising model:

- **Low temperature** (T < 2.2): High magnetization, ordered (ferromagnetic) state
- **Critical point** (T ≈ 2.269): Rapid drop in magnetization, phase transition
- **High temperature** (T > 2.5): Low magnetization, disordered (paramagnetic) state

The theoretical critical temperature is T_c = 2/ln(1+√2) ≈ 2.269, which should be visible as a sharp drop in the magnetization plot.

## License

MIT License

## References

- Ising, E. (1925). "Beitrag zur Theorie des Ferromagnetismus"
- Metropolis, N., et al. (1953). "Equation of State Calculations by Fast Computing Machines"
- Newman, M.E.J., Barkema, G.T. (1999). "Monte Carlo Methods in Statistical Physics"
