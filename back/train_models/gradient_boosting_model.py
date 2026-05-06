from sklearn.pipeline import Pipeline
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import classification_report

from preprocess import prepare_data


def train_gb():
    X_train, X_test, y_train, y_test, preprocessor = prepare_data()

    model = Pipeline([
        ("prep", preprocessor),
        ("model", GradientBoostingClassifier(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=3,
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\nGradient Boosting")
    print(classification_report(y_test, y_pred))

    return model, model.score(X_test, y_test)


if __name__ == "__main__":
    train_gb()