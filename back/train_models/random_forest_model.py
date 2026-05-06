from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

from preprocess import prepare_data


def train_rf():
    X_train, X_test, y_train, y_test, preprocessor = prepare_data()

    model = Pipeline([
        ("prep", preprocessor),
        ("model", RandomForestClassifier(
            n_estimators=200,
            max_depth=None,
            random_state=42,
            class_weight="balanced"
        ))
    ])

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\nRandom Forest")
    print(classification_report(y_test, y_pred))

    return model, model.score(X_test, y_test)


if __name__ == "__main__":
    train_rf()