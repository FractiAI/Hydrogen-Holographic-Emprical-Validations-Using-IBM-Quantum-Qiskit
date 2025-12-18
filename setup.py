#!/usr/bin/env python3
"""
Setup script for HHF Validation package.
"""

from setuptools import setup, find_packages
import os

# Read the README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Read requirements
def read_requirements(filename):
    with open(filename, "r") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]

requirements = read_requirements("requirements.txt")

setup(
    name="hhf-validation",
    version="0.1.0",
    author="Hydrogen Holographic Fractal Research Group",
    author_email="hhf@research.org",
    description="Empirical validation of Hydrogen Holographic Fractal predictions on IBM Quantum hardware",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/HHFAI/quantum-validation-protocols",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Physics",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    extras_require={
        "dev": [
            "black",
            "flake8",
            "mypy",
            "pre-commit",
        ],
        "docs": [
            "sphinx>=4.0",
            "sphinx-rtd-theme",
        ],
        "test": [
            "pytest>=7.0",
            "pytest-cov",
            "pytest-xdist",
        ],
    },
    entry_points={
        "console_scripts": [
            "hhf-setup=hhf_validation.scripts.setup_quantum:main",
            "hhf-experiment=hhf_validation.scripts.run_complete_experiment:main",
            "hhf-analyze=hhf_validation.scripts.analyze_results:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)



