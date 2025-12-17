"""
Test script for Boundary-Phase Persistence circuits.

Verifies circuit construction and basic functionality before hardware execution.
"""

import numpy as np
from qiskit import transpile
from qiskit_aer import AerSimulator
from boundary_phase_experiment import BoundaryPhaseExperiment


def test_circuit_construction():
    """Test basic circuit construction and properties."""
    print("Testing circuit construction...")

    experiment = BoundaryPhaseExperiment(num_qubits=3, depth_levels=2, irrational_phase=np.sqrt(2))

    # Test flat circuit
    flat_circuit = experiment.create_flat_phase_circuit(time_steps=5)
    print(f"Flat circuit: {flat_circuit.num_qubits} qubits, {len(flat_circuit.data)} gates")
    print(f"Circuit depth: {flat_circuit.depth()}")

    # Test recursive circuit
    recursive_circuit = experiment.create_recursive_phase_circuit(0, 2, 5)
    print(f"Recursive circuit: {recursive_circuit.num_qubits} qubits, {len(recursive_circuit.data)} gates")
    print(f"Circuit depth: {recursive_circuit.depth()}")

    # Verify circuits have measurements
    assert flat_circuit.num_clbits > 0, "Flat circuit missing measurements"
    assert recursive_circuit.num_clbits > 0, "Recursive circuit missing measurements"

    print("✓ Circuit construction tests passed")


def test_simulator_execution():
    """Test circuits on Aer simulator."""
    print("\nTesting simulator execution...")

    experiment = BoundaryPhaseExperiment(num_qubits=2, depth_levels=2)  # Smaller for faster testing

    # Test flat circuit
    flat_circuit = experiment.create_flat_phase_circuit(time_steps=3)
    simulator = AerSimulator()
    flat_transpiled = transpile(flat_circuit, simulator)

    job = simulator.run(flat_transpiled, shots=1024)
    flat_result = job.result()
    flat_counts = flat_result.get_counts()

    print(f"Flat circuit results: {flat_counts}")

    # Test recursive circuit
    recursive_circuit = experiment.create_recursive_phase_circuit(0, 2, 3)
    recursive_transpiled = transpile(recursive_circuit, simulator)

    job = simulator.run(recursive_transpiled, shots=1024)
    recursive_result = job.result()
    recursive_counts = recursive_result.get_counts()

    print(f"Recursive circuit results: {recursive_counts}")

    # Verify results are reasonable
    total_flat = sum(flat_counts.values())
    total_recursive = sum(recursive_counts.values())

    assert total_flat == 1024, f"Flat circuit: expected 1024 shots, got {total_flat}"
    assert total_recursive == 1024, f"Recursive circuit: expected 1024 shots, got {total_recursive}"

    print("✓ Simulator execution tests passed")


def test_phase_analysis():
    """Test phase persistence analysis functions."""
    print("\nTesting phase analysis...")

    experiment = BoundaryPhaseExperiment(num_qubits=2, depth_levels=2)

    # Create mock results for testing
    mock_results = {
        'flat_circuits': {
            5: {'counts': {'00': 600, '01': 200, '10': 150, '11': 50}},
            10: {'counts': {'00': 500, '01': 250, '10': 200, '11': 100}},
            15: {'counts': {'00': 400, '01': 300, '10': 250, '11': 150}}
        },
        'recursive_circuits': {
            5: {'counts': {'00': 650, '01': 180, '10': 140, '11': 30}},
            10: {'counts': {'00': 550, '01': 220, '10': 180, '11': 80}},  # Better coherence
            15: {'counts': {'00': 480, '01': 280, '10': 220, '11': 120}}  # Partial recovery
        },
        'metadata': {'num_qubits': 2}
    }

    experiment.results = mock_results
    analysis = experiment.analyze_phase_persistence()

    # Verify analysis structure
    assert 'coherence_metrics' in analysis
    assert 'statistical_tests' in analysis
    assert 'topology_comparison' in analysis

    # Check coherence calculations
    for t in [5, 10, 15]:
        metrics = analysis['coherence_metrics'][t]
        assert 'flat_coherence' in metrics
        assert 'recursive_coherence' in metrics
        assert 'coherence_ratio' in metrics

        # Recursive should show better coherence in this mock data
        assert metrics['recursive_coherence'] >= metrics['flat_coherence']

    print("✓ Phase analysis tests passed")


def test_visualization_generation():
    """Test visualization generation (without displaying plots)."""
    print("\nTesting visualization generation...")

    experiment = BoundaryPhaseExperiment(num_qubits=2, depth_levels=2)

    # Create mock analysis results
    mock_analysis = {
        'coherence_metrics': {
            5: {'flat_coherence': 0.6, 'recursive_coherence': 0.65, 'coherence_ratio': 1.083},
            10: {'flat_coherence': 0.5, 'recursive_coherence': 0.55, 'coherence_ratio': 1.1},
            15: {'flat_coherence': 0.4, 'recursive_coherence': 0.48, 'coherence_ratio': 1.2}
        },
        'statistical_tests': {
            'flat_circuit_monotonic': {'is_monotonic': True, 'r_squared': 0.85},
            'recursive_circuit_monotonic': {'is_monotonic': False, 'r_squared': 0.65},
            'topology_difference_significant': True
        },
        'topology_comparison': {
            'max_deviation_ratio': 1.2,
            'min_deviation_ratio': 1.083,
            'non_monotonic_points': [1]  # Point at index 1
        }
    }

    # Test that visualization function runs without error
    try:
        import matplotlib
        matplotlib.use('Agg')  # Use non-interactive backend
        experiment.generate_visualizations(mock_analysis)
        print("✓ Visualization generation tests passed")
    except ImportError:
        print("⚠ Matplotlib not available, skipping visualization test")
    except Exception as e:
        print(f"✗ Visualization test failed: {e}")
        raise


def main():
    """Run all tests."""
    print("=" * 60)
    print("BOUNDARY-PHASE PERSISTENCE TEST - CIRCUIT VALIDATION")
    print("=" * 60)

    try:
        test_circuit_construction()
        test_simulator_execution()
        test_phase_analysis()
        test_visualization_generation()

        print("\n" + "=" * 60)
        print("✓ ALL TESTS PASSED")
        print("Circuits are ready for IBM Quantum hardware execution")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ TEST FAILED: {e}")
        raise


if __name__ == "__main__":
    main()
