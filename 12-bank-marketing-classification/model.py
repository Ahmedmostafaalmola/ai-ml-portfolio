"""Bank Marketing - train and evaluate a classifier.

Usage:
    python model.py

Prints accuracy, precision, recall and F1 for the "yes" class (subscribed).
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

DATA = "bank.csv"
TARGET = "deposit"


def main():
    df = pd.read_csv(DATA)
    X = df.drop(columns=[TARGET])
    y = (df[TARGET] == "yes").astype(int)

    cat = X.select_dtypes(include="object").columns.tolist()
    num = [c for c in X.columns if c not in cat]

    prep = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
        ("num", "passthrough", num),
    ])

    model = Pipeline([
        ("prep", prep),
        ("clf", RandomForestClassifier(
            n_estimators=300, class_weight="balanced", random_state=42, n_jobs=-1)),
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y)

    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    print("Rows:", len(df))
    print("Accuracy : %.4f" % accuracy_score(y_test, pred))
    print("Precision: %.4f" % precision_score(y_test, pred))
    print("Recall   : %.4f" % recall_score(y_test, pred))
    print("F1       : %.4f" % f1_score(y_test, pred))
    print("Baseline (always 'no'): %.4f" % (1 - y.mean()))


if __name__ == "__main__":
    main()
