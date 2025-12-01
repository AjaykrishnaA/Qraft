from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Optional

import qxelarator


@dataclass
class SimulationResult:
    """Lightweight, SDK-friendly wrapper around qxelarator.SimulationResult."""

    state: Dict[str, complex]
    measurements: Dict[str, int]
    shots_requested: int
    shots_done: int
    raw_result: Any


class QXSimulationError(RuntimeError):
    """Raised when the underlying QX simulator returns a SimulationError."""

    def __init__(self, message: str, raw_error: Any | None = None) -> None:
        super().__init__(message)
        self.raw_error = raw_error


class QXBackend:
    """
    Thin wrapper around qxelarator's execute_* APIs.

    This class converts the raw qxelarator result into a SimulationResult
    and raises QXSimulationError on failure.
    """

    def __init__(self) -> None:
        # No state for now, but this makes it easy to grow later (e.g. config).
        pass

    def _to_simulation_result(self, raw: Any) -> SimulationResult:
        """Convert a qxelarator result object into our SimulationResult."""
        if isinstance(raw, qxelarator.SimulationError):
            # Represent the underlying error as a raised exception in the SDK.
            raise QXSimulationError(str(raw), raw_error=raw)

        # We expect a qxelarator.SimulationResult-like object.
        # Use getattr with sensible fallbacks so small API changes are tolerated.
        state = getattr(raw, "state", {})
        measurements = getattr(raw, "results", {})
        shots_requested = getattr(raw, "shots_requested", 1)
        shots_done = getattr(raw, "shots_done", shots_requested)

        return SimulationResult(
            state=dict(state),
            measurements=dict(measurements),
            shots_requested=int(shots_requested),
            shots_done=int(shots_done),
            raw_result=raw,
        )

    def run_string(
        self,
        cqasm: str,
        iterations: int = 1,
        seed: Optional[int] = None,
    ) -> SimulationResult:
        """
        Execute a cQASM program given as a string.

        Parameters mirror qxelarator.execute_string.
        """
        raw = qxelarator.execute_string(cqasm, iterations=iterations, seed=seed)
        return self._to_simulation_result(raw)

    def run_file(
        self,
        path: str,
        iterations: int = 1,
        seed: Optional[int] = None,
    ) -> SimulationResult:
        """
        Execute a cQASM program loaded from a file.

        Parameters mirror qxelarator.execute_file.
        """
        raw = qxelarator.execute_file(path, iterations=iterations, seed=seed)
        return self._to_simulation_result(raw)


