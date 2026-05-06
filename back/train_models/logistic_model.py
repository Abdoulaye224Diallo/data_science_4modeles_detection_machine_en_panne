from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

from preprocess import prepare_data


def train_logistic():
    X_train, X_test, y_train, y_test, preprocessor = prepare_data()

    model = Pipeline([
        ("prep", preprocessor),
        ("model", LogisticRegression(max_iter=1000))
    ])

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\nLogistic Regression")
    print(classification_report(y_test, y_pred))

    return model, model.score(X_test, y_test)


if __name__ == "__main__":
    train_logistic()

    