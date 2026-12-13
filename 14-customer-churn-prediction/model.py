"""Telco Churn - train a model without data leakage.

The old notebook dropped the target but kept `Churn Reason` and `Churn Score`.
Both columns are filled only after a customer leaves, so the model could read
the answer and reached training accuracy 1.000. This script drops them.

Usage:
    python model.py
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score, confusion_matrix)
from sklearn.utils.class_weight import compute_class_weight
import tensorflow as tf
from tensorflow.keras import layers, models, callbacks

DATA = "Telco_customer_churn.xlsx"
TARGET = "Churn Value"

# Columns that must not be used:
# - identifiers
# - answers that exist only after the customer left (leakage)
LEAK = ["CustomerID", "Count", "Country", "State", "Zip Code", "Lat Long", "City",
        "Churn Label", "Churn Value", "Churn Reason", "Churn Score",
        "Latitude", "Longitude"]


def load():
    df = pd.read_excel(DATA)
    y = df[TARGET].astype(int)
    X = df.drop(columns=[c for c in LEAK if c in df.columns])
    X["Total Charges"] = pd.to_numeric(X["Total Charges"], errors="coerce")
    X["Total Charges"] = X["Total Charges"].fillna(X["Total Charges"].median())
    X = pd.get_dummies(X, drop_first=True)
    return X.astype("float32"), y


def best_threshold(y, prob):
    """Return the threshold with the best F1 score, and that score.

    0.5 is not the best threshold when only 26% of the customers leave.
    """
    best_t, best_f1 = 0.5, -1.0
    for t in np.arange(0.2, 0.81, 0.01):
        f = f1_score(y, (prob > t).astype(int))
        if f > best_f1:
            best_t, best_f1 = float(t), f
    return best_t, best_f1


def build_network(n_features):
    """Build the same small network that compare_models.py uses."""
    tf.random.set_seed(42)
    model = models.Sequential([
        layers.Input(shape=(n_features,)),
        layers.Dense(32, activation="relu"),
        layers.Dropout(0.3),
        layers.Dense(16, activation="relu"),
        layers.Dropout(0.2),
        layers.Dense(1, activation="sigmoid"),
    ])
    model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
                  loss="binary_crossentropy", metrics=["accuracy"])
    return model


def main():
    X, y = load()
    print("Rows:", len(X), "| features:", X.shape[1], "| churn rate: %.3f" % y.mean())

    # Three parts: train, validation (for early stopping and the threshold), test.
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2,
                                          random_state=42, stratify=y)
    Xtr, Xv, ytr, yv = train_test_split(Xtr, ytr, test_size=0.15,
                                        random_state=7, stratify=ytr)

    sc = StandardScaler()
    Xtr, Xv, Xte = sc.fit_transform(Xtr), sc.transform(Xv), sc.transform(Xte)

    model = build_network(Xtr.shape[1])

    # Two things stop the overfitting:
    # 1. class weights, because only about 27% of customers leave
    # 2. early stopping on the validation loss
    weights = compute_class_weight("balanced", classes=np.unique(ytr), y=ytr)
    class_weight = {0: weights[0], 1: weights[1]}

    es = callbacks.EarlyStopping(monitor="val_loss", patience=10,
                                 restore_best_weights=True)
    rl = callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=4,
                                     min_lr=1e-5)
    hist = model.fit(Xtr, ytr, validation_data=(Xv, yv), epochs=100,
                     batch_size=64, class_weight=class_weight,
                     callbacks=[es, rl], verbose=0)
    print("Epochs run:", len(hist.history["loss"]))
    print("Training curves (last epoch): train acc %.4f | val acc %.4f" %
          (hist.history["accuracy"][-1], hist.history["val_accuracy"][-1]))

    vprob = model.predict(Xv, verbose=0).ravel()
    best_t, best_f1 = best_threshold(yv, vprob)
    print("Best threshold from validation: %.2f (val F1 %.4f)" % (best_t, best_f1))

    prob = model.predict(Xte, verbose=0).ravel()
    pred = (prob > best_t).astype(int)

    print("\nTest set (threshold %.2f):" % best_t)
    print("  Accuracy : %.4f" % accuracy_score(yte, pred))
    print("  Precision: %.4f" % precision_score(yte, pred))
    print("  Recall   : %.4f" % recall_score(yte, pred))
    print("  F1       : %.4f" % f1_score(yte, pred))
    print("  ROC AUC  : %.4f" % roc_auc_score(yte, prob))
    print("  Baseline (always 'stay'): %.4f (1 - churn rate)" % (1 - y.mean()))
    print("\nConfusion matrix [rows=true, cols=pred]:")
    print(confusion_matrix(yte, pred))


if __name__ == "__main__":
    main()
