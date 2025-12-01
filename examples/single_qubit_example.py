from qx_sdk import Circuit, run_circuit, print_measurements, print_state


def main() -> None:
    # Build a simple 1-qubit circuit: apply H then measure.
    circuit = Circuit(num_qubits=1)
    circuit.h(0)

    result = run_circuit(circuit, iterations=1000)

    print("=== Single qubit superposition ===")
    print_measurements(result)
    print_state(result)


if __name__ == "__main__":
    main()


