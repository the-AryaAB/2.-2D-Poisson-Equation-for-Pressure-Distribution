"""Custom loss functions for PINN"""
import torch
import torch.nn.functional as F


class PINNLoss:
    """Loss function combining physics residual and boundary conditions"""
    
    def __init__(self, physics, bc_handler, lambda_physics=1.0, lambda_bc=1.0):
        """
        Args:
            physics: Physics constraint handler
            bc_handler: Boundary condition handler
            lambda_physics: weight for physics residual loss
            lambda_bc: weight for boundary condition loss
        """
        self.physics = physics
        self.bc_handler = bc_handler
        self.lambda_physics = lambda_physics
        self.lambda_bc = lambda_bc
    
    def __call__(self, u_pred, x, y, u_bc, f):
        """
        Compute total loss
        
        Args:
            u_pred: network predictions
            x, y: coordinates
            u_bc: boundary values
            f: source term
            
        Returns:
            Total loss value
        """
        # Physics residual loss
        residual = self.physics.physics_residual(u_pred, x, y, f)
        loss_physics = torch.mean(residual ** 2)
        
        # Boundary condition loss
        loss_bc = torch.mean((u_pred - u_bc) ** 2)
        
        # Total loss
        total_loss = self.lambda_physics * loss_physics + self.lambda_bc * loss_bc
        
        return total_loss
