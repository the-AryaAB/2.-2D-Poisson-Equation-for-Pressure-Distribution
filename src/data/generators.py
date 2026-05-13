"""Data point generators for PINN"""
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
