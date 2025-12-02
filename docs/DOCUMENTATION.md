# Qraft SDK Documentation

A lightweight Python SDK for building and executing quantum circuits using cQASM 3.0 and qxelarator.

## Installation

### Prerequisites
- Python 3.7 or higher
- Git

### Setup Steps

1. **Clone the repository**
```bash
git clone https://github.com/AjaykrishnaA/Qraft.git
cd Qraft
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

Alternatively, to install the required package directly:
```bash
pip install qxelarator>=0.1.0
```

## Quick Start

### Basic Superposition
```python
from qx_sdk import Circuit, run_circuit, print_measurements

circuit = Circuit(num_qubits=1)
circuit.h(0)

result = run_circuit(circuit, iterations=1000)
print_measurements(result)
```

### Bell Pair (Entanglement)
```python
from qx_sdk import Circuit, run_circuit, visualize_circuit

circuit = Circuit(num_qubits=2)
circuit.h(0).cx(0, 1)

visualize_circuit(circuit)
result = run_circuit(circuit, iterations=1000)
```

## Core Components

### Circuit Class

Builder for quantum circuits with fluent API.

```python
circuit = Circuit(num_qubits=2)
```

#### Single-Qubit Gates

```python
circuit.h(q)   # Hadamard gate
circuit.x(q)   # Pauli-X (NOT) gate
circuit.y(q)   # Pauli-Y gate
circuit.z(q)   # Pauli-Z gate
```

#### Two-Qubit Gates

```python
circuit.cx(control, target)  # CNOT gate
```

#### Measurement

```python
circuit.measure()                      # Measure all qubits
circuit.measure(qubit=0)              # Measure single qubit
circuit.measure(qubit=0, bit_index=2) # Measure to specific bit
```

#### Export

```python
cqasm_string = circuit.to_cqasm()
```

### QXBackend Class

Wrapper around qxelarator simulator.

```python
from qx_sdk import QXBackend

backend = QXBackend()

# Execute from string
result = backend.run_string(
    "version 3.0\nqubit[1] q\nH q[0]\nb = measure q",
    iterations=1000,
    seed=42
)

# Execute from file
result = backend.run_file("circuit.qasm", iterations=1000)
```

### SimulationResult

Returned from execution:

```python
result.state           # Dict of quantum amplitudes
result.measurements    # Dict of measurement counts
result.shots_done      # Actual shots executed
result.shots_requested # Requested shots
result.raw_result      # Original qxelarator result
```

### Visualization

```python
from qx_sdk import print_state, print_measurements, visualize_circuit

print_state(result)           # Display quantum state
print_measurements(result)    # Display measurement counts
visualize_circuit(circuit)    # ASCII circuit diagram
```

## Utility Functions

### run_circuit()

Convenience function to execute a circuit:

```python
from qx_sdk import run_circuit

result = run_circuit(
    circuit,
    backend=None,      # Creates new if None
    iterations=1,
    seed=None          # For reproducibility
)
```

### bell_pair()

Pre-built Bell pair circuit:

```python
from qx_sdk import bell_pair

result = bell_pair(num_shots=100, seed=None, backend=None)
```

## Exception Handling

```python
from qx_sdk import QXBackend, QXSimulationError

try:
    backend = QXBackend()
    result = backend.run_string("invalid cqasm")
except QXSimulationError as e:
    print(f"Error: {e}")
    print(f"Raw error: {e.raw_error}")
```

## Examples

### Single Qubit Superposition
```python
from qx_sdk import Circuit, run_circuit, print_measurements, print_state

circuit = Circuit(num_qubits=1)
circuit.h(0)

result = run_circuit(circuit, iterations=1000)
print_measurements(result)
print_state(result)
```

### Custom Multi-Gate Circuit
```python
circuit = Circuit(num_qubits=3)
circuit.h(0)
circuit.h(1)
circuit.cx(0, 2)
circuit.x(1)
circuit.measure()

result = run_circuit(circuit, iterations=1000)
print_measurements(result)
```

### Reproducible Results with Seed
```python
# Same seed = same results
result1 = run_circuit(circuit, iterations=1000, seed=42)
result2 = run_circuit(circuit, iterations=1000, seed=42)
assert result1.measurements == result2.measurements
```

### Direct cQASM Execution
```python
from qx_sdk import QXBackend

backend = QXBackend()
cqasm = """
version 3.0
qubit[2] q
bit[2] b

H q[0]
CNOT q[0], q[1]
b = measure q
"""

result = backend.run_string(cqasm, iterations=1000)
```

## API Reference

| Class/Function | Purpose | Key Methods/Attributes |
|---|---|---|
| `Circuit` | Build circuits | `h()`, `x()`, `y()`, `z()`, `cx()`, `measure()`, `to_cqasm()` |
| `QXBackend` | Execute circuits | `run_string()`, `run_file()` |
| `SimulationResult` | Hold results | `.state`, `.measurements`, `.shots_done` |
| `print_state()` | Display quantum state | — |
| `print_measurements()` | Display measurement counts | — |
| `visualize_circuit()` | Show circuit diagram | — |
| `run_circuit()` | Execute circuit shortcut | — |
| `bell_pair()` | Create Bell pair | — |

## Design Principles

- **Minimal**: ~250 lines of code, essential gates only
- **Composable**: Fluent API with method chaining
- **Explicit**: All indices and parameters are clear
- **Extensible**: Easy to add gates, backends, visualizations

## Troubleshooting

**"ModuleNotFoundError: No module named 'qxelarator'"**
```bash
pip install qxelarator>=0.1.0
```

**"QXSimulationError: Invalid cQASM syntax"**
- Verify cQASM is valid for the number of qubits
- Check syntax matches cQASM 3.0 spec

**"Measurement always returns same results"**
- Use different seeds or remove seed parameter
- `run_circuit(circuit)` gives random results
- `run_circuit(circuit, seed=42)` is reproducible

**"Circuit visualization shows strange output"**
- Ensure circuit has gates: `circuit.h(0).cx(0, 1)`
- Empty circuits show "Empty circuit (no gates)"

## Integration with qxelarator

Qraft wraps qxelarator for easier use. For low-level access:

```python
result = run_circuit(circuit)
raw_qxelarator_result = result.raw_result
```

See [qxelarator documentation](https://github.com/QuTech-Delft/qx-simulator) for details.
