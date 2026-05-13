# PINN 2D Poisson Equation Solver - Project Structure

## Overview
This project implements a Physics-Informed Neural Network (PINN) solution for solving 2D Poisson equations with applications to pressure distribution modeling.

## Directory Structure

```bash
.
├── src/                           # Main source code
│   ├── __init__.py               # Package initialization
│   ├── physics/                  # Physics constraints
│   │   ├── __init__.py
│   │   ├── poisson_physics.py   # 2D Poisson equation implementation
│   │   ├── boundary_conditions.py
│   │   └── source_terms.py
│   ├── models/                   # Neural network architectures
│   │   ├── __init__.py
│   │   ├── pinn.py              # Main PINN model
│   │   ├── layers.py            # Custom layers
│   │   └── activations.py       # Activation functions
│   ├── data/                     # Data handling
│   │   ├── __init__.py
│   │   ├── generators.py        # Training data generation
│   │   ├── loaders.py           # Data loaders
│   │   └── preprocessing.py
│   ├── training/                 # Training utilities
│   │   ├── __init__.py
│   │   ├── trainer.py           # Main trainer class
│   │   ├── loss_functions.py    # Custom losses
│   │   └── callbacks.py
│   └── utils/                    # Utility functions
│       ├── __init__.py
│       ├── visualization.py     # Plotting and visualization
│       ├── metrics.py           # Evaluation metrics
│       └── config.py
├── tests/                         # Unit tests
│   ├── __init__.py
│   ├── test_physics.py
│   ├── test_models.py
│   └── test_training.py
├── notebooks/                     # Jupyter notebooks
│   ├── 01_exploratory_analysis.ipynb
│   ├── 02_model_training.ipynb
│   └── 03_results_visualization.ipynb
├── config/                        # Configuration files
│   ├── default.yaml
│   ├── training.yaml
│   └── model.yaml
├── results/                       # Output results
│   ├── models/
│   ├── predictions/
│   └── plots/
├── docs/                          # Documentation
│   ├── ARCHITECTURE.md
│   ├── API.md
│   └── USAGE.md
├── Validation/                    # Validation data (preserved)
├── setup.py                       # Package setup
├── requirements.txt               # Project dependencies
├── .gitignore
└── README.md
```

## Getting Started

### Installation

1. **Create virtual environment:**
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Install in development mode:**
```bash
pip install -e .
```

### Project Components

#### 1. **Physics Module** (`src/physics/`)
- **poisson_physics.py**: Core PDE implementation with Laplacian computation
- **boundary_conditions.py**: Dirichlet, Neumann, and mixed BC handlers
- **source_terms.py**: Source term definitions

#### 2. **Models Module** (`src/models/`)
- **pinn.py**: Main PINN architecture combining NN + physics
- **layers.py**: Custom dense and residual layers
- **activations.py**: Specialized activation functions (tanh, ReLU, etc.)

#### 3. **Data Module** (`src/data/`)
- **generators.py**: Generate collocation points and sampling strategies
- **loaders.py**: PyTorch DataLoaders
- **preprocessing.py**: Normalization and standardization

#### 4. **Training Module** (`src/training/`)
- **trainer.py**: Main training loop with validation
- **loss_functions.py**: Physics residual + BC loss + data loss
- **callbacks.py**: Checkpointing, early stopping, logging

#### 5. **Utils Module** (`src/utils/`)
- **visualization.py**: Solution field visualization
- **metrics.py**: Error metrics (L2, L∞, relative error)
- **config.py**: Configuration management

### Quick Start

```python
from src.models import PINN
from src.training import Trainer
from src.physics import PoissonPhysics

# Initialize model
model = PINN(input_size=2, hidden_size=64, num_layers=3)

# Initialize physics
physics = PoissonPhysics(domain_bounds={'x_min': 0, 'x_max': 1, 'y_min': 0, 'y_max': 1})

# Train
trainer = Trainer(model, physics)
trainer.train(epochs=1000, learning_rate=0.001)

# Predict
u_pred = model.predict(x, y)
```

## Configuration

Configuration files in `config/` allow customization:
- `default.yaml`: General settings
- `training.yaml`: Training hyperparameters
- `model.yaml`: Model architecture

## Validation Data

The `Validation/` folder contains test data and ground truth solutions for model validation.

## Testing

Run tests with pytest:
```bash
pytest tests/
```

## Results

- **models/**: Saved model checkpoints
- **predictions/**: Model predictions on various test sets
- **plots/**: Visualization outputs

## References

- Physics-Informed Neural Networks (PINNs) - Raissi et al.
- 2D Poisson Equation solvers
- Pressure distribution in fluid mechanics

