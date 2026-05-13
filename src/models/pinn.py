"""Main PINN model architecture"""
import torch
import torch.nn as nn


class PINN(nn.Module):
    """
    Physics-Informed Neural Network
    Combines NN approximation with physical constraints
    """
    
    def __init__(self, input_size=2, hidden_size=64, num_layers=4, 
                 output_size=1, activation="tanh"):
        """
        Args:
            input_size: input dimension (usually 2 for x, y)
            hidden_size: number of neurons in hidden layers
            num_layers: total number of layers
            output_size: output dimension (usually 1 for scalar field)
            activation: activation function type
        """
        super(PINN, self).__init__()
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.output_size = output_size
        
        # Build network
        layers = []
        
        # Input layer
        layers.append(nn.Linear(input_size, hidden_size))
        
        # Hidden layers
        for _ in range(num_layers - 2):
            layers.append(nn.Linear(hidden_size, hidden_size))
        
        # Output layer
        layers.append(nn.Linear(hidden_size, output_size))
        
        self.layers = nn.ModuleList(layers)
        
        # Activation function
        if activation == "tanh":
            self.activation = torch.tanh
        elif activation == "relu":
            self.activation = torch.relu
        else:
            self.activation = torch.tanh
    
    def forward(self, x):
        """
        Forward pass
        
        Args:
            x: input tensor of shape (N, input_size)
            
        Returns:
            output tensor of shape (N, output_size)
        """
        for i, layer in enumerate(self.layers[:-1]):
            x = layer(x)
            x = self.activation(x)
        
        # Output layer (no activation)
        x = self.layers[-1](x)
        return x
