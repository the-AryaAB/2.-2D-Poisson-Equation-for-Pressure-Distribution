#!/usr/bin/env python
"""
Setup script to create PINN 2D Poisson project structure
"""
import os
import sys

# Define project structure
STRUCTURE = {
    'src': {
        'physics': {},
        'models': {},
        'data': {},
        'utils': {},
        'training': {},
    },
    'tests': {},
    'notebooks': {},
    'config': {},
    'results': {},
    'docs': {},
}

FILES = {
    'src/__init__.py': '''"""
PINN Physics-Informed Neural Network package for 2D Poisson Equation
"""
__version__ = "0.1.0"
''',
    'src/physics/__init__.py': '"""Physics models for Poisson equation"""',
    'src/physics/poisson_physics.py': '''"""Physics constraints for 2D Poisson equation"""
import torch

class PoissonPhysics:
    """2D Poisson Equation: ∇²u = f(x, y)"""
    
    def __init__(self, device="cpu"):
        self.device = device
''',
    'src/models/__init__.py': '"""Neural network models for PINN"""',
    'src/data/__init__.py': '"""Data handling and generation"""',
    'src/utils/__init__.py': '"""Utility functions"""',
    'src/training/__init__.py': '"""Training utilities"""',
}

def create_structure():
    """Create directory and file structure"""
    for root, dirs in [(k, v) for k, v in STRUCTURE.items()]:
        os.makedirs(root, exist_ok=True)
        for subdir in dirs:
            os.makedirs(os.path.join(root, subdir), exist_ok=True)
    
    for filepath, content in FILES.items():
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(content)
    
    print("✓ Project structure created successfully!")
    print("\nDirectory structure:")
    for item in os.listdir('.'):
        if os.path.isdir(item) and not item.startswith('.'):
            print(f"  📁 {item}/")

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    create_structure()
