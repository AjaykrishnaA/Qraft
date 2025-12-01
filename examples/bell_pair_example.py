from qx_sdk import QXBackend, Circuit, bell_pair, print_measurements, print_state   


def main() -> None:
    # Example 1: use the high-level helper
    print("=== Bell pair via helper ===")
    result = bell_pair(num_shots=1000)
    print_measurements(result)
    print_state(result)

    # Example 2: build the circuit manually and run it via the backend
    print("\n=== Bell pair via manual circuit + backend ===")
    circuit = Circuit(num_qubits=2)
    circuit.h(0).cx(0, 1)

    backend = QXBackend()
    result2 = backend.run_string(circuit.to_cqasm(), iterations=1000) #, seed=123
    print_measurements(result2)
    print_state(result2)


if __name__ == "__main__":
    main()


