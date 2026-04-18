from sklearn.metrics import accuracy_score, confusion_matrix

def evaluate(model, X_test, y_test):
    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)
    cm = confusion_matrix(y_test, pred)

    return acc, cm