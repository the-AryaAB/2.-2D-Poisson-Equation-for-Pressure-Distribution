#!/usr/bin/env python
"""Simple git commit wrapper"""
import subprocess
import os

os.chdir(r"d:\Arya Project\PINNs\2. 2D Poisson Equation for Pressure Distribution.worktrees\agents-pinns-2d-poisson-structure")

# Stage and commit
subprocess.call(["git", "add", "-A"])
subprocess.call([
    "git", "commit",
    "-m", "feat: Initialize Python PINN project structure for 2D Poisson solver",
    "-m", "- Created src/ module structure with physics, models, data, training, utils",
    "-m", "- Added physics implementation for 2D Poisson equation with autodiff",
    "-m", "- Implemented PINN neural network architecture",
    "-m", "- Set up data generation for collocation and boundary points",
    "-m", "- Created training pipeline with loss functions",
    "-m", "- Added visualization and metrics utilities",
    "-m", "- Included comprehensive documentation and setup guides",
    "-m", "- Preserved Validation/ folder for test data",
    "-m", "- Configured pytest and development dependencies",
    "-m", "- Added example YAML configurations",
    "-m", "",
    "-m", "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"
])
