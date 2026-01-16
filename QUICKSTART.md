# Quick Start Guide

## Step-by-Step Setup

### 1. Extract the Archive
```bash
unzip ising2d-metropolis.zip
# or
tar -xzf ising2d-metropolis.tar.gz
```

### 2. Navigate to Directory
```bash
cd ising2d-metropolis
```

### 3. Install (Choose One Option)

**Option A: Install the package** (makes `ising2d` command available everywhere)
```bash
pip install -e .
```

**Option B: Just install dependencies** (run via `python -m`)
```bash
pip install -r requirements.txt
```

### 4. Run Tests
```bash
pytest tests/ -v
```

Expected output: `9 passed`

### 5. Run Simulation

**If you installed the package (Option A):**
```bash
ising2d --seed 42
```

**If you only installed dependencies (Option B):**
```bash
python -m ising2d.cli --seed 42
```

### 6. Check Outputs
```bash
ls -lh *.csv *.png
```

You should see:
- `results.csv` - Data file
- `lattice_snapshot.png` - Spin configuration
- `magnetization_plot.png` - Phase transition plot

## Recommended First Run

Try a quick run with reduced parameters (~20 seconds):
```bash
ising2d --L 16 --n-thermalization 100 --n-measurement 200 --n-T 10 --seed 42
```

Or:
```bash
python -m ising2d.cli --L 16 --n-thermalization 100 --n-measurement 200 --n-T 10 --seed 42
```

## Files in This Project

```
ising2d-metropolis/
├── README.md              # Full documentation
├── TROUBLESHOOTING.md     # Common issues and solutions
├── requirements.txt       # Dependencies
├── setup.py              # Package installation
├── conftest.py           # Pytest configuration
├── ising2d/              # Main package
│   ├── __init__.py
│   ├── simulation.py     # Core algorithm
│   └── cli.py           # Command-line interface
└── tests/
    ├── __init__.py
    └── test_simulation.py  # Test suite (9 tests)
```

## Common Commands

```bash
# Run with custom parameters
ising2d --L 32 --seed 12345 --output my_results.csv

# Run tests with verbose output
pytest tests/ -v

# Run a single test file directly
python tests/test_simulation.py

# Get help on available options
ising2d --help
```

## Troubleshooting

If you get `ModuleNotFoundError: No module named 'ising2d'`:

1. Make sure you're in the `ising2d-metropolis` directory
2. Either install with `pip install -e .` 
3. Or run with `python -m ising2d.cli` instead of `ising2d`

See `TROUBLESHOOTING.md` for more details.

## What to Expect

- **Test runtime**: < 5 seconds
- **Full simulation (L=32)**: ~2 minutes
- **Quick run (L=16)**: ~20 seconds
- **Output**: CSV data + 2 PNG images

The magnetization plot will show the ferromagnetic phase transition around T ≈ 2.27.
