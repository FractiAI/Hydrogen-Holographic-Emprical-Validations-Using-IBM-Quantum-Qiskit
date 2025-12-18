#!/usr/bin/env python3
"""
Execute the complete Topology Phase Persistence Suite.

Runs all five HHF predictions on IBM Quantum hardware.
"""

import sys
import os
import argparse
from pathlib import Path

# Add the src directory to the path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from topology_phase_experiment import TopologyPhaseExperiment


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description="Run Topology Phase Persistence Suite"
    )
    parser.add_argument(
        "--backend",
        type=str,
        default="ibm_kyoto",
        help="IBM Quantum backend name"
    )
    parser.add_argument(
        "--shots",
        type=int,
        default=8192,
        help="Number of measurement shots per circuit"
    )
    parser.add_argument(
        "--qubits",
        type=int,
        default=4,
        help="Number of qubits (3-5 recommended)"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="../results",
        help="Output directory for results"
    )

    args = parser.parse_args()

    print("🧬 Topology Phase Persistence Suite")
    print("Testing Five HHF Predictions on IBM Quantum Hardware")
    print("=" * 60)
    print(f"Backend: {args.backend}")
    print(f"Qubits: {args.qubits}")
    print(f"Shots: {args.shots}")
    print(f"Output: {args.output_dir}")
    print("=" * 60)

    # Create output directory
    output_path = Path(args.output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Change to output directory for relative paths
    os.chdir(output_path)

    # Initialize and run experiment
    experiment = TopologyPhaseExperiment(num_qubits=args.qubits)
    experiment.setup_ibm_quantum_backend(args.backend)

    # Execute complete suite
    results = experiment.execute_complete_suite(shots=args.shots)

    # Save results
    results_file = experiment.save_results()

    # Run analysis
    analysis = experiment.run_complete_analysis()

    # Generate visualizations
    experiment.generate_visualizations(analysis)

    # Save analysis
    import json
    from datetime import datetime
    analysis_file = f"topology_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(analysis_file, 'w') as f:
        json.dump(analysis, f, indent=2, default=str)

    # Generate academic paper
    print('📝 Generating academic paper...')
    paper_file = experiment.save_academic_paper(results, analysis)
    print(f'✓ Academic paper saved')

    print("\\n🎉 Topology Suite Complete!")
    print(f"📊 Results: {results_file}")
    print(f"📈 Analysis: {analysis_file}")
    print(f"📝 Paper: {paper_file}")
    print("📁 Figures: figures/")
    print("=" * 60)


if __name__ == "__main__":
    main()
