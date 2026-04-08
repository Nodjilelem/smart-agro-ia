import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import joblib

# Charger le dataset
df = pd.read_csv("agriculture.csv")

# Encoder les colonnes catégorielles
le_sol = LabelEncoder()
le_pluie = LabelEncoder()
le_culture = LabelEncoder()

df["sol_enc"] = le_sol.fit_transform(df["sol"])
df["pluie_enc"] = le_pluie.fit_transform(df["pluie"])
df["culture_enc"] = le_culture.fit_transform(df["culture"])

# Features et target
X = df[["sol_enc", "pluie_enc", "temperature"]]
y = df["culture_enc"]

# Modèle
model = DecisionTreeClassifier()
model.fit(X, y)

# Sauvegarder modèle et encodeurs
joblib.dump(model, "model_agri.pkl")
joblib.dump(le_sol, "le_sol.pkl")
joblib.dump(le_pluie, "le_pluie.pkl")
joblib.dump(le_culture, "le_culture.pkl")

print("Modèle entraîné et sauvegardé ✅")