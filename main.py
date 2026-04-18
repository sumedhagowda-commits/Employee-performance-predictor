from src.data_generation import generate_data
from src.preprocess import split_data
from src.model import train_model
from src.evaluate import evaluate
from src.visualize import plot_salary, plot_importance

# Step 1: Generate Data
data = generate_data()

# Save dataset
data.to_csv("data/employee_data.csv", index=False)

# Step 2: Visualize
plot_salary(data)

# Step 3: Split
X_train, X_test, y_train, y_test = split_data(data)

# Step 4: Train
model = train_model(X_train, y_train)

# Step 5: Evaluate
acc, cm = evaluate(model, X_test, y_test)

print("Accuracy:", acc)
print("Confusion Matrix:\n", cm)

# Step 6: Feature Importance
plot_importance(model, X_train)

print("Project Completed Successfully!")