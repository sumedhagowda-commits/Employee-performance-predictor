from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def train_model(X_train, y_train):
    # Create model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    # Train model
    model.fit(X_train, y_train)

    # Ensure folder exists
    os.makedirs("models", exist_ok=True)

    # Save model
    joblib.dump(model, "models/model.pkl")

    return model