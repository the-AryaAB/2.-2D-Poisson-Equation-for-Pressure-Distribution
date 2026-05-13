import os
import numpy as np
from methods.jacobi_solver import jacobi_solver
from methods.sor_solver import sor_solver
from methods.gauss_solver import gauss_solver
from utils.plotter import plotter


def output(filename, x, y, phi):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_folder = os.path.join(script_dir, "output")
    os.makedirs(output_folder, exist_ok=True)
    file_path = os.path.join(output_folder, filename)
    
    N = len(x)
    with open(file_path, "w") as f:
        for i in range(N):
            for j in range(N):
                f.write(f"{x[i]:.8f} {y[j]:.8f} {phi[i,j]:.8f}\n")
            f.write("\n")
            
    print(f"Soluton was written to {file_path} in output folder")

# Run
if __name__ == "__main__":
    # Number of points input
    n_points = int(input("Please enter the number of nodes (int): "))
    solver = int(input("please select the numerical method (1 , 2, 3):\n1. Jacobi\n2. Gauss-Siedel\n3. SOR\n"))
    target = float(input("Convegance Criteria: "))
    match solver:
        case 1:
            x, y, phi = jacobi_solver(n_points, target=target)
            output("phi_output_jacobi_solver.txt", x, y, phi)
            plotter(x, y, phi)
        case 2:
            x, y, phi = gauss_solver(n_points, target=target)
            output("phi_output_gauss_solver.txt", x, y, phi)
            plotter(x, y, phi)
        case 3:
            x, y, phi = sor_solver(n_points, target=target)
            output("phi_output_sor_solver.txt", x, y, phi)
            plotter(x, y, phi)
            
            
        