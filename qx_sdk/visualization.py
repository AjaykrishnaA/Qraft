from __future__ import annotations

import re
from typing import Iterable

from .backend import SimulationResult
from .circuit import Circuit


def _sorted_items_by_bitstring(mapping: dict[str, int | complex]) -> Iterable[tuple[str, int | complex]]:
    """Return items sorted by their bitstring key (e.g. '00', '01', ...)."""
    return sorted(mapping.items(), key=lambda kv: kv[0])


def print_state(result: SimulationResult) -> None:
    """
    Print the final quantum state in a simple text table.
    """
    print("Final state (basis -> amplitude):")
    for basis, amp in _sorted_items_by_bitstring(result.state):
        print(f"  |{basis}>: {amp}")


def print_measurements(result: SimulationResult) -> None:
    """
    Print the aggregated measurement counts in a simple text table.
    """
    print(
        f"Measurements over {result.shots_done} shots "
        f"(requested: {result.shots_requested}):"
    )
    for outcome, count in _sorted_items_by_bitstring(result.measurements):
        print(f"  {outcome}: {count}")


def visualize_circuit(circuit: Circuit) -> None:
    """
    Visualize the circuit as an ASCII diagram showing qubits and gates.
    
    Shows the circuit before execution with all gates displayed:
    - Single-qubit gates (H, X, Y, Z) on their qubit line
    - CNOT gates with control (●) and target (⊕) connected vertically
    - Measurements (M) on the qubit line
    """
    if not circuit._instructions:
        print("Empty circuit (no gates)")
        return
    
    # Parse instructions into a list of gate operations
    gates = []
    for instruction in circuit._instructions:
        # Parse single-qubit gates: "H q[0]", "X q[1]", etc.
        single_match = re.match(r'([HXYZ])\s+q\[(\d+)\]', instruction)
        if single_match:
            gate_type = single_match.group(1)
            qubit = int(single_match.group(2))
            gates.append(('single', gate_type, qubit, None))
            continue
        
        # Parse CNOT gates: "CNOT q[0], q[1]"
        cnot_match = re.match(r'CNOT\s+q\[(\d+)\],\s+q\[(\d+)\]', instruction)
        if cnot_match:
            control = int(cnot_match.group(1))
            target = int(cnot_match.group(2))
            gates.append(('cnot', None, control, target))
            continue
        
        # Parse measurements: "b[0] = measure q[0]" or "b = measure q"
        measure_match = re.match(r'b(?:\[(\d+)\])?\s*=\s*measure\s+q(?:\[(\d+)\])?', instruction)
        if measure_match:
            bit_idx = measure_match.group(1)
            qubit_idx = measure_match.group(2)
            if qubit_idx is not None:
                # Single qubit measurement
                qubit = int(qubit_idx)
                gates.append(('measure', None, qubit, None))
            else:
                # Full register measurement
                for q in range(circuit.num_qubits):
                    gates.append(('measure', None, q, None))
            continue
    
    if not gates:
        print("No recognized gates in circuit")
        return
    
    # Build a grid representation
    # grid[qubit][column] = (gate_symbol, is_control, is_target)
    num_columns = len(gates)
    grid: list[list[tuple[str, bool, bool]]] = [
        [("", False, False) for _ in range(num_columns)]
        for _ in range(circuit.num_qubits)
    ]
    
    # Track CNOT connections: column -> (control_qubit, target_qubit)
    cnot_connections: dict[int, tuple[int, int]] = {}
    
    # Place gates in the grid
    for col, gate in enumerate(gates):
        gate_type, gate_name, qubit, target_qubit = gate
        
        if gate_type == 'single':
            grid[qubit][col] = (gate_name, False, False)
        elif gate_type == 'cnot':
            grid[qubit][col] = ("●", True, False)
            grid[target_qubit][col] = ("⊕", False, True)
            cnot_connections[col] = (qubit, target_qubit)
        elif gate_type == 'measure':
            grid[qubit][col] = ("M", False, False)
    
    # Calculate maximum qubit label width for consistent alignment
    max_label_width = max(len(f"q[{q}]") for q in range(circuit.num_qubits))
    
    # Build and print each qubit line
    for qubit in range(circuit.num_qubits):
        qubit_label = f"q[{qubit}]"
        # Pad qubit label to max_label_width for consistent alignment
        padded_label = qubit_label.rjust(max_label_width)
        line_parts = [padded_label]
        
        for col in range(num_columns):
            gate_symbol, is_control, is_target = grid[qubit][col]
            
            if col in cnot_connections:
                # This column has a CNOT gate
                control_q, target_q = cnot_connections[col]
                if qubit == control_q:
                    line_parts.append("─●")
                elif qubit == target_q:
                    line_parts.append("─⊕")
                elif min(control_q, target_q) < qubit < max(control_q, target_q):
                    # This qubit is between control and target
                    line_parts.append("─│")
                else:
                    line_parts.append("──")
            else:
                # Regular column (single-qubit gate or empty)
                if gate_symbol:
                    line_parts.append(f"─{gate_symbol}")
                else:
                    line_parts.append("──")
        
        print("".join(line_parts))
        
        # Print vertical connection lines between qubits for CNOT gates
        if qubit < circuit.num_qubits - 1:
            # Check if we need connection lines for any CNOT gates
            # Use max_label_width for consistent alignment across all qubits
            connection_line_parts = [" " * max_label_width]
            
            for col in range(num_columns):
                if col in cnot_connections:
                    control_q, target_q = cnot_connections[col]
                    # If this qubit is between control and target, print connection
                    if min(control_q, target_q) <= qubit < max(control_q, target_q):
                        connection_line_parts.append(" │")
                    else:
                        connection_line_parts.append("  ")
                else:
                    connection_line_parts.append("  ")
            
            connection_line = "".join(connection_line_parts)
            # Only print if there's at least one connection
            if "│" in connection_line:
                print(connection_line)


