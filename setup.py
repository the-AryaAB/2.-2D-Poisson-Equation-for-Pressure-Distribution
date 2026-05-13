"""
Setup configuration for PINN 2D Poisson Solver
"""
from setuptools import setup, find_packages

setup(
    name="pinn-2d-poisson",
    version="0.1.0",
    description="Physics-Informed Neural Network for 2D Poisson Equation",
    author="Arya Project",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.21.0",
        "torch>=1.10.0",
        "matplotlib>=3.4.0",
        "scipy>=1.7.0",
        "pandas>=1.3.0",
    ],
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.6b0",
            "flake8>=3.9.0",
            "mypy>=0.910",
        ],
    },
)
