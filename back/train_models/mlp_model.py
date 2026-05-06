from sklearn.pipeline import Pipeline
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import classification_report

from preprocess import prepare_data


def train_mlp():
    X_train, X_test, y_train, y_test, preprocessor = prepare_data()

    model = Pipeline([
        ("prep", preprocessor),
        ("model", MLPClassifier(
            hidden_layer_sizes=(128, 64),
            activation="relu",
            solver="adam",
            alpha=1e-4,
            learning_rate_init=1e-3,
            max_iter=300,
            early_stopping=True,
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("\nMLP (Deep Learning)")
    print(classification_report(y_test, y_pred))

    return model, model.score(X_test, y_test)


if __name__ == "__main__":
    train_mlp()