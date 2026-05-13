"""
PINN: Physics-Informed Neural Network package for 2D Poisson Equation
"""
__version__ = "0.1.0"
__author__ = "Arya Project"

from . import physics, models, data, training, utils

__all__ = ["physics", "models", "data", "training", "utils"]
