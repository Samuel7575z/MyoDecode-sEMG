"""Time-domain feature extraction (Hudgins' set) for classical ML baselines.

Étape 2 :
Pour chaque fenêtre (C, T) et chacun des 12 canaux, extraire :
- MAV : Mean Absolute Value
- RMS : Root Mean Square
- WL  : Waveform Length
- ZC  : Zero Crossings (avec seuil anti-bruit)
Soit un vecteur de 48 descripteurs par fenêtre.
"""

import numpy as np


def extract_hudgins_features(windows: np.ndarray, zc_threshold: float = 0.0) -> np.ndarray:
    """Extrait MAV, RMS, WL et ZC sur un lot de fenêtres de forme (N, C, T).

    Retourne une matrice de forme (N, C * 4).
    À implémenter à l'Étape 2.
    """
    raise NotImplementedError("À implémenter à l'Étape 2.")
