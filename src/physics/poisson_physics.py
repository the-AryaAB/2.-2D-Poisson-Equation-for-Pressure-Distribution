"""2D Poisson Equation Physics Implementation"""
import torch
import torch.nn.functional as F


class PoissonPhysics:
    """
    2D Poisson Equation Physics Constraint
    ∇²u = f(x, y)
    """
    
    def __init__(self, device="cpu"):
        """
        Args:
            device: torch device (cpu or cuda)
        """
        self.device = device
    
    def laplacian(self, u, x, y):
        """
        Compute Laplacian using automatic differentiation
        ∇²u = ∂²u/∂x² + ∂²u/∂y²
        
        Args:
            u: output tensor (requires grad)
            x: x coordinates (requires grad)
            y: y coordinates (requires grad)
            
        Returns:
            Laplacian tensor
        """
        u_x = torch.autograd.grad(u.sum(), x, create_graph=True)[0]
        u_xx = torch.autograd.grad(u_x.sum(), x, create_graph=True)[0]
        
        u_y = torch.autograd.grad(u.sum(), y, create_graph=True)[0]
        u_yy = torch.autograd.grad(u_y.sum(), y, create_graph=True)[0]
        
        return u_xx + u_yy
    
    def physics_residual(self, u, x, y, f):
        """
        Compute physics residual
        residual = ∇²u - f
        
        Args:
            u: predicted solution
            x, y: coordinates
            f: source term
            
        Returns:
            Residual tensor
        """
        laplacian_u = self.laplacian(u, x, y)
        residual = laplacian_u - f
        return residual


class BoundaryConditions:
    """Handle boundary conditions for Poisson equation"""
    
    def __init__(self, domain_bounds, bc_type="dirichlet"):
        """
        Args:
            domain_bounds: dict with x_min, x_max, y_min, y_max
            bc_type: 'dirichlet', 'neumann', or 'mixed'
        """
        self.bounds = domain_bounds
        self.bc_type = bc_type
    
    def is_on_boundary(self, x, y, tolerance=1e-6):
        """Check if points are on domain boundary"""
        on_boundary = (
            (torch.abs(x - self.bounds['x_min']) < tolerance) |
            (torch.abs(x - self.bounds['x_max']) < tolerance) |
            (torch.abs(y - self.bounds['y_min']) < tolerance) |
            (torch.abs(y - self.bounds['y_max']) < tolerance)
        )
        return on_boundary
