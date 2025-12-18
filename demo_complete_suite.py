#!/usr/bin/env python3
"""
Complete HHF Validation Suite Demo

Demonstrates the full HHF validation framework including:
- Boundary Phase Persistence Test (Original)
- Topology Phase Persistence Suite (5 Advanced Predictions)
- Real IBM Quantum Hardware Execution
- Comprehensive Analysis and Reporting

Usage:
    python demo_complete_suite.py --backend ibm_kyoto --shots 8192
"""

import sys
import os
import argparse

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from hhf_validation.boundary_phase_experiment import BoundaryPhaseExperiment


def main():
    """Run the complete HHF validation suite demo."""
    parser = argparse.ArgumentParser(
        description="Complete HHF Validation Suite Demo - Real IBM Quantum Hardware"
    )
    parser.add_argument(
        "--backend",
        type=str,
        default="ibm_kyoto",
        help="IBM Quantum backend name (default: ibm_kyoto)"
    )
    parser.add_argument(
        "--shots",
        type=int,
        default=8192,
        help="Shots per circuit (default: 8192)"
    )
    parser.add_argument(
        "--qubits",
        type=int,
        default=3,
        help="Number of qubits (default: 3)"
    )

    args = parser.parse_args()

    print("🎯 COMPLETE HHF VALIDATION SUITE DEMO")
    print("=" * 80)
    print(f"🎯 Hardware Backend: {args.backend} (REAL QUANTUM)")
    print(f"⚛️  Qubits: {args.qubits}")
    print(f"🎯 Shots per circuit: {args.shots}")
    print()

    # Initialize experiment
    experiment = BoundaryPhaseExperiment(num_qubits=args.qubits)

    # Setup real IBM Quantum hardware
    print("📡 Setting up real IBM Quantum hardware connection...")
    try:
        experiment.setup_ibm_quantum_backend(args.backend)
        print(f"✓ Connected to: {experiment.backend.name}")
        print(f"  Operational: {'Yes' if experiment.backend.status().operational else 'No'}")
        print(f"  Pending jobs: {experiment.backend.status().pending_jobs}")
        print(f"  Max shots: {experiment.backend.configuration().max_shots}")
    except Exception as e:
        print(f"❌ Hardware setup failed: {e}")
        print("💡 Make sure:")
        print("   1. IBM_QUANTUM_API_TOKEN environment variable is set")
        print("   2. Token has access to real hardware")
        print("   3. Backend name is correct")
        return

    print("\\n🚀 EXECUTING COMPLETE HHF VALIDATION SUITE...")
    print("This will run:")
    print("  1. Boundary Phase Persistence Test (Original HHF)")
    print("  2. Topology Phase Persistence Suite (5 Advanced Predictions)")
    print("  3. Complete statistical analysis")
    print("  4. Academic report generation")
    print()

    # Confirm execution
    response = input("⚠️  This will execute on REAL QUANTUM HARDWARE and may take time/cost. Continue? (y/N): ")
    if response.lower() not in ['y', 'yes']:
        print("Demo cancelled.")
        return

    # Execute complete suite
    try:
        results = experiment.run_complete_experiment_suite(shots=args.shots)

        print("\\n🎉 DEMO COMPLETED SUCCESSFULLY!")
        print("=" * 80)

        # Show summary
        boundary = results.get('boundary_phase_experiment', {})
        topology = results.get('topology_suite_experiment', {})

        print("📊 EXECUTION SUMMARY:")
        print(f"  Boundary Phase Test: {'✅ Success' if 'error' not in boundary else '❌ Failed'}")
        print(f"  Topology Suite: {'✅ Success' if 'error' not in topology else '❌ Failed'}")

        if 'error' not in topology:
            topology_results = topology.get('results', {})
            successful_preds = sum(1 for k, v in topology_results.items()
                                 if k != 'metadata' and isinstance(v, dict) and 'error' not in str(v))
            total_preds = len([k for k in topology_results.keys() if k != 'metadata'])
            print(f"  Topology Predictions: {successful_preds}/{total_preds} successful")

        if results.get('comprehensive_report'):
            print(f"\\n📝 Comprehensive Report: {results['comprehensive_report']}")

        print("\\n📁 Generated Files:")
        print("  - results/reports/ (academic reports)")
        print("  - results/figures/ (analysis plots)")
        print("  - results/data/raw/ (experimental data)")
        print("  - logs/ (execution logs)")

        print("\\n🎯 NEXT STEPS:")
        print("  1. Review the comprehensive report")
        print("  2. Examine the analysis figures")
        print("  3. Consider multi-backend replication")
        print("  4. Prepare for academic publication")

    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return


if __name__ == "__main__":
    main()


