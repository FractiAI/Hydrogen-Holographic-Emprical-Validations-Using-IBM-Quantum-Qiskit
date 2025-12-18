"""
Hydrogen Holographic Fractal (HHF) Validation Package

Empirical validation of HHF predictions on IBM Quantum hardware through
the Boundary-Phase Persistence Test in recursive quantum circuits.
"""

__version__ = "0.1.0"
__author__ = "Hydrogen Holographic Fractal Research Group"
__email__ = "hhf@research.org"

from .boundary_phase_experiment import BoundaryPhaseExperiment

__all__ = [
    "BoundaryPhaseExperiment",
    "__version__",
]



