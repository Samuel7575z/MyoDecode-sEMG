# MyoDecode-sEMG

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Dataset](https://img.shields.io/badge/Dataset-Ninapro%20DB2-0A66C2)](https://ninapro.hevs.ch/)
[![Status](https://img.shields.io/badge/Status-En%20d%C3%A9veloppement-orange)](#avancement)

Pipeline Python de décodage de mouvements de doigts et de poignet à partir de signaux électromyographiques de surface (**sEMG**, 12 électrodes, $f_s = 2000\text{ Hz}$), conçu pour respecter les contraintes temps réel d'une prothèse robotique (< 15 ms / fenêtre).

## Structure du projet

```text
MyoDecode-sEMG/
├── data/                  # Fichiers .mat Ninapro DB2 (locaux, ignorés par Git)
├── notebooks/
│   └── 01_exploration.ipynb
├── src/
│   ├── preprocessing.py   # Chargement, filtrage et fenêtrage sEMG
│   ├── features.py        # Extraction de features temporelles (Hudgins)
│   ├── models.py          # 1D-CNN PyTorch
│   └── train.py           # Entraînement, évaluation et benchmark temps réel
├── results/               # Graphiques et métriques générés
└── requirements.txt
```

## Installation

```bash
git clone https://github.com/Samuel7575z/MyoDecode-sEMG.git
cd MyoDecode-sEMG

uv venv --python 3.12
.\.venv\Scripts\Activate.ps1      # Linux/macOS : source .venv/bin/activate
uv pip install -r requirements.txt
```

Données : télécharger un ou plusieurs sujets **Ninapro DB2** ([ninapro.hevs.ch](https://ninapro.hevs.ch/)) et placer les fichiers `.mat` (ex. `S1_E1_A1.mat`) dans `data/`.

## Avancement

- [x] Initialisation du dépôt et environnement Python 3.12
- [ ] **Étape 1** — Exploration, filtrage numérique (Butterworth + Notch) et fenêtrage glissant
- [ ] **Étape 2** — Baseline Machine Learning (features de Hudgins, split par répétition, Random Forest / SVM)
- [ ] **Étape 3** — Deep Learning PyTorch (1D-CNN) et benchmark temps réel

## Référence

> Atzori et al., *Electromyography data for non-invasive naturally-controlled robotic hand prostheses*, Scientific Data, 2014.
