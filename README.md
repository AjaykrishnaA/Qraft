# Qraft

Lightweight Python SDK for building and executing quantum circuits using cQASM 3.0 and qxelarator.


## Installation

### 1. Clone the repository
```bash
git clone https://github.com/AjaykrishnaA/Qraft.git
cd Qraft
```

### 2. Install dependencies
Install dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

Or install the simulator package directly:

```bash
pip install qxelarator>=0.1.0
```

## Quick start

```python
from qx_sdk import Circuit, run_circuit, print_measurements

circuit = Circuit(num_qubits=1)
circuit.h(0)

result = run_circuit(circuit, iterations=1000)
print_measurements(result)
```

## Documentation

Full, in-depth documentation can be seen at `docs/DOCUMENTATION.md`.

## Examples

See the `examples/` folder for runnable examples (`single_qubit_example.py`, `bell_pair_example.py`).   