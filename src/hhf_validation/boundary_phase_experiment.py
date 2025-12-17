"""
Boundary-Phase Persistence Test in Recursive Quantum Circuits

Hydrogen Holographic Fractal (HHF) Hypothesis Testing:
Recursive quantum phase circuits exhibit non-monotonic coherence behavior
on physical quantum hardware, suppressed in classical simulation.

This experiment tests whether recursive (fractal-embedded) phase circuits
show statistically significant deviations from monotonic exponential decay
on IBM Quantum hardware, relative to flat control circuits.
"""

import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_ibm_runtime import QiskitRuntimeService, EstimatorV2 as Estimator
from qiskit.quantum_info import SparsePauliOp
import json
import os
from datetime import datetime
import pandas as pd
from scipy import stats


class BoundaryPhaseExperiment:
    """
    Implements the Boundary-Phase Persistence Test in Recursive Quantum Circuits.

    Tests HHF prediction: Recursive phase circuits show non-monotonic coherence
    behavior on physical quantum hardware only.
    """

    def __init__(self, num_qubits=3, depth_levels=3, irrational_phase=np.sqrt(2)):
        """
        Initialize experiment parameters.

        Args:
            num_qubits: Number of qubits in the circuit
            depth_levels: Recursion depth for fractal embedding
            irrational_phase: Irrational phase parameter (default: √2)
        """
        self.num_qubits = num_qubits
        self.depth_levels = depth_levels
        self.phi = irrational_phase  # √2 for irrational phase relationships
        self.backend = None
        self.results = {}

    def create_flat_phase_circuit(self, time_steps=10):
        """
        Create flat phase control circuit.

        A linear sequence of phase gates applied to all qubits,
        parameterized by irrational phase √2.

        Args:
            time_steps: Number of phase application steps

        Returns:
            QuantumCircuit: Flat phase circuit
        """
        qc = QuantumCircuit(self.num_qubits, self.num_qubits)

        # Initialize in superposition
        for i in range(self.num_qubits):
            qc.h(i)

        # Apply phase gates in flat topology
        for t in range(time_steps):
            for i in range(self.num_qubits):
                # Phase gate with irrational parameter
                qc.p(self.phi * (t + 1), i)

                # Add controlled phase for cross-talk
                if i < self.num_qubits - 1:
                    qc.cp(self.phi * (t + 1) * 0.5, i, i + 1)

        # Measurement
        qc.measure_all()

        return qc

    def create_recursive_phase_circuit(self, depth=0, max_depth=3, time_steps=10):
        """
        Create recursive (self-embedded) phase circuit.

        Implements fractal embedding where smaller circuit structures
        are recursively embedded within larger ones.

        Args:
            depth: Current recursion depth
            max_depth: Maximum recursion depth
            time_steps: Number of phase application steps

        Returns:
            QuantumCircuit: Recursive phase circuit
        """
        if depth >= max_depth:
            # Base case: simple phase gate
            qc = QuantumCircuit(self.num_qubits, self.num_qubits)
            for i in range(self.num_qubits):
                qc.p(self.phi, i)
            return qc

        # Recursive case: embed smaller circuits
        qc = QuantumCircuit(self.num_qubits, self.num_qubits)

        # Initialize superposition at each level
        for i in range(self.num_qubits):
            qc.h(i)

        # Apply fractal phase structure
        for t in range(time_steps):
            # Main level phase application with depth-dependent scaling
            for i in range(self.num_qubits):
                qc.p(self.phi * (depth + 1) * (t + 1), i)

            # Recursive embedding: apply smaller circuits to subsets
            if depth < max_depth - 1:
                # Embed on first half of qubits
                sub_circuit = self.create_recursive_phase_circuit(depth + 1, max_depth, max(1, time_steps // 2))
                qc.compose(sub_circuit, qubits=range(min(self.num_qubits, sub_circuit.num_qubits)), inplace=True)

                # Embed on second half with different phase scaling
                if self.num_qubits > 1:
                    # Create a circuit for the second half
                    second_half_size = max(1, self.num_qubits - self.num_qubits//2)
                    qc2 = QuantumCircuit(second_half_size, second_half_size)
                    # Create modified subcircuit with phase offset
                    for i in range(second_half_size):
                        qc2.p(self.phi * (depth + 1.5) * (t + 1), i)  # Phase offset via parameter
                    qc.compose(qc2, qubits=range(self.num_qubits//2, self.num_qubits), inplace=True)

            # Cross-resonance between recursive levels
            for i in range(self.num_qubits - 1):
                qc.cp(self.phi * (depth + 1) * 0.25, i, i + 1)

        # Final measurement
        if depth == 0:  # Only measure at top level
            qc.measure_all()

        return qc

    def setup_ibm_quantum_backend(self, backend_name="ibm_kyoto"):
        """
        Set up IBM Quantum backend for hardware execution.

        Args:
            backend_name: Name of IBM Quantum backend
        """
        try:
            service = QiskitRuntimeService()
            self.backend = service.backend(backend_name)
            print(f"Connected to IBM Quantum backend: {backend_name}")
            print(f"Backend status: {self.backend.status()}")
        except Exception as e:
            print(f"Error connecting to IBM Quantum: {e}")
            print("Falling back to simulator for testing")
            self.backend = AerSimulator()

    def run_experiment(self, shots=8192, time_steps_range=range(5, 21, 5)):
        """
        Execute the complete experiment on quantum hardware.

        Args:
            shots: Number of measurement shots
            time_steps_range: Range of time steps to test
        """
        if self.backend is None:
            self.setup_ibm_quantum_backend()

        results = {
            'flat_circuits': {},
            'recursive_circuits': {},
            'metadata': {
                'timestamp': datetime.now().isoformat(),
                'backend': str(self.backend),
                'shots': shots,
                'irrational_phase': float(self.phi),
                'num_qubits': self.num_qubits,
                'depth_levels': self.depth_levels
            }
        }

        print("Running Boundary-Phase Persistence Experiment...")

        for time_steps in time_steps_range:
            print(f"Time steps: {time_steps}")

            # Create circuits
            flat_circuit = self.create_flat_phase_circuit(time_steps)
            recursive_circuit = self.create_recursive_phase_circuit(0, self.depth_levels, time_steps)

            # Transpile for backend
            flat_transpiled = transpile(flat_circuit, self.backend)
            recursive_transpiled = transpile(recursive_circuit, self.backend)

            print(f"Flat circuit depth: {flat_transpiled.depth()}")
            print(f"Recursive circuit depth: {recursive_transpiled.depth()}")

            # Execute on hardware
            print("Executing flat circuit...")
            flat_job = self.backend.run(flat_transpiled, shots=shots)
            flat_result = flat_job.result()

            print("Executing recursive circuit...")
            recursive_job = self.backend.run(recursive_transpiled, shots=shots)
            recursive_result = recursive_job.result()

            # Store results
            results['flat_circuits'][time_steps] = {
                'counts': flat_result.get_counts(),
                'circuit_depth': flat_transpiled.depth(),
                'gate_count': sum(len(inst.qubits) for inst in flat_transpiled.data)
            }

            results['recursive_circuits'][time_steps] = {
                'counts': recursive_result.get_counts(),
                'circuit_depth': recursive_transpiled.depth(),
                'gate_count': sum(len(inst.qubits) for inst in recursive_transpiled.data)
            }

        self.results = results
        self.save_results()
        return results

    def analyze_phase_persistence(self):
        """
        Analyze measurement distributions for non-monotonic behavior.

        Returns:
            dict: Analysis results including statistical tests
        """
        if not self.results:
            raise ValueError("No experiment results available. Run experiment first.")

        analysis = {
            'coherence_metrics': {},
            'statistical_tests': {},
            'topology_comparison': {}
        }

        time_steps = list(self.results['flat_circuits'].keys())

        # Extract coherence metrics for each time step
        for t in time_steps:
            flat_counts = self.results['flat_circuits'][t]['counts']
            recursive_counts = self.results['recursive_circuits'][t]['counts']

            # Calculate phase coherence (probability of |00...0> state)
            flat_coherence = flat_counts.get('0' * self.num_qubits, 0) / sum(flat_counts.values())
            recursive_coherence = recursive_counts.get('0' * self.num_qubits, 0) / sum(recursive_counts.values())

            analysis['coherence_metrics'][t] = {
                'flat_coherence': flat_coherence,
                'recursive_coherence': recursive_coherence,
                'coherence_ratio': recursive_coherence / flat_coherence if flat_coherence > 0 else 0
            }

        # Test for non-monotonic behavior
        flat_coherences = [analysis['coherence_metrics'][t]['flat_coherence'] for t in time_steps]
        recursive_coherences = [analysis['coherence_metrics'][t]['recursive_coherence'] for t in time_steps]

        # Statistical tests for monotonicity
        flat_monotonic = self.test_monotonic_decay(flat_coherences)
        recursive_monotonic = self.test_monotonic_decay(recursive_coherences)

        analysis['statistical_tests'] = {
            'flat_circuit_monotonic': flat_monotonic,
            'recursive_circuit_monotonic': recursive_monotonic,
            'topology_difference_significant': self.compare_topologies(flat_coherences, recursive_coherences)
        }

        # Identify non-monotonic deviations
        analysis['topology_comparison'] = {
            'max_deviation_ratio': max([analysis['coherence_metrics'][t]['coherence_ratio'] for t in time_steps]),
            'min_deviation_ratio': min([analysis['coherence_metrics'][t]['coherence_ratio'] for t in time_steps]),
            'non_monotonic_points': self.identify_non_monotonic_points(recursive_coherences)
        }

        return analysis

    def test_monotonic_decay(self, coherence_values, alpha=0.05):
        """
        Test if coherence values exhibit monotonic exponential decay.

        Args:
            coherence_values: List of coherence measurements
            alpha: Significance level

        Returns:
            dict: Test results
        """
        # Fit exponential decay model
        x = np.arange(len(coherence_values))
        try:
            # Simple exponential fit: y = a * exp(-b * x)
            from scipy.optimize import curve_fit

            def exp_decay(x, a, b):
                return a * np.exp(-b * x)

            params, covariance = curve_fit(exp_decay, x, coherence_values, p0=[1, 0.1])
            fitted_values = exp_decay(x, *params)

            # Calculate residuals and test for monotonicity
            residuals = np.array(coherence_values) - fitted_values
            monotonic_r_squared = 1 - np.var(residuals) / np.var(coherence_values)

            # Test if residuals are randomly distributed (good fit)
            # vs showing systematic deviation (non-monotonic)
            from scipy.stats import shapiro
            _, normality_p = shapiro(residuals)

            return {
                'is_monotonic': normality_p > alpha and monotonic_r_squared > 0.7,
                'r_squared': monotonic_r_squared,
                'normality_p': normality_p,
                'exp_params': params.tolist()
            }
        except:
            return {
                'is_monotonic': False,
                'r_squared': 0,
                'normality_p': 0,
                'exp_params': [0, 0]
            }

    def compare_topologies(self, flat_values, recursive_values):
        """
        Compare flat vs recursive circuit topologies.

        Returns:
            bool: Whether topologies show statistically significant differences
        """
        try:
            # Mann-Whitney U test for difference in distributions
            statistic, p_value = stats.mannwhitneyu(flat_values, recursive_values, alternative='two-sided')
            return p_value < 0.05  # Significant difference
        except:
            return False

    def identify_non_monotonic_points(self, values):
        """
        Identify points where coherence shows non-monotonic behavior.

        Args:
            values: List of coherence values

        Returns:
            list: Indices of non-monotonic points
        """
        non_monotonic = []
        for i in range(1, len(values) - 1):
            # Check for local maxima or minima (deviation from decay trend)
            if values[i] > values[i-1] and values[i] > values[i+1]:
                non_monotonic.append(i)  # Local maximum
            elif values[i] < values[i-1] and values[i] < values[i+1]:
                non_monotonic.append(i)  # Local minimum
        return non_monotonic

    def save_results(self, filename=None):
        """
        Save experiment results to JSON file.

        Args:
            filename: Output filename
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"boundary_phase_experiment_{timestamp}.json"

        # Convert results to JSON-serializable format
        serializable_results = self.results.copy()

        with open(filename, 'w') as f:
            json.dump(serializable_results, f, indent=2, default=str)

        print(f"Results saved to {filename}")

    def generate_visualizations(self, analysis_results):
        """
        Generate figures comparing flat vs recursive circuit outputs.

        Args:
            analysis_results: Results from analyze_phase_persistence()
        """
        time_steps = list(analysis_results['coherence_metrics'].keys())

        # Figure 1: Coherence comparison
        plt.figure(figsize=(12, 8))

        flat_coherences = [analysis_results['coherence_metrics'][t]['flat_coherence'] for t in time_steps]
        recursive_coherences = [analysis_results['coherence_metrics'][t]['recursive_coherence'] for t in time_steps]

        plt.subplot(2, 2, 1)
        plt.plot(time_steps, flat_coherences, 'bo-', label='Flat Circuit', linewidth=2, markersize=8)
        plt.plot(time_steps, recursive_coherences, 'ro-', label='Recursive Circuit', linewidth=2, markersize=8)
        plt.xlabel('Time Steps')
        plt.ylabel('Phase Coherence')
        plt.title('Phase Coherence: Flat vs Recursive Circuits')
        plt.legend()
        plt.grid(True, alpha=0.3)

        # Figure 2: Coherence ratio
        plt.subplot(2, 2, 2)
        ratios = [analysis_results['coherence_metrics'][t]['coherence_ratio'] for t in time_steps]
        plt.plot(time_steps, ratios, 'go-', linewidth=2, markersize=8)
        plt.axhline(y=1.0, color='k', linestyle='--', alpha=0.5, label='Equal Performance')
        plt.xlabel('Time Steps')
        plt.ylabel('Coherence Ratio (Recursive/Flat)')
        plt.title('Topology-Dependent Resilience')
        plt.legend()
        plt.grid(True, alpha=0.3)

        # Figure 3: Statistical significance
        plt.subplot(2, 2, 3)
        monotonic_labels = ['Monotonic' if analysis_results['statistical_tests']['flat_circuit_monotonic']['is_monotonic'] else 'Non-Monotonic',
                           'Monotonic' if analysis_results['statistical_tests']['recursive_circuit_monotonic']['is_monotonic'] else 'Non-Monotonic']
        r_squared_values = [analysis_results['statistical_tests']['flat_circuit_monotonic']['r_squared'],
                           analysis_results['statistical_tests']['recursive_circuit_monotonic']['r_squared']]

        bars = plt.bar(['Flat', 'Recursive'], r_squared_values, color=['blue', 'red'], alpha=0.7)
        plt.ylabel('Exponential Fit R²')
        plt.title('Circuit Topology Monotonicity')
        plt.ylim(0, 1)

        # Add value labels on bars
        for bar, label in zip(bars, monotonic_labels):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                    f'{label}\nR²={height:.3f}', ha='center', va='bottom')

        # Figure 4: Non-monotonic points
        plt.subplot(2, 2, 4)
        non_monotonic_points = analysis_results['topology_comparison']['non_monotonic_points']
        plt.plot(time_steps, recursive_coherences, 'ro-', linewidth=2, markersize=8)

        if non_monotonic_points:
            for point in non_monotonic_points:
                plt.plot(time_steps[point], recursive_coherences[point], 'ko',
                        markersize=12, markerfacecolor='yellow', markeredgecolor='black', linewidth=2)

        plt.xlabel('Time Steps')
        plt.ylabel('Recursive Circuit Coherence')
        plt.title('Non-Monotonic Deviations (Yellow markers)')
        plt.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.savefig('boundary_phase_experiment_results.png', dpi=300, bbox_inches='tight')
        plt.close()  # Close the figure to free memory

        print("Visualizations saved to boundary_phase_experiment_results.png")


def main():
    """
    Main execution function for the Boundary-Phase Persistence Test.
    """
    print("=" * 80)
    print("BOUNDARY-PHASE PERSISTENCE TEST IN RECURSIVE QUANTUM CIRCUITS")
    print("Hydrogen Holographic Fractal (HHF) Hypothesis Testing")
    print("=" * 80)

    # Initialize experiment
    experiment = BoundaryPhaseExperiment(num_qubits=3, depth_levels=3, irrational_phase=np.sqrt(2))

    # Run experiment on IBM Quantum hardware
    print("\nSetting up IBM Quantum backend...")
    experiment.setup_ibm_quantum_backend()

    print("\nExecuting experiment...")
    results = experiment.run_experiment(shots=8192, time_steps_range=range(5, 21, 5))

    print("\nAnalyzing results...")
    analysis = experiment.analyze_phase_persistence()

    print("\nGenerating visualizations...")
    experiment.generate_visualizations(analysis)

    # Print summary
    print("\n" + "=" * 80)
    print("EXPERIMENT SUMMARY")
    print("=" * 80)

    print(f"Backend: {results['metadata']['backend']}")
    print(f"Total shots per circuit: {results['metadata']['shots']}")
    print(f"Irrational phase parameter: √2 ≈ {np.sqrt(2):.6f}")

    print(f"\nStatistical Tests:")
    print(f"Flat circuit monotonic decay: {analysis['statistical_tests']['flat_circuit_monotonic']['is_monotonic']}")
    print(f"Recursive circuit monotonic decay: {analysis['statistical_tests']['recursive_circuit_monotonic']['is_monotonic']}")
    print(f"Topology difference significant: {analysis['statistical_tests']['topology_difference_significant']}")

    print(f"\nTopology Comparison:")
    print(f"Max coherence ratio (Recursive/Flat): {analysis['topology_comparison']['max_deviation_ratio']:.3f}")
    print(f"Min coherence ratio (Recursive/Flat): {analysis['topology_comparison']['min_deviation_ratio']:.3f}")
    print(f"Non-monotonic points in recursive circuit: {len(analysis['topology_comparison']['non_monotonic_points'])}")

    print("\n" + "=" * 80)
    print("EMPIRICAL RESULTS COMPLETE")
    print("See boundary_phase_experiment_results.png for visualizations")
    print("=" * 80)


if __name__ == "__main__":
    main()
