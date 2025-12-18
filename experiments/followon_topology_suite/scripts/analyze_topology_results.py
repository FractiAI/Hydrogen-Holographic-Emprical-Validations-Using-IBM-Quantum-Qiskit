#!/usr/bin/env python3
"""
Analyze Topology Phase Persistence Suite Results.

Loads experimental results and generates comprehensive analysis.
"""

import sys
import os
import json
import argparse
from pathlib import Path
import matplotlib.pyplot as plt

# Add the src directory to the path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from topology_phase_experiment import TopologyPhaseExperiment


def main():
    """Main analysis function."""
    parser = argparse.ArgumentParser(
        description="Analyze Topology Suite Results"
    )
    parser.add_argument(
        "--results-file",
        type=str,
        help="Path to results JSON file"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default=".",
        help="Output directory for analysis"
    )

    args = parser.parse_args()

    if not args.results_file:
        # Find the most recent results file
        results_files = list(Path(".").glob("topology_suite_results_*.json"))
        if not results_files:
            print("❌ No results files found. Run the experiment first.")
            sys.exit(1)
        args.results_file = max(results_files, key=lambda f: f.stat().st_mtime)

    print(f"📊 Analyzing Topology Suite Results: {args.results_file}")

    # Load results
    with open(args.results_file, 'r') as f:
        results = json.load(f)

    # Create experiment instance for analysis
    experiment = TopologyPhaseExperiment(num_qubits=results['metadata']['num_qubits'])
    experiment.results = results

    # Run complete analysis
    analysis = experiment.run_complete_analysis()

    # Generate visualizations
    experiment.generate_visualizations(analysis)

    # Save analysis
    import datetime
    analysis_file = f"topology_analysis_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(analysis_file, 'w') as f:
        json.dump(analysis, f, indent=2, default=str)

    # Generate summary report
    summary = generate_summary_report(results, analysis)
    summary_file = "topology_summary_report.txt"
    with open(summary_file, 'w') as f:
        f.write(summary)

    print("
✅ Analysis Complete!"    print(f"📈 Analysis: {analysis_file}")
    print(f"📝 Summary: {summary_file}")
    print("📁 Figures: figures/")
    print("=" * 60)

    # Print key findings
    print_key_findings(analysis)


def generate_summary_report(results, analysis):
    """Generate comprehensive summary report."""
    report = f"""
TOPOLOGY PHASE PERSISTENCE SUITE - ANALYSIS REPORT
{'='*60}

EXECUTION SUMMARY
{'-'*30}
Timestamp: {results['metadata']['timestamp']}
Backend: {results['metadata']['backend']}
Qubits: {results['metadata']['num_qubits']}
Shots per circuit: {results['metadata']['shots']}
Irrational phases: {list(results['metadata']['irrational_phases'].keys())}

PREDICTION RESULTS
{'-'*30}
"""

    # P1: Topology-Locked Phase Frequencies
    p1_analysis = analysis['P1_spectral_analysis']
    report += "\nP1 - Topology-Locked Phase Frequencies:\n"
    for topology, data in p1_analysis.items():
        dominant_freqs = len(data['dominant_frequencies'])
        report += f"  {topology}: {dominant_freqs} dominant frequencies\n"

    # P2: Minimal Unit Advantage
    p2_analysis = analysis['P2_coherence_analysis']
    report += "\nP2 - Minimal Hydrogen-Analog Unit Advantage:\n"
    for circuit, data in p2_analysis.items():
        if data['decay_rate'] is not None:
            report += ".4f"
        else:
            report += f"  {circuit}: Unable to fit decay model\n"

    # P3: Circuit Families
    p3_analysis = analysis['P3_family_clustering']
    explained_var = p3_analysis['explained_variance']
    report += "\nP3 - Circuit Chemical Families:\n"
    report += f"  PCA explained variance: {explained_var[0]:.1%} (PC1), {explained_var[1]:.1%} (PC2)\n"

    # P4: Grammar Superiority
    p4_analysis = analysis['P4_grammar_comparison']
    report += "\nP4 - Grammar-Constrained Superiority:\n"
    for circuit, data in p4_analysis.items():
        report += ".3f"

    # P5: PEFF Proxy
    p5_analysis = analysis['P5_peff_analysis']
    report += "\nP5 - Positive Coherence Yield Regimes:\n"
    for circuit, data in p5_analysis.items():
        max_peff = data['max_peff']
        positive_regimes = data['positive_regimes']
        report += ".3f"

    report += f"""

CONCLUSIONS
{'-'*30}
This analysis provides empirical data for testing five HHF predictions
regarding topology-dependent phase persistence in quantum circuits.

Key findings should be interpreted in the context of:
- Hardware noise characteristics
- Transpilation effects
- Statistical significance thresholds
- Null hypothesis testing requirements

For complete results and figures, see the generated analysis files.

{'='*60}
Report generated: {results['metadata']['timestamp']}
{'='*60}
"""

    return report


def print_key_findings(analysis):
    """Print key findings from the analysis."""
    print("\n🔍 KEY FINDINGS SUMMARY")
    print("-" * 40)

    # P1 Findings
    p1_data = analysis['P1_spectral_analysis']
    recursive_freqs = len(p1_data['recursive_fractal']['dominant_frequencies'])
    flat_freqs = len(p1_data['flat_linear']['dominant_frequencies'])
    print(f"P1 Spectral: Recursive ({recursive_freqs}) vs Flat ({flat_freqs}) dominant frequencies")

    # P2 Findings
    p2_data = analysis['P2_coherence_analysis']
    single_axis_rates = [d['decay_rate'] for c, d in p2_data.items()
                        if c.startswith('single_axis') and d['decay_rate'] is not None]
    multi_axis_rate = p2_data.get('multi_axis', {}).get('decay_rate')

    if single_axis_rates and multi_axis_rate is not None:
        avg_single = sum(single_axis_rates) / len(single_axis_rates)
        ratio = multi_axis_rate / avg_single if avg_single > 0 else 0
        print(".3f")

    # P4 Findings
    p4_data = analysis['P4_grammar_comparison']
    grammar_coherence = p4_data.get('grammar_constrained', {}).get('coherence', 0)
    random_coherence = p4_data.get('random_equal_depth', {}).get('coherence', 0)

    if grammar_coherence > 0 and random_coherence > 0:
        advantage = ((grammar_coherence - random_coherence) / random_coherence) * 100
        print(".1f")

    # P5 Findings
    p5_data = analysis['P5_peff_analysis']
    recursive_peff = p5_data.get('recursive_peff_candidate', {}).get('max_peff', 0)
    if recursive_peff > 0:
        print(f"P5 PEFF: Recursive circuit shows positive yield (max PEFF: {recursive_peff:.3f})")

    print("\n📋 All results saved to analysis files for detailed review.")


if __name__ == "__main__":
    main()


