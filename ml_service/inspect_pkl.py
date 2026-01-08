import pickle

with open("encoders.pkl", "rb") as f:
    encoders = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

with open("model_pertanian.pkl", "rb") as f:
    model = pickle.load(f)

print("=== ENCODERS ===")
print("Type:", type(encoders))
if isinstance(encoders, dict):
    print("Keys:", encoders.keys())
    for k, v in encoders.items():
        print(f"{k} classes (sample):", v.classes_[:10])

print("\n=== SCALER ===")
print("Type:", type(scaler))
print("n_features_in_:", scaler.n_features_in_)

print("\n=== MODEL ===")
print("Type:", type(model))
print("n_features_in_:", getattr(model, "n_features_in_", "N/A"))
print(model)
