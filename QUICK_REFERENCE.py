"""
QUICK REFERENCE: PINN 2D Poisson Project Structure
==================================================

DIRECTORY LAYOUT:
─────────────────────────────────────────────────────

📦 Project Root
 ├── 📁 src/                    ★ ALL MAIN SOURCE CODE
 │   ├── physics/              → Poisson equation, PDE
 │   ├── models/               → Neural network architecture
 │   ├── data/                 → Data generation & sampling
 │   ├── training/             → Training loop, loss functions
 │   └── utils/                → Visualization, metrics
 │
 ├── 📁 tests/                 → Unit tests
 ├── 📁 notebooks/             → Jupyter notebooks
 ├── 📁 config/                → YAML configurations
 ├── 📁 results/               → Output (models, predictions, plots)
 ├── 📁 docs/                  → Documentation
 ├── 📁 Validation/            → ✓ PRESERVED (validation data)
 │
 ├── setup.py                  → Package setup
 ├── requirements.txt          → Dependencies
 ├── init_structure.py         → ⭐ RUN THIS to generate all files
 ├── setup_structure.py        → Alternative setup script
 ├── README.md                 → Project overview
 ├── PROJECT_STRUCTURE.md      → Detailed structure
 └── SETUP_GUIDE.md            → This guide


KEY FILES BY MODULE:
───────────────────────────────────────────────────────

src/physics/
  └─ poisson_physics.py       Physics constraints for 2D Poisson
                              • Laplacian computation
                              • Physics residual
                              • Boundary conditions

src/models/
  └─ pinn.py                  Main PINN network
                              • Neural network with tanh/relu
                              • Forward pass
                              • Gradient computation

src/data/
  └─ generators.py            Data point generation
                              • Interior collocation points
                              • Boundary points
                              • Sampling strategies

src/training/
  ├─ trainer.py               Main training loop
  │                           • Epoch-based training
  │                           • Loss computation
  │                           • Logging/checkpointing
  │
  └─ loss_functions.py        Loss calculations
                              • Physics residual loss
                              • Boundary condition loss
                              • Combined loss

src/utils/
  ├─ visualization.py         Plotting utilities
  │                           • Solution field visualization
  │                           • Contour plots
  │
  └─ metrics.py               Error metrics
                              • L2 error
                              • Max error
                              • Relative error


QUICK START:
───────────────────────────────────────────────────────

1. Create Python virtual environment:
   python -m venv venv
   source venv/Scripts/activate

2. Install dependencies:
   pip install -r requirements.txt

3. Install package in dev mode:
   pip install -e .

4. Generate all module files:
   python init_structure.py

5. Start developing:
   - Physics in src/physics/
   - Models in src/models/
   - Data in src/data/
   - Training in src/training/

6. Run tests:
   pytest tests/


CONFIGURATION FILES:
───────────────────────────────────────────────────────

config/model.yaml        Network architecture settings
config/training.yaml     Training hyperparameters
config/default.yaml      General settings


IMPORT PATTERNS:
───────────────────────────────────────────────────────

from src.physics import PoissonPhysics, BoundaryConditions
from src.models import PINN
from src.data import CollocationGenerator
from src.training import Trainer, PINNLoss
from src.utils import plot_solution, compute_l2_error


VALIDATION:
───────────────────────────────────────────────────────

The Validation/ folder is preserved for:
  • Test datasets
  • Ground truth solutions
  • Benchmark comparisons


OUTPUTS:
───────────────────────────────────────────────────────

results/
  ├── models/        → Saved .pth checkpoints
  ├── predictions/   → Model outputs (.npy, .csv)
  └── plots/         → Visualization (.png, .pdf)


NEXT STEPS:
───────────────────────────────────────────────────────

1. Read PROJECT_STRUCTURE.md for detailed descriptions
2. Run: python init_structure.py
3. Implement physics in src/physics/
4. Build networks in src/models/
5. Create training pipeline in src/training/
6. Write tests in tests/
7. Experiment in notebooks/
8. Track configs in config/


═══════════════════════════════════════════════════════

FOR HELP: See README.md, PROJECT_STRUCTURE.md, or SETUP_GUIDE.md

═══════════════════════════════════════════════════════
"""

if __name__ == "__main__":
    print(__doc__)
