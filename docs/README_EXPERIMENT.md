# Boundary-Phase Persistence Test: Hydrogen Holographic Fractal Validation

## Experiment Overview

This repository contains a complete implementation of the **Boundary-Phase Persistence Test in Recursive Quantum Circuits**, designed to empirically validate predictions from the Hydrogen Holographic Fractal (HHF) hypothesis on IBM Quantum hardware.

### Key Features

- ✅ **Hardware-Only Validation**: Experiments run exclusively on real IBM Quantum devices
- ✅ **Falsifiable Predictions**: Clear null vs. alternative hypotheses with statistical testing
- ✅ **Reproducible Methods**: Complete code and documentation for replication
- ✅ **Academic Standard**: Full paper with methods, results, and analysis
- ✅ **Open Source**: All code available under MIT license

## Quick Start

### Prerequisites

1. **Python Environment** (3.9+ recommended)
2. **IBM Quantum Account** (free tier available)
3. **Required Packages**: qiskit, qiskit-ibm-runtime, matplotlib, numpy, scipy, pandas

### Installation

```bash
# Clone or download this repository
cd boundary-phase-persistence-test

# Install dependencies
pip install qiskit qiskit-ibm-runtime matplotlib numpy scipy pandas python-dotenv
```

### 🔐 Secure IBM Quantum Setup

**Option 1: Interactive Setup (Recommended)**
```bash
python3 setup_quantum.py
```
This script will:
- Guide you through secure API token setup
- Create a `.env` file (automatically excluded from git)
- Test your IBM Quantum connection
- Update `.gitignore` to protect sensitive files

**Option 2: Manual Setup**
```bash
# 1. Create environment file (copy template)
cp env.example .env

# 2. Edit .env with your API token
# NEVER commit .env to version control!
nano .env  # or your preferred editor

# 3. Get your API token from:
# https://quantum-computing.ibm.com/account
```

**Environment Variables:**
```bash
# Required
IBM_QUANTUM_API_TOKEN=your_token_here

# Optional
IBM_QUANTUM_BACKEND=ibm_kyoto  # or leave empty for auto-selection
QUANTUM_SHOTS=8192
```

### Run Complete Experiment

```bash
# 1. Test circuits (simulator validation)
python3 test_circuits.py

# 2. Execute on IBM Quantum hardware
python3 run_hardware_experiment.py

# 3. Analyze results
python3 analyze_results.py

# 4. View results
# - boundary_phase_hardware_analysis.png (visualizations)
# - boundary_phase_analysis_report.txt (summary)
# - boundary_phase_experiment_*.json (raw data)
```

## Experiment Details

### Scientific Hypothesis

**HHF Prediction P1**: Recursive (fractal-embedded) phase circuits will show statistically significant deviations from monotonic exponential decay on IBM Quantum hardware, relative to flat control circuits.

**Null Hypothesis H₀**: All circuits exhibit monotonic, topology-independent phase decay consistent with standard noise models.

### Circuit Topologies

1. **Flat Control Circuit**: Linear sequence of phase gates with √2 parameterization
2. **Recursive Fractal Circuit**: Self-embedded hierarchical phase structures

### Experimental Parameters

- **Qubits**: 3 per circuit
- **Time Steps**: 5, 10, 15, 20
- **Shots**: 8,192 per circuit
- **Phase Parameter**: √2 (irrational for maximum sensitivity)
- **Recursion Depth**: 3 levels

## File Structure

```
├── boundary_phase_experiment.py    # Main experiment implementation
├── test_circuits.py               # Circuit validation tests
├── run_hardware_experiment.py     # Hardware execution script
├── analyze_results.py             # Results analysis and visualization
├── boundary_phase_persistence_paper.md  # Complete academic paper
├── README_EXPERIMENT.md           # This documentation
├── test_output/                   # Test results (generated)
├── results/                       # Hardware results (generated)
└── figures/                       # Analysis figures (generated)
```

## Detailed Usage

### 1. Circuit Testing (Simulator)

```bash
python3 test_circuits.py
```

**Validates**:
- Circuit construction correctness
- Simulator execution functionality
- Basic analysis pipeline
- Visualization generation

**Expected Output**:
```
Testing circuit construction...
✓ Circuit construction tests passed
Testing simulator execution...
✓ Simulator execution tests passed
✓ All tests passed
```

### 2. Hardware Execution

```bash
# Basic execution (auto-select backend)
python3 run_hardware_experiment.py

# Specify backend
python3 run_hardware_experiment.py --backend ibm_kyoto

# Custom parameters
python3 run_hardware_experiment.py --shots 16384 --time-steps 5,8,12,15
```

**Requirements**:
- Valid IBM_QUANTUM_API_TOKEN environment variable
- Active internet connection
- IBM Quantum account with free-tier access

**Duration**: 30-90 minutes (queue time + execution)

### 3. Results Analysis

```bash
# Analyze latest results
python3 analyze_results.py

# Analyze specific file
python3 analyze_results.py --results-file boundary_phase_experiment_20241217_143022.json
```

**Generates**:
- Comprehensive statistical analysis
- Publication-quality figures
- Text summary report
- Academic-style interpretations

## Results Interpretation

### Success Criteria

The experiment is successful if it demonstrates:

1. **Hardware Execution**: Runs end-to-end on IBM Quantum devices
2. **Clear Comparison**: Measurable differences between flat vs. recursive circuits
3. **Falsifiable Test**: Results support, weaken, or falsify HHF predictions

### Key Metrics

- **Phase Coherence**: Probability of |00...0⟩ state
- **Monotonicity**: R² fit to exponential decay model
- **Topology Difference**: Statistical significance between circuit types
- **Non-monotonic Points**: Local maxima/minima in coherence curves

### Expected Findings

Based on HHF predictions, you should observe:

- Recursive circuits showing non-monotonic coherence decay
- Significant topology-dependent differences (p < 0.05)
- Partial coherence revivals in fractal circuits
- Better performance than expected from standard noise models

## Troubleshooting

### Common Issues

#### 1. Import Errors
```bash
# Ensure all packages are installed
pip install --upgrade qiskit qiskit-ibm-runtime matplotlib numpy scipy pandas
```

#### 2. IBM Quantum Authentication
```bash
# Check configuration status
python3 setup_quantum.py status

# Test IBM Quantum connection
python3 setup_quantum.py test

# Re-run interactive setup
python3 setup_quantum.py

# Manual verification
echo $IBM_QUANTUM_API_TOKEN  # Should show your token
```

#### 3. Backend Unavailable
```bash
# Check available backends
python3 -c "from qiskit_ibm_runtime import QiskitRuntimeService; service = QiskitRuntimeService(); print([b.name for b in service.backends() if b.status().operational])"
```

#### 4. Queue Time Issues
- Free-tier accounts have queue priorities
- Consider running during off-peak hours (US time zones)
- Backend status can be checked at https://quantum-computing.ibm.com/

### Performance Optimization

- **Faster Testing**: Use simulator for development (`AerSimulator()`)
- **Reduced Shots**: Use 1024-4096 shots for preliminary testing
- **Fewer Time Steps**: Test with 3-4 time steps initially
- **Smaller Circuits**: Reduce qubits/depth for faster execution

## Scientific Background

### HHF Framework

The Hydrogen Holographic Fractal hypothesis treats hydrogen as a minimal holographic unit of phase-encoded information. Key claims:

1. **Physical phase grammar**: Information encoded through phase relationships
2. **Holographic boundaries**: Self-embedded structures create coherence domains
3. **Quantum advantage**: Hardware-only effects not reproducible in simulation

### Experimental Rationale

This experiment tests whether recursive quantum circuits can demonstrate:
- **Non-classical coherence**: Behavior impossible in classical simulation
- **Topology dependence**: Circuit structure affects fundamental dynamics
- **Phase persistence**: Boundary effects stabilize quantum information

## Citation

If you use this code or reference these results, please cite:

```
Boundary-Phase Persistence Test in Recursive Quantum Circuits:
Empirical Validation of Hydrogen Holographic Fractal Predictions

[Authors]
Hydrogen Holographic Fractal AI Research Assistant
Experimental Quantum Computing Research Group
```

## License

MIT License - see LICENSE file for details.

## Support

For questions or issues:

1. Check this README and troubleshooting section
2. Review the academic paper for detailed methods
3. Open an issue on the project repository
4. Contact HHFAI research protocols

---

**Experiment Status**: Ready for execution
**Last Updated**: December 17, 2024
**Version**: 1.0.0
