#!/usr/bin/env python
"""Commit PINN project structure changes"""
import subprocess
import os
import sys

os.chdir(r"d:\Arya Project\PINNs\2. 2D Poisson Equation for Pressure Distribution.worktrees\agents-pinns-2d-poisson-structure")

# Stage all changes
print("Staging changes...")
subprocess.run(["git", "add", "-A"], check=True)

# Commit with message
commit_message = "feat: Initialize Python PINN project structure for 2D Poisson solver

- Created src/ module structure with physics, models, data, training, utils
- Added physics implementation for 2D Poisson equation with autodiff
- Implemented PINN neural network architecture
- Set up data generation for collocation and boundary points
- Created training pipeline with loss functions
- Added visualization and metrics utilities
- Included comprehensive documentation and setup guides
- Preserved Validation/ folder for test data
- Configured pytest and development dependencies
- Added example YAML configurations

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"

print("Committing changes...")
result = subprocess.run(
    ["git", "commit", "-m", commit_message],
    capture_output=True,
    text=True
)

print(result.stdout)
if result.stderr:
    print(result.stderr)

if result.returncode == 0:
    print("\n✓ Commit successful!")
    # Show the commit
    subprocess.run(["git", "log", "--oneline", "-1"])
else:
    print(f"\n✗ Commit failed with code {result.returncode}")
    sys.exit(1)
