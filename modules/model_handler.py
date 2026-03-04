import joblib
import numpy as np
import os

class ModelHandler:
    def __init__(self, model_path):
        self.model_path = model_path
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            try:
                self.model = joblib.load(self.model_path)
                print(f"Modèle chargé depuis {self.model_path}")
            except Exception as e:
                print(f"Erreur lors du chargement du modèle : {e}")
        else:
            print(f"Fichier modèle introuvable : {self.model_path}")

    def predict(self, features):
        if self.model:
            # S'assurer que les features sont envoyées comme un tableau 2D
            features_array = np.array(features).reshape(1, -1)
            prediction = self.model.predict(features_array)
            return prediction[0]
        return None
