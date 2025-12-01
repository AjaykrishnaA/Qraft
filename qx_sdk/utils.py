from __future__ import annotations

from typing import Optional

from .backend import QXBackend, SimulationResult
from .circuit import Circuit


def run_circuit(
    circuit: Circuit,
    backend: Optional[QXBackend] = None,
    iterations: int = 1,
    seed: Optional[int] = None,
) -> SimulationResult:
    """
    Convenience helper to execute a Circuit on the QX simulator.
    """
    if backend is None:
        backend = QXBackend()

    cqasm = circuit.to_cqasm()
    return backend.run_string(cqasm, iterations=iterations, seed=seed)


def bell_pair(
    num_shots: int = 100,
    seed: Optional[int] = None,
    backend: Optional[QXBackend] = None,
) -> SimulationResult:
    """
    Build and run a simple 2-qubit Bell pair circuit and return the result.

    The circuit is:
      - H q[0]
      - CNOT q[0], q[1]
      - measure all qubits
    """
    circuit = Circuit(num_qubits=2)
    circuit.h(0).cx(0, 1)

    return run_circuit(
        circuit,
        backend=backend,
        iterations=num_shots,
        seed=seed,
    )


