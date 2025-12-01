from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Circuit:
    """
    Minimal cQASM 3.0 circuit builder for a fixed number of qubits.

    This is intentionally small and focused: it only implements a few basic
    single- and two-qubit gates plus simple measurement.
    """

    num_qubits: int
    version: str = "3.0"
    _instructions: list[str] = field(default_factory=list)
    _num_classical_bits: int = 0

    # ---- basic single-qubit gates -------------------------------------------------
    def h(self, q: int) -> "Circuit":
        self._instructions.append(f"H q[{q}]")
        return self

    def x(self, q: int) -> "Circuit":
        self._instructions.append(f"X q[{q}]")
        return self

    def y(self, q: int) -> "Circuit":
        self._instructions.append(f"Y q[{q}]")
        return self

    def z(self, q: int) -> "Circuit":
        self._instructions.append(f"Z q[{q}]")
        return self

    # ---- basic two-qubit gate -----------------------------------------------------
    def cx(self, control: int, target: int) -> "Circuit":
        """
        Add a controlled-X (CNOT) gate.
        """
        self._instructions.append(f"CNOT q[{control}], q[{target}]")
        return self

    # ---- measurement --------------------------------------------------------------
    def measure(self, qubit: Optional[int] = None, bit_index: Optional[int] = None) -> "Circuit":
        """
        Measure either a single qubit into a classical bit, or all qubits.

        - If qubit is not None: measure q[qubit] into b[bit_index]
          (bit_index defaults to qubit index).
        - If qubit is None: measure full register: `b = measure q`.
        """
        if qubit is None:
            # Measure entire quantum register into a classical register.
            self._ensure_classical_bits(self.num_qubits)
            self._instructions.append("b = measure q")
        else:
            # Route measurement result either to the requested classical bit or
            # to the qubit-matching index when none is specified.
            index = bit_index if bit_index is not None else qubit
            # Grow the classical register so it includes b[index] before writing.
            self._ensure_classical_bits(index + 1)
        self._instructions.append(f"b[{index}] = measure q[{qubit}]")
        return self

    # ---- helpers ------------------------------------------------------------------
    def _ensure_classical_bits(self, count: int) -> None:
        # Keep the classical register length large enough for future measurements.
        if count > self._num_classical_bits:
            self._num_classical_bits = count

    def to_cqasm(self) -> str:
        """
        Render the circuit as a complete cQASM program.
        """
        lines = [f"version {self.version}", f"qubit[{self.num_qubits}] q"]

        if self._num_classical_bits > 0:
            lines.append(f"bit[{self._num_classical_bits}] b")

        lines.extend(self._instructions)
        return "\n".join(lines)

    def __str__(self) -> str:  # pragma: no cover - convenience
        return self.to_cqasm()


