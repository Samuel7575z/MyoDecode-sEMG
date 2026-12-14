"""Training, repetition-based splitting, evaluation, and real-time latency benchmarking.

Étapes 2 et 3 :
- Séparation Train / Test par répétition (ex. {1, 3, 4, 6} vs {2, 5}) sans fuite de données
- Entraînement Baseline (Random Forest / SVM) et Deep Learning (1D-CNN PyTorch)
- Métriques : Accuracy, F1-Score, matrice de confusion (Seaborn)
- Benchmark temps réel : latence moyenne d'inférence par fenêtre (< 10-15 ms)
"""

TRAIN_REPETITIONS: tuple[int, ...] = (1, 3, 4, 6)
TEST_REPETITIONS: tuple[int, ...] = (2, 5)


def main() -> None:
    print("MyoDecode-sEMG — Pipeline prêt. Commencez par l'Étape 1 (src/preprocessing.py).")


if __name__ == "__main__":
    main()
