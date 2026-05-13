#!/usr/bin/env python
"""Git operations helper for PINN project"""
import subprocess
import os

os.chdir(r"d:\Arya Project\PINNs\2. 2D Poisson Equation for Pressure Distribution.worktrees\agents-pinns-2d-poisson-structure")

# Check git status
print("=== GIT STATUS ===")
result = subprocess.run(["git", "status", "--short"], capture_output=True, text=True)
print(result.stdout if result.stdout else "(clean)")

# Get recent commits
print("\n=== RECENT COMMITS ===")
result = subprocess.run(["git", "log", "--oneline", "-10"], capture_output=True, text=True)
print(result.stdout)

# Get diff of staged/unstaged changes
print("\n=== CHANGES TO COMMIT ===")
result = subprocess.run(["git", "diff", "--cached", "--stat"], capture_output=True, text=True)
if result.stdout:
    print(result.stdout)
else:
    print("(no staged changes)")
    result = subprocess.run(["git", "diff", "--stat"], capture_output=True, text=True)
    if result.stdout:
        print("Unstaged changes:")
        print(result.stdout)
    else:
        print("(no changes)")
