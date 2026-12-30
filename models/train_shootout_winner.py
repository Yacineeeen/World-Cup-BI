from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle

ROOT = Path(__file__).resolve().parent.parent

# Charger dataset
df = pd.read_csv(ROOT / "data" / "international_matches.csv", encoding='latin1')

# Drop valeurs nulles
df = df.dropna(subset=['Home Team','Away Team','Home Stadium','Win Conditions'])

# Supprimer classes trop rares si nécessaire
counts = df['Win Conditions'].value_counts()
valid_classes = counts[counts >= 2].index
df = df[df['Win Conditions'].isin(valid_classes)]

# Features : uniquement ce qu’on connaît avant le match
features = ['Home Team','Away Team','Home Stadium']
target = 'Win Conditions'

# Encodage
df_encoded = pd.get_dummies(df[features], drop_first=True)

# Normalisation (Home Stadium)
scaler = StandardScaler()
df_encoded[['Home Stadium']] = scaler.fit_transform(df_encoded[['Home Stadium']])

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    df_encoded, df[target], test_size=0.2, random_state=42
)

# RandomForestClassifier
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Évaluation
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Sauvegarde
with open(ROOT / "models" / "rf_win_model.pkl","wb") as f:
    pickle.dump(model,f)
with open(ROOT / "models" / "scaler_win.pkl","wb") as f:
    pickle.dump(scaler,f)

print("✅ Modèle entraîné sans utiliser Home/Away Goals")
