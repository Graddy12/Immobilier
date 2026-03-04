from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from modules.model_handler import ModelHandler

app = Flask(__name__)
app.config.from_object(Config)

# Initialiser le gestionnaire de modèle
model_handler = ModelHandler(app.config['MODEL_PATH'])

@app.route('/')
def index():
    # Liste des caractéristiques pour le formulaire
    features_info = [
        {'name': 'crime', 'label': 'Taux de criminalité (CRIM)', 'default': 0.006},
        {'name': 'zn', 'label': 'Proportion de terrains résidentiels (ZN)', 'default': 18.0},
        {'name': 'indus', 'label': 'Proportion d\'entreprises non commerciales (INDUS)', 'default': 2.31},
        {'name': 'chas', 'label': 'Bordure du fleuve Charles (CHAS) (1 si oui, 0 sinon)', 'default': 0},
        {'name': 'nox', 'label': 'Concentration d\'oxydes d\'azote (NOX)', 'default': 0.538},
        {'name': 'pieces', 'label': 'Nombre moyen de pièces (RM)', 'default': 6.575},
        {'name': 'age', 'label': 'Proportion de logements anciens (AGE)', 'default': 65.2},
        {'name': 'dis', 'label': 'Distance aux centres d\'emploi (DIS)', 'default': 4.09},
        {'name': 'rad', 'label': 'Indice d\'accessibilité aux autoroutes (RAD)', 'default': 1},
        {'name': 'taxe', 'label': 'Taux d\'imposition foncière (TAX)', 'default': 296},
        {'name': 'ratio_eleve', 'label': 'Ratio élèves-enseignants (PTRATIO)', 'default': 15.3},
        {'name': 'b', 'label': 'Proportion de population noire (B)', 'default': 396.9},
        {'name': 'pauvrete', 'label': 'Pourcentage de population pauvre (LSTAT)', 'default': 4.98},
    ]
    return render_template('index.html', features=features_info)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Récupérer les valeurs du formulaire
        input_data = [
            float(request.form.get('crime')),
            float(request.form.get('zn')),
            float(request.form.get('indus')),
            float(request.form.get('chas')),
            float(request.form.get('nox')),
            float(request.form.get('pieces')),
            float(request.form.get('age')),
            float(request.form.get('dis')),
            float(request.form.get('rad')),
            float(request.form.get('taxe')),
            float(request.form.get('ratio_eleve')),
            float(request.form.get('b')),
            float(request.form.get('pauvrete'))
        ]
        
        # Effectuer la prédiction
        prediction = model_handler.predict(input_data)
        
        if prediction is not None:
            return render_template('result.html', prediction=round(prediction, 2))
        else:
            flash("Erreur : Le modèle n'a pas pu être chargé.")
            return redirect(url_for('index'))
            
    except Exception as e:
        flash(f"Erreur lors de la saisie des données : {e}")
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
