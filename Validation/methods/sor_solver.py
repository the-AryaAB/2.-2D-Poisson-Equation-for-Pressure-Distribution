import numpy as np


def sor_solver(n_points, target=1e-6):
    # Grid spacing
    h = 2 / (n_points - 1)
    
    # Domain points (square)
    x = np.linspace(-1, 1, n_points)
    y = np.linspace(-1, 1, n_points)
    
    # Phi Initialize
    phi = np.zeros((n_points, n_points))
    
    # Boundary Conditions
    phi[:,0] = np.cos(np.pi * x) # bottom
    phi[:,-1] = np.cos(np.pi * x) # top
    phi[0,:] = -np.cos(np.pi * y) # left
    phi[-1,:] = -np.cos(np.pi * y) # right
 
    iter = 0
    while True:
        omega = 1.5
        diff = 0.0
        for j in range(1, n_points - 1):
            for i in range(1, n_points - 1):
                current = phi[i, j]
                x_i = x[i]   # nonhomogeneous part

                # Gauss–Seidel base update:
                gs_val = 0.25 * (
                    phi[i+1, j] + phi[i-1, j] +
                    phi[i, j+1] + phi[i, j-1] -
                    (h**2) * x_i**2
                )

                # SOR correction factor:
                new = (1.0 - omega) * current + omega * gs_val

                phi[i, j] = new

                new_res = abs(new - current)
                if new_res > diff:
                    diff = new_res
    
        iter += 1
        if iter % 100 == 0:
            print(f"{iter}, res = {diff:.4e}")
        if diff < target:
            print(f"SOR solver converged in {iter} iterations")
            break
                    
    return x, y, phi

if __name__ == "__main__":
    sor_solver(n_points=20, target=1e-4)