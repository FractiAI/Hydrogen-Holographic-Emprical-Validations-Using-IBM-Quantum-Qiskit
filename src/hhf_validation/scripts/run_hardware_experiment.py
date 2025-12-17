"""
Hardware Execution Script for Boundary-Phase Persistence Test

Executes the HHF hypothesis test on IBM Quantum real hardware.
Requires IBM Quantum account setup and API token.
"""

import os
import sys
import json
import argparse
from datetime import datetime
from boundary_phase_experiment import BoundaryPhaseExperiment

# Load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✓ Loaded environment variables from .env file")
except ImportError:
    print("⚠️  python-dotenv not installed. Using system environment variables only.")


def setup_ibm_quantum_account():
    """
    Set up IBM Quantum account authentication.

    Checks for API token in environment variables or .env file.
    """
    print("🔐 Setting up IBM Quantum account...")

    # Check for API token
    api_token = os.getenv('IBM_QUANTUM_API_TOKEN')

    if not api_token:
        print("\n❌ IBM Quantum API token not found!")
        print("\n🔧 To set up your API token securely:")
        print("1. Run: python setup_quantum.py")
        print("2. Or manually:")
        print("   export IBM_QUANTUM_API_TOKEN='your_token_here'")
        print("   (Get token from: https://quantum-computing.ibm.com/account)")
        print("\n💡 For persistent setup, create a .env file:")
        print("   cp env.example .env")
        print("   # Edit .env with your token")
        print("\n🚫 NEVER commit .env files to version control!")
        sys.exit(1)

    # Validate token format
    if len(api_token) < 20:
        print("⚠️  Warning: API token seems short. Please verify it's correct.")
        print(f"   Token length: {len(api_token)} characters")

    # Save token for Qiskit
    from qiskit_ibm_runtime import QiskitRuntimeService

    try:
        # Try to save the account
        QiskitRuntimeService.save_account(
            channel="ibm_quantum",
            token=api_token,
            overwrite=True
        )
        print("✓ IBM Quantum account configured successfully")
        print(f"   Token: {'*' * 20}...{api_token[-4:] if len(api_token) > 4 else '****'}")
    except Exception as e:
        print(f"✗ Failed to configure IBM Quantum account: {e}")
        print("💡 Check your API token and internet connection")
        sys.exit(1)


def select_backend():
    """
    Select an appropriate IBM Quantum backend.

    Returns:
        str: Backend name
    """
    from qiskit_ibm_runtime import QiskitRuntimeService

    try:
        service = QiskitRuntimeService()
        backends = service.backends()

        # Filter for operational backends with at least 3 qubits
        suitable_backends = []
        for backend in backends:
            if (backend.status().operational and
                backend.configuration().n_qubits >= 3 and
                not backend.configuration().simulator):
                suitable_backends.append(backend)

        if not suitable_backends:
            print("✗ No suitable IBM Quantum backends found")
            sys.exit(1)

        # Sort by queue time and qubit count
        suitable_backends.sort(key=lambda b: (b.status().pending_jobs, -b.configuration().n_qubits))

        selected_backend = suitable_backends[0]

        print(f"Selected backend: {selected_backend.name}")
        print(f"Qubits: {selected_backend.configuration().n_qubits}")
        print(f"Pending jobs: {selected_backend.status().pending_jobs}")
        print(f"Estimated queue time: {selected_backend.status().pending_jobs * 5} minutes (approximate)")

        return selected_backend.name

    except Exception as e:
        print(f"✗ Error selecting backend: {e}")
        print("Falling back to ibm_kyoto (free-tier)")
        return "ibm_kyoto"


def run_experiment_on_hardware(backend_name, time_steps_range=range(5, 21, 5), shots=8192):
    """
    Execute the complete experiment on IBM Quantum hardware.

    Args:
        backend_name: Name of IBM Quantum backend
        time_steps_range: Range of time steps to test
        shots: Number of measurement shots
    """
    print(f"\n{'='*80}")
    print("EXECUTING BOUNDARY-PHASE PERSISTENCE TEST ON IBM QUANTUM HARDWARE")
    print(f"Backend: {backend_name}")
    print(f"Shots per circuit: {shots}")
    print(f"Time steps: {list(time_steps_range)}")
    print(f"{'='*80}")

    # Initialize experiment
    experiment = BoundaryPhaseExperiment(
        num_qubits=3,
        depth_levels=3,
        irrational_phase=1.4142135623730951  # √2
    )

    # Setup backend
    experiment.setup_ibm_quantum_backend(backend_name)

    # Execute experiment
    results = experiment.run_experiment(
        shots=shots,
        time_steps_range=time_steps_range
    )

    return results


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(
        description="Run Boundary-Phase Persistence Test on IBM Quantum Hardware"
    )
    parser.add_argument(
        "--backend",
        type=str,
        default=None,
        help="IBM Quantum backend name (default: auto-select)"
    )
    parser.add_argument(
        "--shots",
        type=int,
        default=8192,
        help="Number of measurement shots (default: 8192)"
    )
    parser.add_argument(
        "--time-steps",
        type=str,
        default="5,10,15,20",
        help="Comma-separated time steps (default: 5,10,15,20)"
    )
    parser.add_argument(
        "--skip-account-setup",
        action="store_true",
        help="Skip IBM Quantum account setup (assume already configured)"
    )

    args = parser.parse_args()

    # Parse time steps
    try:
        time_steps = [int(x.strip()) for x in args.time_steps.split(",")]
    except ValueError:
        print("✗ Invalid time-steps format. Use comma-separated integers.")
        sys.exit(1)

    # Setup account
    if not args.skip_account_setup:
        setup_ibm_quantum_account()

    # Select backend
    if args.backend:
        backend_name = args.backend
        print(f"Using specified backend: {backend_name}")
    else:
        backend_name = select_backend()

    # Run experiment
    try:
        results = run_experiment_on_hardware(
            backend_name=backend_name,
            time_steps_range=time_steps,
            shots=args.shots
        )

        print(f"\n{'='*80}")
        print("EXPERIMENT COMPLETED SUCCESSFULLY")
        print(f"{'='*80}")
        print(f"Results saved to: boundary_phase_experiment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        print("Next steps:")
        print("1. Review results in the JSON file")
        print("2. Run analysis: python analyze_results.py")
        print("3. Generate paper: python generate_paper.py")

    except KeyboardInterrupt:
        print("\n⚠ Experiment interrupted by user")
        print("Partial results may be saved")
    except Exception as e:
        print(f"\n✗ Experiment failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
