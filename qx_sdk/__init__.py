"""
Basic Python SDK wrapper for the QX (qxelarator) quantum simulator.

This package provides:
- QXBackend: a thin wrapper around qxelarator's execute_* APIs
- Circuit: a tiny cQASM 3.0 circuit builder with a few basic gates
- Simple text-based visualization helpers for states and measurements
- Utility helpers to quickly run circuits
"""

from .backend import QXBackend, QXSimulationError, SimulationResult
from .circuit import Circuit
from .visualization import print_state, print_measurements, visualize_circuit
from .utils import run_circuit, bell_pair

__all__ = [
    "QXBackend",
    "QXSimulationError",
    "SimulationResult",
    "Circuit",
    "print_state",
    "print_measurements",
    "visualize_circuit",
    "run_circuit",
    "bell_pair",
]


