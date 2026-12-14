"""PyTorch 1D-CNN architecture for raw filtered sEMG gesture classification.

Étape 3 :
Entrée : tenseur (Batch_size, 12, 400)
Architecture cible :
- 2 à 3 blocs Conv1d + BatchNorm1d + ReLU + MaxPool1d
- GlobalAveragePooling (AdaptiveAvgPool1d(1))
- Couche linéaire vers num_classes
"""

import torch
import torch.nn as nn


class EMGNet1D(nn.Module):
    """Réseau convolutif 1D léger pour la classification temps réel de signaux sEMG."""

    def __init__(self, n_channels: int = 12, num_classes: int = 17) -> None:
        super().__init__()
        self.n_channels = n_channels
        self.num_classes = num_classes
        # À implémenter à l'Étape 3

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        raise NotImplementedError("À implémenter à l'Étape 3.")
