import os
import sys
import joblib

# ajouter le dossier courant au path
sys.path.append(os.path.dirname(__file__))

from random_forest_model import train_rf
from logistic_model import train_logistic
from gradient_boosting_model import train_gb
from mlp_model import train_mlp


# Dossier de sauvegarde
BASE_DIR = os.path.dirname(__file__)
SAVE_PATH = os.path.join(BASE_DIR, "..", "save_model")

os.makedirs(SAVE_PATH, exist_ok=True)


models = {
    "logistic_model.pkl": train_logistic,
    "rf_model.pkl": train_rf,
    "gb_model.pkl": train_gb,
    "mlp_model.pkl": train_mlp
}

best_model = None
best_score = 0
best_name = ""


for filename, func in models.items():
    print(f"\nTraining {filename}...")

    model, score = func()

    model_path = os.path.join(SAVE_PATH, filename)
    joblib.dump(model, model_path)

    print(f"Modèle sauvegardé : {model_path}")

    if score > best_score:
        best_score = score
        best_model = model
        best_name = filename


best_model_path = os.path.join(SAVE_PATH, "best_model.pkl")
joblib.dump(best_model, best_model_path)

print(f"\nMeilleur modèle : {best_name} (score: {best_score:.4f})")
print(f"Sauvegardé ici : {best_model_path}")