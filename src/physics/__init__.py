"""Physics constraints and equations for PINN"""
from .poisson_physics import PoissonPhysics, BoundaryConditions

__all__ = ["PoissonPhysics", "BoundaryConditions"]
