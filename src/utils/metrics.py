"""Evaluation metrics for PINN"""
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
