import matplotlib.pyplot as plt
import seaborn as sns

def plot_salary(data):
    sns.histplot(data['Salary'])
    plt.title("Salary Distribution")
    plt.savefig("images/salary.png")
    plt.close()

def plot_importance(model, X):
    importance = model.feature_importances_
    plt.barh(X.columns, importance)
    plt.title("Feature Importance")
    plt.savefig("images/importance.png")
    plt.close()