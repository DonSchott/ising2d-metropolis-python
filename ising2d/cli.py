"""
Command-line interface and visualization for ising2d simulation
"""

import argparse
import csv
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from .simulation import run_simulation


def save_results_csv(filename: str, temperatures: np.ndarray, 
                     magnetizations: np.ndarray, energies: np.ndarray) -> None:
    """
    Save simulation results to CSV file.
    
    Parameters:
    -----------
    filename : str
        Output CSV filename
    temperatures : np.ndarray
        Temperature values
    magnetizations : np.ndarray
        Mean magnetization values
    energies : np.ndarray
        Mean energy values
    """
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['temperature', 'mean_magnetization', 'mean_energy'])
        for T, m, e in zip(temperatures, magnetizations, energies):
            writer.writerow([T, m, e])
    print(f"Results saved to {filename}")


def save_lattice_snapshot(lattice: np.ndarray, filename: str = "lattice_snapshot.png") -> None:
    """
    Save a visualization of the lattice configuration.
    
    Parameters:
    -----------
    lattice : np.ndarray
        Lattice configuration
    filename : str
        Output image filename
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    
    # Create image with spins: -1 -> black, +1 -> white
    cax = ax.imshow(lattice, cmap='binary', vmin=-1, vmax=1, interpolation='nearest')
    ax.set_title(f'Lattice Snapshot at T ≈ 2.2 ({lattice.shape[0]}×{lattice.shape[1]})')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    
    # Add colorbar
    cbar = plt.colorbar(cax, ax=ax, ticks=[-1, 1])
    cbar.set_label('Spin')
    
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"Lattice snapshot saved to {filename}")


def create_magnetization_plot(temperatures: np.ndarray, 
                              magnetizations: np.ndarray,
                              filename: str = "magnetization_plot.png") -> None:
    """
    Create and save a plot of magnetization vs temperature.
    
    Parameters:
    -----------
    temperatures : np.ndarray
        Temperature values
    magnetizations : np.ndarray
        Mean magnetization values
    filename : str
        Output plot filename
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.plot(temperatures, magnetizations, 'o-', linewidth=2, markersize=6)
    ax.set_xlabel('Temperature T', fontsize=12)
    ax.set_ylabel('Magnetization per spin |m|', fontsize=12)
    ax.set_title('2D Ising Model: Magnetization vs Temperature', fontsize=14)
    ax.grid(True, alpha=0.3)
    
    # Mark critical temperature region
    ax.axvline(x=2.269, color='red', linestyle='--', alpha=0.5, 
               label='T_c ≈ 2.269 (theoretical)')
    ax.legend()
    
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
    print(f"Magnetization plot saved to {filename}")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='2D Ising Model Simulation using Metropolis Monte Carlo'
    )
    
    parser.add_argument(
        '--L', 
        type=int, 
        default=32,
        help='Lattice size (default: 32)'
    )
    parser.add_argument(
        '--seed', 
        type=int, 
        default=None,
        help='Random seed for reproducibility (default: None)'
    )
    parser.add_argument(
        '--output', 
        type=str, 
        default='results.csv',
        help='Output CSV filename (default: results.csv)'
    )
    parser.add_argument(
        '--n-thermalization',
        type=int,
        default=500,
        help='Number of thermalization sweeps (default: 500)'
    )
    parser.add_argument(
        '--n-measurement',
        type=int,
        default=1000,
        help='Number of measurement sweeps (default: 1000)'
    )
    parser.add_argument(
        '--T-min',
        type=float,
        default=1.5,
        help='Minimum temperature (default: 1.5)'
    )
    parser.add_argument(
        '--T-max',
        type=float,
        default=3.5,
        help='Maximum temperature (default: 3.5)'
    )
    parser.add_argument(
        '--n-T',
        type=int,
        default=20,
        help='Number of temperature points (default: 20)'
    )
    
    args = parser.parse_args()
    
    print("=" * 60)
    print("2D Ising Model Simulation")
    print("=" * 60)
    print(f"Lattice size: {args.L} × {args.L}")
    print(f"Thermalization sweeps: {args.n_thermalization}")
    print(f"Measurement sweeps: {args.n_measurement}")
    print(f"Temperature range: {args.T_min} to {args.T_max} ({args.n_T} points)")
    if args.seed is not None:
        print(f"Random seed: {args.seed}")
    print("=" * 60)
    print()
    
    # Run simulation
    temperatures, magnetizations, energies, snapshot = run_simulation(
        L=args.L,
        n_thermalization=args.n_thermalization,
        n_measurement=args.n_measurement,
        T_min=args.T_min,
        T_max=args.T_max,
        n_T=args.n_T,
        seed=args.seed
    )
    
    print()
    print("=" * 60)
    print("Saving outputs...")
    print("=" * 60)
    
    # Save CSV
    save_results_csv(args.output, temperatures, magnetizations, energies)
    
    # Save lattice snapshot
    output_dir = Path(args.output).parent
    snapshot_file = output_dir / "lattice_snapshot.png"
    save_lattice_snapshot(snapshot, str(snapshot_file))
    
    # Save magnetization plot
    plot_file = output_dir / "magnetization_plot.png"
    create_magnetization_plot(temperatures, magnetizations, str(plot_file))
    
    print()
    print("=" * 60)
    print("Simulation complete!")
    print("=" * 60)


if __name__ == '__main__':
    main()
