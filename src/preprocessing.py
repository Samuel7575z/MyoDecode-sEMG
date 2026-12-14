"""Signal loading, digital filtering, and sliding-window segmentation for Ninapro DB2 sEMG.

Étape 1 :
- Chargement des fichiers .mat Ninapro DB2 (emg, restimulus / stimulus, rerepetition / repetition)
- Filtre passe-bande Butterworth ordre 4 (20 Hz - 450 Hz)
- Filtre coupe-bande Notch (50 Hz, Q=30)
- Fenêtrage glissant : fenêtre de 200 ms (400 échantillons à 2000 Hz), pas de 50 ms (100 échantillons)
"""

from pathlib import Path
import numpy as np

FS: int = 2000           # Fréquence d'échantillonnage Ninapro DB2 (Hz)
N_CHANNELS: int = 12     # Nombre d'électrodes sEMG
BANDPASS_LOW_HZ: float = 20.0
BANDPASS_HIGH_HZ: float = 450.0
BANDPASS_ORDER: int = 4
NOTCH_FREQ_HZ: float = 50.0
NOTCH_Q: float = 30.0
WINDOW_MS: int = 200     # 400 échantillons à 2000 Hz
STEP_MS: int = 50        # 100 échantillons à 2000 Hz (75 % de chevauchement)


def load_ninapro_mat(filepath: str | Path) -> dict[str, np.ndarray]:
    """Charge un fichier .mat Ninapro DB2 et retourne les signaux EMG, labels et répétitions.

    À implémenter à l'Étape 1 avec scipy.io.loadmat.
    """
    raise NotImplementedError("À implémenter à l'Étape 1.")


def filter_emg(
    emg: np.ndarray,
    fs: int = FS,
    lowcut: float = BANDPASS_LOW_HZ,
    highcut: float = BANDPASS_HIGH_HZ,
    order: int = BANDPASS_ORDER,
    notch_freq: float = NOTCH_FREQ_HZ,
    notch_q: float = NOTCH_Q,
) -> np.ndarray:
    """Applique un passe-bande Butterworth + coupe-bande Notch sans déphasage (filtfilt).

    À implémenter à l'Étape 1 avec scipy.signal.
    """
    raise NotImplementedError("À implémenter à l'Étape 1.")


def segment_windows(
    emg: np.ndarray,
    labels: np.ndarray,
    repetitions: np.ndarray,
    fs: int = FS,
    window_ms: int = WINDOW_MS,
    step_ms: int = STEP_MS,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Découpe le signal continu en fenêtres glissantes (N, C, T) en conservant les répétitions.

    À implémenter à l'Étape 1.
    """
    raise NotImplementedError("À implémenter à l'Étape 1.")
