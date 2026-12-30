from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
import pickle

ROOT = Path(__file__).resolve().parent.parent

# Charger ton dataset Power BI (exporté en CSV, par exemple)
df = pd.read_csv(ROOT / "data" / "2022_world_cup_squads.csv", encoding='latin1')

features = ['Age', 'Caps', 'Goals', 'Position', 'League', 'Club']
target = 'WC Goals'

X = df[features]
y = df[target]

categorical_cols = ['Position', 'League', 'Club']
X = pd.get_dummies(X, columns=categorical_cols, drop_first=True)

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestRegressor(n_estimators=200, random_state=42)
model.fit(X_scaled, y)

# Sauvegarde du modèle et du scaler
with open(ROOT / "models" / "rf_wc_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open(ROOT / "models" / "scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

print("✅ Modèle et scaler sauvegardés avec succès.")
