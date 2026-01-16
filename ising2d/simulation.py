"""
2D Ising Model Simulation using Metropolis Monte Carlo Algorithm
"""

import numpy as np
from typing import Tuple


class IsingModel:
    """2D Ising model on a square lattice with periodic boundary conditions."""
    
    def __init__(self, L: int, seed: int = None):
        """
        Initialize the Ising model.
        
        Parameters:
        -----------
        L : int
            Lattice size (L x L)
        seed : int, optional
            Random seed for reproducibility
        """
        self.L = L
        
        if seed is not None:
            np.random.seed(seed)
        
        self.lattice = np.random.choice([-1, 1], size=(L, L))
    
    def compute_energy(self) -> float:
        """
        Compute the total energy of the lattice.
        
        H = -J * sum(<i,j>) s_i * s_j
        where J = 1 and sum is over nearest neighbors.
        
        Returns:
        --------
        float
            Total energy of the system
        """
        # Vectorized computation using array slicing for periodic boundaries
        # Each spin interacts with 4 neighbors: right, left, up, down
        # We only need to count right and down to avoid double-counting
        energy = 0.0
        
        # Interaction with right neighbor
        energy -= np.sum(self.lattice * np.roll(self.lattice, -1, axis=1))
        
        # Interaction with down neighbor
        energy -= np.sum(self.lattice * np.roll(self.lattice, -1, axis=0))
        
        return energy
    
    def compute_energy_change(self, i: int, j: int) -> float:
        """
        Compute the energy change if we flip spin at (i, j).
        
        Parameters:
        -----------
        i, j : int
            Lattice coordinates
            
        Returns:
        --------
        float
            Energy change ΔE
        """
        L = self.L
        spin = self.lattice[i, j]
        
        # Sum of nearest neighbors
        neighbors = (
            self.lattice[(i + 1) % L, j] +
            self.lattice[i, (j + 1) % L] +
            self.lattice[(i - 1) % L, j] +
            self.lattice[i, (j - 1) % L]
        )
        
        # Energy change when flipping the spin
        # ΔE = E_new - E_old = -(-2 * J * spin * neighbors) = 2 * spin * neighbors
        # (J = 1)
        return 2.0 * spin * neighbors
    
    def monte_carlo_sweep(self, T: float) -> None:
        """
        Perform one Monte Carlo sweep (L² attempted spin flips).
        
        Parameters:
        -----------
        T : float
            Temperature
        """
        L = self.L
        
        # Pre-generate all random numbers for efficiency
        # Random positions
        i_indices = np.random.randint(0, L, size=L*L)
        j_indices = np.random.randint(0, L, size=L*L)
        
        # Random numbers for acceptance
        randoms = np.random.random(size=L*L)
        
        # Perform L² Metropolis steps
        for idx in range(L * L):
            i = i_indices[idx]
            j = j_indices[idx]
            
            spin = self.lattice[i, j]
            
            # Sum of nearest neighbors
            neighbors = (
                self.lattice[(i + 1) % L, j] +
                self.lattice[i, (j + 1) % L] +
                self.lattice[(i - 1) % L, j] +
                self.lattice[i, (j - 1) % L]
            )
            
            dE = 2.0 * spin * neighbors
            
            # Metropolis acceptance criterion
            if dE <= 0 or randoms[idx] < np.exp(-dE / T):
                self.lattice[i, j] *= -1
    
    def compute_magnetization(self) -> float:
        """
        Compute the magnetization per spin.
        
        m = (1/L²) * |sum s_i,j|
        
        Returns:
        --------
        float
            Magnetization per spin
        """
        return np.abs(np.sum(self.lattice)) / (self.L * self.L)
    
    def compute_energy_per_spin(self) -> float:
        """
        Compute the energy per spin.
        
        e = H / L²
        
        Returns:
        --------
        float
            Energy per spin
        """
        return self.compute_energy() / (self.L * self.L)
    
    def get_lattice_copy(self) -> np.ndarray:
        """
        Get a copy of the current lattice configuration.
        
        Returns:
        --------
        np.ndarray
            Copy of the lattice
        """
        return self.lattice.copy()


def run_simulation(
    L: int = 32,
    n_thermalization: int = 500,
    n_measurement: int = 1000,
    T_min: float = 1.5,
    T_max: float = 3.5,
    n_T: int = 20,
    seed: int = None
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Run the full Ising model simulation over a temperature range.
    
    Parameters:
    -----------
    L : int
        Lattice size
    n_thermalization : int
        Number of thermalization sweeps
    n_measurement : int
        Number of measurement sweeps
    T_min : float
        Minimum temperature
    T_max : float
        Maximum temperature
    n_T : int
        Number of temperature points
    seed : int, optional
        Random seed
        
    Returns:
    --------
    tuple
        (temperatures, mean_magnetizations, mean_energies, snapshot_lattice)
    """
    temperatures = np.linspace(T_min, T_max, n_T)
    mean_magnetizations = np.zeros(n_T)
    mean_energies = np.zeros(n_T)
    snapshot_lattice = None
    
    for idx, T in enumerate(temperatures):
        # Initialize model
        model = IsingModel(L, seed=seed if idx == 0 else None)
        
        # Thermalization
        for _ in range(n_thermalization):
            model.monte_carlo_sweep(T)
        
        # Save snapshot at T ≈ 2.2
        if snapshot_lattice is None and T >= 2.2:
            snapshot_lattice = model.get_lattice_copy()
        
        # Measurement
        magnetizations = []
        energies = []
        
        for _ in range(n_measurement):
            model.monte_carlo_sweep(T)
            magnetizations.append(model.compute_magnetization())
            energies.append(model.compute_energy_per_spin())
        
        # Compute means
        mean_magnetizations[idx] = np.mean(magnetizations)
        mean_energies[idx] = np.mean(energies)
        
        print(f"T = {T:.3f}: m = {mean_magnetizations[idx]:.4f}, e = {mean_energies[idx]:.4f}")
    
    return temperatures, mean_magnetizations, mean_energies, snapshot_lattice
