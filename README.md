# HHF Validation: Boundary-Phase Persistence Test

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Qiskit](https://img.shields.io/badge/Qiskit-1.4+-orange.svg)](https://qiskit.org/)

**Experiment**: Boundary-Phase Persistence Test in Recursive Quantum Circuits

**Framework**: Hydrogen Holographic Fractal (HHF) Hypothesis

**Platform**: IBM Quantum Hardware (Qiskit Runtime)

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

This repository implements a comprehensive empirical validation framework for testing Hydrogen Holographic Fractal (HHF) predictions on IBM Quantum hardware. The core experiment examines whether recursive (fractal-embedded) quantum circuits exhibit topology-dependent phase coherence behavior that transcends classical simulation capabilities.

### Key Features

- ✅ **Hardware-Only Validation**: Direct execution on IBM Quantum devices
- ✅ **Falsifiable Hypotheses**: Clear statistical tests of HHF predictions
- ✅ **Academic Rigor**: Complete publication-ready methodology and results
- ✅ **Production Ready**: Proper packaging, testing, and CI/CD support
- ✅ **Secure Configuration**: Safe API key management

### Scientific Foundation

The HHF hypothesis predicts that recursive quantum circuits will demonstrate **non-monotonic coherence behavior** on physical hardware due to holographic boundary effects, where self-embedded phase structures create noise-coupled resonances that partially counteract decoherence.

**Prediction P1**: Recursive circuits will show statistically significant deviations from monotonic exponential decay relative to flat controls (p < 0.05).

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

### 2. Run Complete Experiment

```bash
# Test circuits locally
python -m hhf_validation.scripts.test_circuits

# Run full experiment (uses simulator by default)
python -m hhf_validation.scripts.run_complete_experiment

# Run on real hardware (requires IBM Quantum access)
python -m hhf_validation.scripts.run_complete_experiment --backend ibm_kyoto
```

### 3. View Results

Results are automatically saved to `results/` directory:
- `results/experiment_results_YYYYMMDD_HHMMSS/`
  - `logs/experiment_complete.log`
  - `figures/statistical_analysis/*.png`
  - `reports/boundary_phase_persistence_paper.md`
  - `data/raw/hardware_results.json`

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
