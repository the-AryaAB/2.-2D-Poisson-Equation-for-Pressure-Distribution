import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plotter(x, y, phi):
    # Contour plot
    X, Y = np.meshgrid(x, y, indexing = "xy")
    plt.figure(figsize=(6, 5))
    cont = plt.contourf(X, Y, phi.T, levels=50) # phi transpose
    plt.colorbar(cont, label="$\Phi(x,y)$")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Potential $\Phi(x,y)$ (filled contour)")
    plt.axis("equal")     # same scale in x and y
    plt.tight_layout()
    plt.show()
    
    # Equipotential lines
    plt.figure(figsize=(6, 5))
    cs = plt.contour(X, Y, phi.T, levels=20, colors="k")
    plt.clabel(cs, inline=True, fontsize=8)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Equipotential lines of $\Phi(x,y)$")
    plt.axis("equal")
    plt.tight_layout()
    plt.show()
    
    # 3D surface plot
    fig = plt.figure(figsize=(7, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(X, Y, phi.T, rstride=1, cstride=1, linewidth=0, antialiased=True)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("$\Phi(x,y)$")
    ax.set_title("Surface plot of $\Phi(x,y)$")
    plt.axis("equal")
    plt.tight_layout()
    plt.show()
