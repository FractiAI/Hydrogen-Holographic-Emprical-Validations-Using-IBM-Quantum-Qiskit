"""
Tests for Topology Phase Persistence Suite.
"""

import pytest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from topology_phase_experiment import TopologyPhaseExperiment


class TestTopologySuite:
    """Test suite for topology experiments."""

    def test_experiment_initialization(self):
        """Test experiment initialization."""
        experiment = TopologyPhaseExperiment(num_qubits=3)
        assert experiment.num_qubits == 3
        assert 'sqrt2' in experiment.irrational_phases
        assert 'phi' in experiment.irrational_phases
        assert 'e' in experiment.irrational_phases

    def test_circuit_families_creation(self):
        """Test circuit families creation for P3."""
        experiment = TopologyPhaseExperiment(num_qubits=3)
        families = experiment.create_circuit_families()

        expected_families = ['linear_chain', 'ring', 'recursive_tree', 'grammar_closed']
        assert all(family in families for family in expected_families)

        # Each family should have 3 variants
        for family_name, circuits in families.items():
            assert len(circuits) == 3
            assert all(hasattr(circuit, 'num_qubits') for circuit in circuits)

    def test_topology_locked_circuits(self):
        """Test P1 circuit creation."""
        experiment = TopologyPhaseExperiment(num_qubits=3)
        circuits = experiment.create_topology_locked_circuits(time_steps=5)

        expected_topologies = ['recursive_fractal', 'flat_linear', 'ring_topology', 'randomized']
        assert all(topology in circuits for topology in expected_topologies)

        # All circuits should be valid
        for circuit in circuits.values():
            assert hasattr(circuit, 'num_qubits')
            assert circuit.num_qubits == 3

    def test_minimal_unit_circuits(self):
        """Test P2 circuit creation."""
        experiment = TopologyPhaseExperiment(num_qubits=3)
        circuits = experiment.create_minimal_unit_circuits()

        # Should have single-axis circuits + multi-axis control
        expected_circuits = ['single_axis_sqrt2', 'single_axis_phi', 'single_axis_e', 'multi_axis']
        assert all(circuit_name in circuits for circuit_name in expected_circuits)

    def test_grammar_superiority_circuits(self):
        """Test P4 circuit creation."""
        experiment = TopologyPhaseExperiment(num_qubits=3)
        circuits = experiment.create_grammar_superiority_circuits()

        expected_circuits = ['grammar_constrained', 'grammar_recursive', 'random_equal_depth', 'optimized_qiskit']
        assert all(circuit_name in circuits for circuit_name in expected_circuits)

    def test_peff_proxy_circuits(self):
        """Test P5 circuit creation."""
        experiment = TopologyPhaseExperiment(num_qubits=3)
        circuits = experiment.create_peff_proxy_circuits()

        expected_circuits = ['recursive_peff_candidate', 'flat_peff_control', 'random_peff_control']
        assert all(circuit_name in circuits for circuit_name in expected_circuits)


if __name__ == "__main__":
    pytest.main([__file__])


