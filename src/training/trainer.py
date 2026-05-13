"""PINN Trainer class"""
import torch
import torch.optim as optim


class Trainer:
    """Main trainer for PINN models"""
    
    def __init__(self, model, physics, device="cpu"):
        """
        Args:
            model: PINN model
            physics: Physics constraint handler
            device: torch device
        """
        self.model = model.to(device)
        self.physics = physics
        self.device = device
    
    def train(self, train_loader, epochs=100, lr=0.001):
        """
        Train the PINN model
        
        Args:
            train_loader: training data loader
            epochs: number of training epochs
            lr: learning rate
        """
        optimizer = optim.Adam(self.model.parameters(), lr=lr)
        criterion = torch.nn.MSELoss()
        
        self.model.train()
        
        for epoch in range(epochs):
            for batch_x, batch_y in train_loader:
                batch_x = batch_x.to(self.device)
                batch_y = batch_y.to(self.device)
                
                optimizer.zero_grad()
                
                # Forward pass
                predictions = self.model(batch_x)
                
                # Compute loss
                loss = criterion(predictions, batch_y)
                
                # Backward pass
                loss.backward()
                optimizer.step()
            
            if (epoch + 1) % 10 == 0:
                print(f"Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.6f}")
