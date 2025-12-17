"""
Results Analysis Script for Boundary-Phase Persistence Test

Analyzes IBM Quantum hardware results and generates statistical comparisons.
"""

import json
import os
import sys
import argparse
from datetime import datetime
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from scipy import stats
from boundary_phase_experiment import BoundaryPhaseExperiment


def load_latest_results():
    """
    Load the most recent experiment results file.

    Returns:
        dict: Experiment results
    """
    # Find all result files
    result_files = [f for f in os.listdir('.') if f.startswith('boundary_phase_experiment_') and f.endswith('.json')]

    if not result_files:
        print("✗ No experiment result files found")
        print("Run the hardware experiment first: python run_hardware_experiment.py")
        sys.exit(1)

    # Get most recent file
    latest_file = max(result_files, key=lambda f: os.path.getctime(f))
    print(f"Loading results from: {latest_file}")

    with open(latest_file, 'r') as f:
        results = json.load(f)

    return results


def analyze_hardware_results(results):
    """
    Perform complete analysis of hardware experiment results.

    Args:
        results: Experiment results dictionary

    Returns:
        dict: Complete analysis results
    """
    print("Analyzing hardware results...")

    # Create experiment instance for analysis methods
    experiment = BoundaryPhaseExperiment(
        num_qubits=results['metadata']['num_qubits'],
        depth_levels=results['metadata']['depth_levels'],
        irrational_phase=results['metadata']['irrational_phase']
    )

    # Store results for analysis
    experiment.results = results

    # Run phase persistence analysis
    analysis = experiment.analyze_phase_persistence()

    # Add hardware-specific metrics
    analysis['hardware_info'] = {
        'backend': results['metadata']['backend'],
        'shots': results['metadata']['shots'],
        'execution_time': results['metadata']['timestamp']
    }

    # Calculate additional statistical significance
    analysis['significance_tests'] = perform_statistical_tests(results, analysis)

    return analysis


def perform_statistical_tests(results, analysis):
    """
    Perform additional statistical tests on the results.

    Args:
        results: Raw experiment results
        analysis: Basic analysis results

    Returns:
        dict: Statistical test results
    """
    significance_tests = {}

    time_steps = list(results['flat_circuits'].keys())

    # Extract coherence values
    flat_coherences = [analysis['coherence_metrics'][t]['flat_coherence'] for t in time_steps]
    recursive_coherences = [analysis['coherence_metrics'][t]['recursive_coherence'] for t in time_steps]

    # Test for significant differences at each time step
    significance_tests['time_step_differences'] = {}
    for t in time_steps:
        flat_counts = results['flat_circuits'][t]['counts']
        recursive_counts = results['recursive_circuits'][t]['counts']

        # Chi-square test for distribution differences
        all_keys = set(flat_counts.keys()) | set(recursive_counts.keys())
        flat_obs = [flat_counts.get(k, 0) for k in all_keys]
        recursive_obs = [recursive_counts.get(k, 0) for k in all_keys]

        try:
            chi2, p_value = stats.chisquare(recursive_obs, f_exp=flat_obs)
            significance_tests['time_step_differences'][t] = {
                'chi_square': chi2,
                'p_value': p_value,
                'significant': p_value < 0.05
            }
        except:
            significance_tests['time_step_differences'][t] = {
                'chi_square': None,
                'p_value': None,
                'significant': False
            }

    # Overall topology comparison
    flat_overall = np.mean(flat_coherences)
    recursive_overall = np.mean(recursive_coherences)
    cohens_d = (recursive_overall - flat_overall) / np.std(flat_coherences + recursive_coherences)

    significance_tests['overall_topology'] = {
        'flat_mean_coherence': flat_overall,
        'recursive_mean_coherence': recursive_overall,
        'coherence_improvement': (recursive_overall - flat_overall) / flat_overall if flat_overall > 0 else 0,
        'effect_size': cohens_d,
        'large_effect': abs(cohens_d) > 0.8
    }

    # Test for HHF prediction: non-monotonic behavior in recursive circuit
    recursive_trend = np.polyfit(range(len(recursive_coherences)), recursive_coherences, 1)[0]
    significance_tests['hhf_prediction'] = {
        'recursive_trend_slope': recursive_trend,
        'non_monotonic_observed': analysis['statistical_tests']['recursive_circuit_monotonic']['is_monotonic'] == False,
        'topology_resilience': analysis['statistical_tests']['topology_difference_significant']
    }

    return significance_tests


def generate_comprehensive_visualizations(results, analysis, output_file=None):
    """
    Generate comprehensive visualization suite.

    Args:
        results: Raw experiment results
        analysis: Analysis results
        output_file: Optional output file path (default: boundary_phase_hardware_analysis.png)
    """
    print("Generating comprehensive visualizations...")

    if output_file is None:
        output_file = 'boundary_phase_hardware_analysis.png'

    time_steps = list(results['flat_circuits'].keys())

    # Data extraction
    flat_coherences = [analysis['coherence_metrics'][t]['flat_coherence'] for t in time_steps]
    recursive_coherences = [analysis['coherence_metrics'][t]['recursive_coherence'] for t in time_steps]
    coherence_ratios = [analysis['coherence_metrics'][t]['coherence_ratio'] for t in time_steps]

    # Create figure with subplots
    fig = plt.figure(figsize=(16, 12))

    # 1. Main coherence comparison
    plt.subplot(2, 3, 1)
    plt.plot(time_steps, flat_coherences, 'bo-', label='Flat Circuit', linewidth=3, markersize=10, alpha=0.8)
    plt.plot(time_steps, recursive_coherences, 'ro-', label='Recursive Circuit', linewidth=3, markersize=10, alpha=0.8)
    plt.xlabel('Time Steps', fontsize=12)
    plt.ylabel('Phase Coherence', fontsize=12)
    plt.title('Phase Coherence: Flat vs Recursive Circuits\n(Hardware Results)', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(time_steps)

    # 2. Coherence ratio with significance
    plt.subplot(2, 3, 2)
    colors = ['green' if analysis['significance_tests']['time_step_differences'][t]['significant'] else 'orange'
              for t in time_steps]
    bars = plt.bar(time_steps, coherence_ratios, color=colors, alpha=0.7)
    plt.axhline(y=1.0, color='k', linestyle='--', alpha=0.8, linewidth=2, label='Equal Performance')
    plt.xlabel('Time Steps', fontsize=12)
    plt.ylabel('Coherence Ratio (Recursive/Flat)', fontsize=12)
    plt.title('Topology-Dependent Resilience\n(Green: Significant Difference)', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.xticks(time_steps)

    # Add value labels on bars
    for bar, ratio in zip(bars, coherence_ratios):
        plt.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.02,
                '.3f', ha='center', va='bottom', fontsize=10)

    # 3. Statistical significance matrix
    plt.subplot(2, 3, 3)
    significance_matrix = np.array([[analysis['significance_tests']['time_step_differences'][t]['p_value'] for t in time_steps]])
    im = plt.imshow(significance_matrix, cmap='RdYlGn_r', aspect='auto', vmin=0, vmax=0.1)
    plt.colorbar(im, label='p-value')
    plt.xlabel('Time Steps', fontsize=12)
    plt.ylabel('Circuit Type', fontsize=12)
    plt.title('Statistical Significance\n(p-values)', fontsize=14, fontweight='bold')
    plt.yticks([0], ['Recursive vs Flat'])
    plt.xticks(range(len(time_steps)), time_steps)

    # Add significance markers
    for i, t in enumerate(time_steps):
        p_val = analysis['significance_tests']['time_step_differences'][t]['p_value']
        if p_val is not None and p_val < 0.05:
            plt.text(i, 0, '*', ha='center', va='center', fontsize=20, color='white', fontweight='bold')

    # 4. Circuit complexity comparison
    plt.subplot(2, 3, 4)
    flat_depths = [results['flat_circuits'][t]['circuit_depth'] for t in time_steps]
    recursive_depths = [results['recursive_circuits'][t]['circuit_depth'] for t in time_steps]

    x = np.arange(len(time_steps))
    width = 0.35

    plt.bar(x - width/2, flat_depths, width, label='Flat Circuit', alpha=0.8, color='blue')
    plt.bar(x + width/2, recursive_depths, width, label='Recursive Circuit', alpha=0.8, color='red')

    plt.xlabel('Time Steps', fontsize=12)
    plt.ylabel('Circuit Depth', fontsize=12)
    plt.title('Circuit Complexity Comparison', fontsize=14, fontweight='bold')
    plt.legend(fontsize=11)
    plt.xticks(x, time_steps)
    plt.grid(True, alpha=0.3, axis='y')

    # 5. HHF Hypothesis Testing
    plt.subplot(2, 3, 5)
    monotonic_labels = ['Monotonic' if analysis['statistical_tests']['flat_circuit_monotonic']['is_monotonic'] else 'Non-Monotonic',
                       'Monotonic' if analysis['statistical_tests']['recursive_circuit_monotonic']['is_monotonic'] else 'Non-Monotonic']

    r_squared_values = [analysis['statistical_tests']['flat_circuit_monotonic']['r_squared'],
                       analysis['statistical_tests']['recursive_circuit_monotonic']['r_squared']]

    bars = plt.bar(['Flat', 'Recursive'], r_squared_values, color=['blue', 'red'], alpha=0.7)
    plt.ylabel('Exponential Fit R²', fontsize=12)
    plt.title('Circuit Topology Monotonicity\nHHF Prediction Test', fontsize=14, fontweight='bold')
    plt.ylim(0, 1)
    plt.grid(True, alpha=0.3, axis='y')

    # Add value labels
    for bar, label, r2 in zip(bars, monotonic_labels, r_squared_values):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.02,
                f'{label}\nR²={r2:.3f}', ha='center', va='bottom', fontsize=10)

    # 6. Effect size and overall comparison
    plt.subplot(2, 3, 6)
    overall = analysis['significance_tests']['overall_topology']

    metrics = ['Coherence\nImprovement', 'Effect\nSize', 'Non-monotonic\nPoints']
    values = [overall['coherence_improvement'],
              overall['effect_size'],
              len(analysis['topology_comparison']['non_monotonic_points'])]

    colors = ['green' if v > 0 else 'red' for v in values[:2]] + ['orange']
    bars = plt.bar(metrics, values, color=colors, alpha=0.7)

    plt.ylabel('Value', fontsize=12)
    plt.title('Overall HHF Hypothesis Support', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3, axis='y')
    plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)

    # Add value labels
    for bar, val in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 0.01 if val >= 0 else bar.get_height() - 0.03,
                '.3f', ha='center',
                va='bottom' if val >= 0 else 'top', fontsize=10)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()  # Close the figure to free memory

    print(f"✓ Comprehensive visualizations saved to {output_file}")


def generate_summary_report(results, analysis):
    """
    Generate a comprehensive summary report.

    Args:
        results: Raw experiment results
        analysis: Analysis results
    """
    print("Generating summary report...")

    report = f"""
{'='*100}
BOUNDARY-PHASE PERSISTENCE TEST - HARDWARE ANALYSIS REPORT
{'='*100}

EXECUTION DETAILS
{'-'*50}
Backend: {results['metadata']['backend']}
Execution Time: {results['metadata']['timestamp']}
Shots per Circuit: {results['metadata']['shots']}
Irrational Phase: √2 ≈ {results['metadata']['irrational_phase']:.6f}
Circuit Qubits: {results['metadata']['num_qubits']}
Recursion Depth: {results['metadata']['depth_levels']}

HYPOTHESIS TESTING RESULTS
{'-'*50}
HHF Prediction: Recursive circuits show non-monotonic coherence behavior on hardware

"""

    # Add coherence comparison
    time_steps = list(results['flat_circuits'].keys())
    report += "PHASE COHERENCE COMPARISON:\n"
    report += "Time | Flat Coherence | Recursive Coherence | Ratio | Significant\n"
    report += "-----|---------------|---------------------|-------|------------\n"

    for t in time_steps:
        flat_coh = analysis['coherence_metrics'][t]['flat_coherence']
        rec_coh = analysis['coherence_metrics'][t]['recursive_coherence']
        ratio = analysis['coherence_metrics'][t]['coherence_ratio']
        sig = "YES" if analysis['significance_tests']['time_step_differences'][t]['significant'] else "NO"
        report += ".3f"

    # Add statistical summary
    overall = analysis['significance_tests']['overall_topology']
    report += f"""

STATISTICAL SUMMARY:
{'-'*30}
Flat Circuit Monotonic: {analysis['statistical_tests']['flat_circuit_monotonic']['is_monotonic']}
Recursive Circuit Monotonic: {analysis['statistical_tests']['recursive_circuit_monotonic']['is_monotonic']}
Topology Difference Significant: {analysis['statistical_tests']['topology_difference_significant']}
Overall Coherence Improvement: {overall['coherence_improvement']:.1%}
Effect Size (Cohen's d): {overall['effect_size']:.3f}
Non-monotonic Points: {len(analysis['topology_comparison']['non_monotonic_points'])}

HHF HYPOTHESIS EVALUATION:
{'-'*30}
Prediction: {'SUPPORTED' if not analysis['statistical_tests']['recursive_circuit_monotonic']['is_monotonic'] else 'NOT SUPPORTED'}
Topology Resilience: {'EVIDENCE FOUND' if analysis['statistical_tests']['topology_difference_significant'] else 'NO EVIDENCE'}
Large Effect Size: {'YES' if overall['large_effect'] else 'NO'}

CONCLUSION:
{'-'*30}
"""

    if (not analysis['statistical_tests']['recursive_circuit_monotonic']['is_monotonic'] and
        analysis['statistical_tests']['topology_difference_significant']):
        report += "PRELIMINARY EVIDENCE supports HHF predictions of holographic phase grammar on quantum hardware."
    else:
        report += "NO EVIDENCE found for HHF predictions in this experimental run."

    report += f"""

{'='*100}
Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*100}
"""

    with open('boundary_phase_analysis_report.txt', 'w') as f:
        f.write(report)

    print("✓ Summary report saved to boundary_phase_analysis_report.txt")
    print("\n" + report)


def main():
    """Main analysis function."""
    parser = argparse.ArgumentParser(
        description="Analyze Boundary-Phase Persistence Test Results"
    )
    parser.add_argument(
        "--results-file",
        type=str,
        default=None,
        help="Specific results file to analyze (default: latest)"
    )

    args = parser.parse_args()

    print("Boundary-Phase Persistence Test - Results Analysis")
    print("=" * 60)

    # Load results
    if args.results_file:
        if not os.path.exists(args.results_file):
            print(f"✗ Results file not found: {args.results_file}")
            sys.exit(1)
        with open(args.results_file, 'r') as f:
            results = json.load(f)
    else:
        results = load_latest_results()

    # Perform analysis
    analysis = analyze_hardware_results(results)

    # Generate outputs
    generate_comprehensive_visualizations(results, analysis)
    generate_summary_report(results, analysis)

    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("Files generated:")
    print("- boundary_phase_hardware_analysis.png (visualizations)")
    print("- boundary_phase_analysis_report.txt (summary report)")
    print("=" * 60)


if __name__ == "__main__":
    main()
