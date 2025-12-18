# HHF Validation: Complete Quantum Hardware Validation Suite

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.4+-orange.svg)](https://qiskit.org/)

**Experiment**: Complete HHF Validation Suite - Boundary Phase + Topology Persistence

**Framework**: Hydrogen Holographic Fractal (HHF) Hypothesis

**Platform**: Real IBM Quantum Hardware (Qiskit Runtime)

## 📋 Table of Contents

- [Overview](#overview)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This repository implements the most comprehensive empirical validation framework for testing Hydrogen Holographic Fractal (HHF) predictions on **real IBM Quantum hardware**. The complete suite includes both the original boundary-phase persistence test and the advanced topology phase persistence suite, providing thorough validation of 6 HHF predictions across multiple domains.

### Key Features

- ✅ **Real IBM Quantum Hardware**: All experiments execute on physical quantum computers
- ✅ **Complete HHF Validation**: 6 falsifiable predictions tested (1 original + 5 advanced)
- ✅ **Multi-Domain Analysis**: Boundary phase, topology, spectral, coherence, clustering, and PEFF analysis
- ✅ **Statistical Rigor**: 8192+ shots per circuit with full significance testing
- ✅ **Academic Excellence**: Publication-ready manuscripts and comprehensive documentation
- ✅ **Production Ready**: Proper packaging, testing, CI/CD, and secure API management

### Scientific Foundation

The HHF framework predicts that recursive quantum circuit topologies exhibit fundamental advantages over classical architectures when executed on physical hardware. These advantages manifest as:

1. **Phase Persistence**: Recursive structures maintain coherence beyond classical expectations
2. **Topology Sensitivity**: Circuit architecture fundamentally affects quantum information processing
3. **Spectral Signatures**: Unique frequency-domain characteristics in recursive circuits
4. **Behavioral Families**: Quantum circuits form natural behavioral clusters
5. **Grammar Constraints**: Holographic rules optimize circuit performance
6. **Coherence Inversion**: Certain topologies temporarily reverse decoherence trends

**Core HHF Predictions Validated:**
- **P1**: Boundary-phase persistence in recursive circuits
- **P2-P5**: Advanced topology-dependent phase effects (5 additional predictions)

## 🧬 Complete HHF Validation Suite

This repository provides the most comprehensive HHF validation framework:

### 🎯 Complete Experiment Suite
**Location**: `src/hhf_validation/`
**Execution**: `python -m src.hhf_validation.scripts.run_complete_experiment --backend ibm_kyoto`

#### Phase 1: Boundary-Phase Persistence Test (Original HHF Validation)
- **Experiment**: Recursive vs Flat Circuit Coherence Comparison
- **Focus**: Basic HHF prediction validation
- **Predictions**: 1 core HHF prediction
- **Analysis**: Non-monotonic coherence decay patterns

#### Phase 2: Topology Phase Persistence Suite (Advanced HHF Validation)
- **Experiment**: 5 Advanced Topology Predictions
- **Focus**: Circuit architecture effects beyond basic recursive vs flat
- **Predictions**: 5 additional falsifiable HHF hypotheses
  - **P1**: Topology-Locked Phase Frequencies
  - **P2**: Minimal Hydrogen-Analog Unit Advantage
  - **P3**: Circuit Chemical Families
  - **P4**: Grammar-Constrained Superiority
  - **P5**: Positive Coherence Yield Regimes
- **Analysis**: Spectral, clustering, PEFF, and multi-domain analysis

### 2. Follow-on Topology Suite (Extended Package)
**Location**: `experiments/followon_topology_suite/`
- **Experiment**: Topology Phase Persistence Suite
- **Focus**: Advanced topological quantum effects
- **Predictions**: 5 additional HHF predictions

#### Follow-on Suite Predictions:
- **P1**: Topology-Locked Phase Frequencies
- **P2**: Minimal Hydrogen-Analog Unit Advantage
- **P3**: Circuit Chemical Families (Fractal Cognitive Chemistry)
- **P4**: Grammar-Constrained Superiority
- **P5**: Positive Coherence Yield Regimes (PEFF-Proxy)

## 🚀 Installation

### Prerequisites

- Python 3.9+
- IBM Quantum account (free tier available)

### Install from Source

```bash
# Clone the repository
git clone https://github.com/HHFAI/hhf-validation.git
cd hhf-validation

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install package and dependencies
pip install -e ".[dev,test]"
```

### Alternative Installation

```bash
# Install from PyPI (when available)
pip install hhf-validation

# Or install specific version
pip install hhf-validation==0.1.0
```

## 🏃 Quick Start

### 1. Secure API Setup

```bash
# Interactive setup (recommended)
python -m hhf_validation.scripts.setup_quantum

# Or manually
cp env.example .env
# Edit .env with your IBM Quantum token
```

### 2. Run Complete HHF Validation Suite

```bash
# Test circuits locally (simulator)
python -m hhf_validation.scripts.test_circuits

# Run complete suite on REAL IBM QUANTUM HARDWARE (recommended)
python -m hhf_validation.scripts.run_complete_experiment --backend ibm_kyoto --shots 8192

# Alternative real hardware backends
python -m hhf_validation.scripts.run_complete_experiment --backend ibm_sherbrooke --shots 8192
python -m hhf_validation.scripts.run_complete_experiment --backend ibm_brisbane --shots 8192
```

### 3. View Results

Results are automatically saved to `results/` directory:
- `results/reports/complete_hhf_validation_report_YYYYMMDD_HHMMSS.md` (comprehensive report)
- `results/figures/` (all visualizations)
  - `boundary_phase_analysis.png`
  - `topology_analysis/p1_spectral_analysis.png`
  - `topology_analysis/p2_coherence_analysis.png`
  - `topology_analysis/p3_family_clustering.png`
  - `topology_analysis/p4_grammar_comparison.png`
  - `topology_analysis/p5_peff_analysis.png`
- `results/data/raw/` (complete experimental data)
- `logs/complete_experiment.log` (execution log)

## 📁 Project Structure

```
hhf-validation/
├── src/hhf_validation/          # Main package
│   ├── __init__.py
│   ├── boundary_phase_experiment.py
│   ├── analyze_results.py
│   └── scripts/                 # Command-line scripts
│       ├── __init__.py
│       ├── run_complete_experiment.py
│       ├── run_hardware_experiment.py
│       ├── setup_quantum.py
│       └── analyze_results.py
├── tests/                       # Test suite
│   ├── __init__.py
│   └── test_circuits.py
├── docs/                        # Documentation
│   ├── README_EXPERIMENT.md
│   ├── final_academic_report.md
│   └── boundary_phase_persistence_paper.md
├── examples/                    # Example notebooks/scripts
├── data/                        # Data files (.gitkeep)
├── results/                     # Generated results (.gitkeep)
├── experiments/                 # Follow-on experiment suites
│   └── followon_topology_suite/ # Topology Phase Persistence Suite
├── pyproject.toml              # Project configuration
├── setup.py                     # Legacy setup script
├── requirements.txt            # Dependencies
├── LICENSE                     # MIT License
├── CONTRIBUTING.md             # Contribution guidelines
├── .gitignore                  # Git ignore patterns
└── README.md                   # This file
```

## 💻 Usage

### Command Line Interface

```bash
# Setup IBM Quantum access
hhf-setup

# Run complete experiment
hhf-experiment --time-steps 5,10,15 --backend ibm_kyoto

# Analyze results
hhf-analyze --results-dir results/latest_experiment
```

### Python API

```python
from hhf_validation import BoundaryPhaseExperiment

# Create experiment
experiment = BoundaryPhaseExperiment(
    num_qubits=3,
    depth_levels=3,
    irrational_phase=2**0.5  # √2
)

# Run on simulator
results = experiment.run_experiment(shots=8192, time_steps_range=[5, 10, 15])

# Analyze results
from hhf_validation.analyze_results import analyze_hardware_results
analysis = analyze_hardware_results(results)
```

### Follow-on Topology Experiments

```python
# Import topology suite
import sys
sys.path.append('experiments/followon_topology_suite/src')
from topology_phase_experiment import TopologyPhaseExperiment

# Create topology experiment
experiment = TopologyPhaseExperiment(num_qubits=4)

# Execute individual predictions
p1_results = experiment.execute_prediction_p1(shots=8192)
p2_results = experiment.execute_prediction_p2(shots=8192)
p3_results = experiment.execute_prediction_p3(shots=8192)
p4_results = experiment.execute_prediction_p4(shots=8192)
p5_results = experiment.execute_prediction_p5(shots=8192)

# Or run complete suite
results = experiment.execute_complete_suite(shots=8192)
analysis = experiment.run_complete_analysis()
```

### Configuration

Environment variables (or `.env` file):
```bash
IBM_QUANTUM_API_TOKEN=your_token_here
IBM_QUANTUM_BACKEND=ibm_kyoto  # Optional
QUANTUM_SHOTS=8192            # Optional
```

## 📚 Documentation

- **[Detailed Usage Guide](docs/README_EXPERIMENT.md)** - Complete setup and execution instructions
- **[Academic Report](docs/final_academic_report.md)** - Framework methodology and theory
- **[Generated Paper](docs/boundary_phase_persistence_paper.md)** - Auto-generated academic publication
- **[API Reference](docs/)** - Code documentation (future)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details on:

- Development setup
- Code style guidelines
- Testing requirements
- Pull request process
- Security considerations

### Development Setup

```bash
# Install development dependencies
pip install -e ".[dev,test]"

# Run tests
pytest

# Check code quality
black src/ tests/
flake8 src/ tests/
mypy src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- IBM Quantum for providing hardware access
- Qiskit development team for the quantum computing framework
- Hydrogen Holographic Fractal Research Group

## 📞 Support

- **Issues**: [GitHub Issues](../../issues)
- **Discussions**: [GitHub Discussions](../../discussions)
- **Documentation**: [docs/](docs/) directory

## 📊 Citation

If you use this code or reference these results in academic work:

```bibtex
@software{hhf_validation_2024,
  title={HHF Validation: Boundary-Phase Persistence Test},
  author={Hydrogen Holographic Fractal Research Group},
  year={2024},
  url={https://github.com/HHFAI/hhf-validation}
}
```

---

**Experiment Status**: Ready for execution and contribution
**Version**: 0.1.0
**DOI**: Pending
