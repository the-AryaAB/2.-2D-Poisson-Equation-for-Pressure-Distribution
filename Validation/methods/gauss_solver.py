import numpy as np

def gauss_solver(n_points, target=1e-6):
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
        diff = 0
        for j in range(1, n_points - 1):
            for i in range(1, n_points - 1):
                current = phi[i,j]
                x_i = x[i] # nonhomogeneous part
                
                # guass siedel update: (every iteration, phi is updated)
                # phi_ij = 1/4(φ_{i+1,j}+φ_{i-1,j}+φ_{i,j+1}+φ_{i,j-1} - h^2 * x_i^2)
                next = 0.25 * (
                    phi[i+1, j] + phi[i-1, j] +
                    phi[i, j+1] + phi[i, j-1] -
                    (h**2) * x_i**2
                )
                
                phi[i,j] = next
                
                new_res = abs(next - current)
                if diff < new_res:
                    diff = new_res
                    
        iter += 1
        if iter % 100 == 0:
            print(f"{iter}, res = {diff:.4e}")
        if diff < target:
            print(f"Gauss-Siedel solver converged in {iter} iterations")
            break
                    
    return x, y, phi

if __name__ == "__main__":
    gauss_solver(n_points=20, target=1e-4)