#!/usr/bin/env python
"""
Comprehensive project structure initialization for PINN 2D Poisson Solver
Run this once to set up all directories and initial module files
"""

import os
import sys
from pathlib import Path


def create_project_structure():
    """Create complete project structure with all files"""
    
    base_path = Path(__file__).parent
    
    # Define directory structure
    dirs_to_create = [
        'src',
        'src/physics',
        'src/models',
        'src/data',
        'src/utils',
        'src/training',
        'tests',
        'notebooks',
        'config',
        'results',
        'results/models',
        'results/predictions',
        'results/plots',
        'docs',
    ]
    
    # Create all directories
    for dir_path in dirs_to_create:
        full_path = base_path / dir_path
        full_path.mkdir(parents=True, exist_ok=True)
        print(f"✓ Created: {dir_path}/")
    
    # Define files to create with their content
    files_to_create = {
        # src/__init__.py
        'src/__init__.py': '''"""
PINN: Physics-Informed Neural Network package for 2D Poisson Equation
"""
__version__ = "0.1.0"
__author__ = "Arya Project"

from . import physics, models, data, training, utils

__all__ = ["physics", "models", "data", "training", "utils"]
''',
        
        # Physics module
        'src/physics/__init__.py': '''"""Physics constraints and equations for PINN"""
from .poisson_physics import PoissonPhysics, BoundaryConditions

__all__ = ["PoissonPhysics", "BoundaryConditions"]
''',
        
        'src/physics/poisson_physics.py': '''"""2D Poisson Equation Physics Implementation"""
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
''',
        
        # Models module
        'src/models/__init__.py': '''"""Neural network models for PINN"""
from .pinn import PINN

__all__ = ["PINN"]
''',
        
        'src/models/pinn.py': '''"""Main PINN model architecture"""
import torch
import torch.nn as nn


class PINN(nn.Module):
    """
    Physics-Informed Neural Network
    Combines NN approximation with physical constraints
    """
    
    def __init__(self, input_size=2, hidden_size=64, num_layers=4, 
                 output_size=1, activation="tanh"):
        """
        Args:
            input_size: input dimension (usually 2 for x, y)
            hidden_size: number of neurons in hidden layers
            num_layers: total number of layers
            output_size: output dimension (usually 1 for scalar field)
            activation: activation function type
        """
        super(PINN, self).__init__()
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.output_size = output_size
        
        # Build network
        layers = []
        
        # Input layer
        layers.append(nn.Linear(input_size, hidden_size))
        
        # Hidden layers
        for _ in range(num_layers - 2):
            layers.append(nn.Linear(hidden_size, hidden_size))
        
        # Output layer
        layers.append(nn.Linear(hidden_size, output_size))
        
        self.layers = nn.ModuleList(layers)
        
        # Activation function
        if activation == "tanh":
            self.activation = torch.tanh
        elif activation == "relu":
            self.activation = torch.relu
        else:
            self.activation = torch.tanh
    
    def forward(self, x):
        """
        Forward pass
        
        Args:
            x: input tensor of shape (N, input_size)
            
        Returns:
            output tensor of shape (N, output_size)
        """
        for i, layer in enumerate(self.layers[:-1]):
            x = layer(x)
            x = self.activation(x)
        
        # Output layer (no activation)
        x = self.layers[-1](x)
        return x
''',
        
        # Data module
        'src/data/__init__.py': '''"""Data handling for PINN training"""
from .generators import CollocationGenerator

__all__ = ["CollocationGenerator"]
''',
        
        'src/data/generators.py': '''"""Data point generators for PINN"""
import numpy as np
import torch


class CollocationGenerator:
    """Generate collocation points for PINN training"""
    
    def __init__(self, domain_bounds, device="cpu"):
        """
        Args:
            domain_bounds: dict with x_min, x_max, y_min, y_max
            device: torch device
        """
        self.bounds = domain_bounds
        self.device = device
    
    def generate_interior_points(self, n_points):
        """Generate random interior collocation points"""
        x_min, x_max = self.bounds['x_min'], self.bounds['x_max']
        y_min, y_max = self.bounds['y_min'], self.bounds['y_max']
        
        x = np.random.uniform(x_min, x_max, n_points)
        y = np.random.uniform(y_min, y_max, n_points)
        
        x = torch.tensor(x, dtype=torch.float32, device=self.device)
        y = torch.tensor(y, dtype=torch.float32, device=self.device)
        
        return x, y
    
    def generate_boundary_points(self, n_points_per_side):
        """Generate boundary points"""
        x_min, x_max = self.bounds['x_min'], self.bounds['x_max']
        y_min, y_max = self.bounds['y_min'], self.bounds['y_max']
        
        points_x, points_y = [], []
        
        # Bottom and top edges
        x_bottom = np.linspace(x_min, x_max, n_points_per_side)
        points_x.extend(x_bottom)
        points_y.extend([y_min] * n_points_per_side)
        
        x_top = np.linspace(x_min, x_max, n_points_per_side)
        points_x.extend(x_top)
        points_y.extend([y_max] * n_points_per_side)
        
        # Left and right edges
        y_left = np.linspace(y_min, y_max, n_points_per_side)
        points_x.extend([x_min] * n_points_per_side)
        points_y.extend(y_left)
        
        y_right = np.linspace(y_min, y_max, n_points_per_side)
        points_x.extend([x_max] * n_points_per_side)
        points_y.extend(y_right)
        
        x = torch.tensor(np.array(points_x), dtype=torch.float32, device=self.device)
        y = torch.tensor(np.array(points_y), dtype=torch.float32, device=self.device)
        
        return x, y
''',
        
        # Training module
        'src/training/__init__.py': '''"""Training utilities for PINN"""
from .trainer import Trainer
from .loss_functions import PINNLoss

__all__ = ["Trainer", "PINNLoss"]
''',
        
        'src/training/trainer.py': '''"""PINN Trainer class"""
import torch
import torch.optim as optim


class Trainer:
    """Main trainer for PINN models"""
    
    def __init__(self, model, physics, device="cpu"):
        """
        Args:
            model: PINN model
            physics: Physics constraint handler
            device: torch device
        """
        self.model = model.to(device)
        self.physics = physics
        self.device = device
    
    def train(self, train_loader, epochs=100, lr=0.001):
        """
        Train the PINN model
        
        Args:
            train_loader: training data loader
            epochs: number of training epochs
            lr: learning rate
        """
        optimizer = optim.Adam(self.model.parameters(), lr=lr)
        criterion = torch.nn.MSELoss()
        
        self.model.train()
        
        for epoch in range(epochs):
            for batch_x, batch_y in train_loader:
                batch_x = batch_x.to(self.device)
                batch_y = batch_y.to(self.device)
                
                optimizer.zero_grad()
                
                # Forward pass
                predictions = self.model(batch_x)
                
                # Compute loss
                loss = criterion(predictions, batch_y)
                
                # Backward pass
                loss.backward()
                optimizer.step()
            
            if (epoch + 1) % 10 == 0:
                print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.6f}")
''',
        
        'src/training/loss_functions.py': '''"""Custom loss functions for PINN"""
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
''',
        
        # Utils module
        'src/utils/__init__.py': '''"""Utility functions for PINN"""
from .visualization import plot_solution
from .metrics import compute_l2_error

__all__ = ["plot_solution", "compute_l2_error"]
''',
        
        'src/utils/visualization.py': '''"""Visualization utilities"""
import matplotlib.pyplot as plt
import numpy as np


def plot_solution(x, y, u, title="Solution Field"):
    """
    Plot 2D solution field
    
    Args:
        x, y: coordinate grids
        u: solution values
        title: plot title
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    contour = ax.contourf(x, y, u, levels=20, cmap="viridis")
    plt.colorbar(contour, ax=ax, label="Solution Value")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(title)
    return fig, ax
''',
        
        'src/utils/metrics.py': '''"""Evaluation metrics for PINN"""
import numpy as np


def compute_l2_error(u_pred, u_true):
    """
    Compute L2 error
    
    Args:
        u_pred: predicted solution
        u_true: true solution
        
    Returns:
        L2 error value
    """
    error = np.sqrt(np.mean((u_pred - u_true) ** 2))
    return error


def compute_max_error(u_pred, u_true):
    """
    Compute maximum absolute error
    
    Args:
        u_pred: predicted solution
        u_true: true solution
        
    Returns:
        Maximum error value
    """
    error = np.max(np.abs(u_pred - u_true))
    return error
''',
        
        # Tests
        'tests/__init__.py': '"""Unit tests for PINN solver"""',
        
        'tests/test_physics.py': '''"""Tests for physics module"""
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
''',
        
        # Config examples
        'config/model.yaml': '''# Model Configuration
network:
  input_size: 2
  hidden_size: 64
  num_layers: 4
  output_size: 1
  activation: "tanh"

training:
  batch_size: 32
  learning_rate: 0.001
  epochs: 1000
  
domain:
  x_min: 0.0
  x_max: 1.0
  y_min: 0.0
  y_max: 1.0
''',
    }
    
    # Create all files
    for file_path, content in files_to_create.items():
        full_path = base_path / file_path
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        if not full_path.exists():
            with open(full_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ Created: {file_path}")
        else:
            print(f"  Skip: {file_path} (already exists)")
    
    print("\\n" + "="*50)
    print("✅ Project structure initialized successfully!")
    print("="*50)
    print("\\nNext steps:")
    print("1. Create virtual environment: python -m venv venv")
    print("2. Activate it: venv\\\\Scripts\\\\activate (Windows)")
    print("3. Install dependencies: pip install -r requirements.txt")
    print("4. Start developing in src/ directory")


if __name__ == "__main__":
    create_project_structure()
