# Troubleshooting Guide

## Import Error: ModuleNotFoundError: No module named 'ising2d'

### Problem
When running `pytest tests/` you get:
```
ModuleNotFoundError: No module named 'ising2d'
```

### Solutions

#### Solution 1: Install the Package (Recommended)
```bash
cd ising2d-metropolis
pip install -e .
pytest tests/ -v
```

The `-e` flag installs in "editable" mode, which means changes to the code are immediately reflected.

#### Solution 2: Run Without Installation
The tests now include automatic path setup via `conftest.py`, so they should work without installation:

```bash
cd ising2d-metropolis
pip install -r requirements.txt  # Only need numpy and matplotlib
pytest tests/ -v
```

If this still doesn't work, run tests directly:
```bash
python tests/test_simulation.py
```

#### Solution 3: Set PYTHONPATH (Alternative)
```bash
cd ising2d-metropolis
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
pytest tests/ -v
```

## Running the Simulation

### If Installed
```bash
ising2d --seed 42
```

### Without Installation
```bash
python -m ising2d.cli --seed 42
```

## Common Issues

### "pytest: command not found"
Install pytest:
```bash
pip install pytest
```

Or run tests without pytest:
```bash
python tests/test_simulation.py
```

### "No module named 'numpy'" or "No module named 'matplotlib'"
Install dependencies:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install numpy matplotlib
```

### Tests pass but simulation won't run
Make sure you're in the correct directory:
```bash
cd ising2d-metropolis
python -m ising2d.cli
```

## Verifying Installation

Check if package is installed:
```bash
pip show ising2d
```

If installed, you should see package information. If not, run:
```bash
pip install -e .
```

## Quick Test

Run this to verify everything works:
```bash
cd ising2d-metropolis
python -c "from ising2d.simulation import IsingModel; model = IsingModel(4); print('✓ Import successful!')"
```

If you see "✓ Import successful!", the installation is working correctly.
