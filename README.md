# PINN 2D Poisson Equation Solver

**Physics-Informed Neural Network (PINN) solution for 2D Poisson equations with applications to pressure distribution.**

## 🎯 Project Overview

This project implements a PINN framework to solve the 2D Poisson equation:
```
∇²u = f(x, y)  in Ω
u = g(x, y)   on ∂Ω (Dirichlet BC)
```

Where:
- `u(x, y)` is the solution field (e.g., pressure)
- `f(x, y)` is the source term
- `Ω` is the domain (pressure distribution region)
- `∂Ω` is the boundary

## 📁 Project Structure

All main source code is organized in `src/`:

```
src/
├── physics/      → PDE formulation & physics constraints
├── models/       → Neural network architectures
├── data/         → Data generation & preprocessing  
├── training/     → Training pipeline & loss functions
└── utils/        → Visualization & metrics
```

Validation data remains in `Validation/` folder for testing and benchmarking.

## 🚀 Quick Start

### 1. Setup Environment

```bash
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Install Package

```bash
pip install -e .
```

### 3. Run Example

```python
from src.models.pinn import PINN
from src.physics.poisson_physics import PoissonPhysics
from src.training.trainer import Trainer

# Initialize components
model = PINN(input_size=2, hidden_layers=[64, 64, 64])
physics = PoissonPhysics()

# Train
trainer = Trainer(model, physics)
trainer.train(epochs=1000, lr=0.001)
```

## 📚 Key Components

### Physics Module (`src/physics/`)
- **Poisson Equation**: Laplacian computation using automatic differentiation
- **Boundary Conditions**: Dirichlet, Neumann, mixed BC handling
- **Source Terms**: Problem-specific source term definitions

### Models Module (`src/models/`)
- **PINN**: Combines neural network with physics constraints
- **Activation Functions**: Smooth activations for better gradients
- **Custom Layers**: Specialized layers for physics problems

### Data Module (`src/data/`)
- **Collocation Points**: Interior domain sampling
- **Boundary Points**: Edge point generation
- **Data Preprocessing**: Normalization & scaling

### Training Module (`src/training/`)
- **Loss Function**: Physics residual + BC loss + data loss
- **Trainer**: Main training loop with validation
- **Callbacks**: Checkpointing, early stopping, logging

### Utils Module (`src/utils/`)
- **Visualization**: Solution field plotting
- **Metrics**: Error computation and evaluation
- **Configuration**: Config file handling

## ⚙️ Configuration

Create custom configurations in `config/`:
- `model.yaml`: Network architecture
- `training.yaml`: Training hyperparameters
- `default.yaml`: General settings

## 📊 Results

Output locations:
- `results/models/`: Trained model checkpoints
- `results/predictions/`: Model predictions
- `results/plots/`: Visualization outputs

## ✅ Testing

```bash
pytest tests/                    # All tests
pytest tests/test_physics.py     # Physics tests
pytest tests/test_models.py      # Model tests
```

## 📖 Documentation

See `docs/` for detailed documentation:
- `ARCHITECTURE.md`: System design
- `API.md`: API reference
- `USAGE.md`: Usage guide

## 🔗 Validation

Validation datasets in `Validation/` folder are used for:
- Model evaluation
- Error benchmarking
- Solution verification

## 📝 License

See LICENSE file for details.

## 👤 Author

Arya Project

## 📚 References

- Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations.
- 2D Poisson equation theory and numerical methods
- PyTorch automatic differentiation for physics constraints
