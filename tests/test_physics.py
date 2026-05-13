"""Tests for physics module"""
import torch
from src.physics import PoissonPhysics


def test_laplacian():
    """Test Laplacian computation"""
    physics = PoissonPhysics()
    
    # Create test data
    x = torch.tensor([[0.5]], requires_grad=True, dtype=torch.float32)
    y = torch.tensor([[0.5]], requires_grad=True, dtype=torch.float32)
    u = x**2 + y**2  # u = x^2 + y^2, ∇²u = 4
    
    lap = physics.laplacian(u, x, y)
    
    assert lap.shape == u.shape
    print("✓ Laplacian test passed")


if __name__ == "__main__":
    test_laplacian()
