# test_model.py
import joblib
import numpy as np
from pathlib import Path

# Chemin des artefacts
ARTIFACTS_DIR = Path(__file__).resolve().parent.parent / "artifacts"
print(f"📂 Chargement depuis : {ARTIFACTS_DIR}")

# Charger le modèle
model = joblib.load(ARTIFACTS_DIR / "ddi_binary_model.joblib")
print(f"✅ Modèle chargé : {type(model).__name__}")

# Tester différentes tailles de features
print("\n🔬 Test de compatibilité :")

# Test avec 2048 features
try:
    test_2048 = np.zeros((1, 2048))
    result = model.predict_proba(test_2048)
    print("✅ Le modèle ACCEPTE 2048 features")
    print(f"   Résultat : {result}")
except Exception as e:
    print(f"❌ Le modèle REFUSE 2048 features : {e}")

print("\n" + "-" * 40)

# Test avec 4096 features
try:
    test_4096 = np.zeros((1, 4096))
    result = model.predict_proba(test_4096)
    print("✅ Le modèle ACCEPTE 4096 features")
    print(f"   Résultat : {result}")
except Exception as e:
    print(f"❌ Le modèle REFUSE 4096 features : {e}")