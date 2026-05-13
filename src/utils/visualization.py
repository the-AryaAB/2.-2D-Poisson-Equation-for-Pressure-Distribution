"""Visualization utilities"""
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
