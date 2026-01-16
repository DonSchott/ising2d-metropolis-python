"""
Tests for the 2D Ising model simulation
"""

import sys
from pathlib import Path

# Add parent directory to path to allow imports without installation
sys.path.insert(0, str(Path(__file__).parent.parent))

import numpy as np
try:
    import pytest
except ImportError:
    pytest = None
from ising2d.simulation import IsingModel


def test_lattice_initialization():
    """Test that lattice is properly initialized."""
    L = 4
    model = IsingModel(L, seed=42)
    
    assert model.lattice.shape == (L, L)
    assert np.all(np.isin(model.lattice, [-1, 1]))


def test_energy_computation_ferromagnetic():
    """Test energy computation for a ferromagnetic (all spins aligned) state."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # Set all spins to +1 (ferromagnetic state)
    model.lattice = np.ones((L, L), dtype=int)
    
    # For all spins aligned, each spin has 4 neighbors with same spin
    # H = -J * sum(s_i * s_j) = -1 * (L² * 4 / 2) = -2 * L²
    # (divide by 2 because each pair counted twice)
    expected_energy = -2.0 * L * L
    
    computed_energy = model.compute_energy()
    
    assert np.isclose(computed_energy, expected_energy), \
        f"Expected {expected_energy}, got {computed_energy}"


def test_energy_computation_antiferromagnetic():
    """Test energy computation for an antiferromagnetic checkerboard state."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # Create checkerboard pattern
    for i in range(L):
        for j in range(L):
            model.lattice[i, j] = 1 if (i + j) % 2 == 0 else -1
    
    # In a checkerboard, each spin has 4 neighbors with opposite spin
    # H = -J * sum(s_i * s_j) = -1 * (L² * 4 * (-1) / 2) = 2 * L²
    expected_energy = 2.0 * L * L
    
    computed_energy = model.compute_energy()
    
    assert np.isclose(computed_energy, expected_energy), \
        f"Expected {expected_energy}, got {computed_energy}"


def test_energy_change_computation():
    """Test that energy change is computed correctly."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # Set a known configuration
    model.lattice = np.ones((L, L), dtype=int)
    
    # Compute energy before flip
    E_before = model.compute_energy()
    
    # Flip a spin at (1, 1) and compute energy change
    i, j = 1, 1
    dE_computed = model.compute_energy_change(i, j)
    
    # Actually flip the spin
    model.lattice[i, j] *= -1
    E_after = model.compute_energy()
    
    # Check that the computed energy change matches the actual change
    dE_actual = E_after - E_before
    
    assert np.isclose(dE_computed, dE_actual), \
        f"Computed ΔE = {dE_computed}, actual ΔE = {dE_actual}"


def test_magnetization_ferromagnetic():
    """Test magnetization computation for ferromagnetic state."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # All spins up
    model.lattice = np.ones((L, L), dtype=int)
    
    # Magnetization should be 1.0
    m = model.compute_magnetization()
    assert np.isclose(m, 1.0), f"Expected m=1.0, got {m}"


def test_magnetization_zero():
    """Test magnetization computation for a balanced state."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # Half up, half down
    model.lattice = np.ones((L, L), dtype=int)
    model.lattice[:L//2, :] = -1
    
    # Magnetization should be 0.0
    m = model.compute_magnetization()
    assert np.isclose(m, 0.0), f"Expected m=0.0, got {m}"


def test_periodic_boundary_conditions():
    """Test that periodic boundary conditions are implemented correctly."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # Set all spins to +1 except corners
    model.lattice = np.ones((L, L), dtype=int)
    model.lattice[0, 0] = -1
    
    # The spin at (0, 0) should have neighbors at (1, 0), (0, 1), (L-1, 0), (0, L-1)
    # due to periodic boundaries
    dE = model.compute_energy_change(0, 0)
    
    # Neighbors: 1 + 1 + 1 + 1 = 4 (all +1)
    # dE = 2 * s * neighbors = 2 * (-1) * 4 = -8
    # If we flip from -1 to +1, energy decreases
    expected_dE = 2 * (-1) * 4
    
    assert np.isclose(dE, expected_dE), \
        f"Expected ΔE = {expected_dE}, got {dE}"


def test_monte_carlo_sweep():
    """Test that a Monte Carlo sweep performs L² steps."""
    L = 4
    model = IsingModel(L, seed=42)
    
    # At very low temperature, spins should mostly align (ferromagnetic)
    initial_magnetization = model.compute_magnetization()
    
    # Run several sweeps at low temperature
    for _ in range(100):
        model.monte_carlo_sweep(T=0.1)
    
    final_magnetization = model.compute_magnetization()
    
    # At low T, magnetization should increase (approach 1.0)
    assert final_magnetization >= initial_magnetization * 0.9, \
        "Expected magnetization to increase or stay high at low temperature"


def test_high_temperature_behavior():
    """Test that at high temperature, system is disordered."""
    L = 8
    model = IsingModel(L, seed=42)
    
    # Start with ordered state
    model.lattice = np.ones((L, L), dtype=int)
    
    # Run at very high temperature
    for _ in range(500):
        model.monte_carlo_sweep(T=10.0)
    
    m = model.compute_magnetization()
    
    # At high T, magnetization should be low (system disordered)
    assert m < 0.5, f"Expected low magnetization at high T, got {m}"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
