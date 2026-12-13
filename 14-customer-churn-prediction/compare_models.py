"""Compare the neural network in model.py with XGBoost.

Both models use the same clean data, the same split and the same test rows,
so their ROC AUC can be compared directly. The data cleaning, the network and
the threshold rule come from model.py, so the two scripts cannot drift apart.

Usage:
    python compare_models.py
"""

import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (roc_auc_score, accuracy_score, f1_score,
                             precision_score, recall_score)
from sklearn.utils.class_weight import compute_class_weight
from tensorflow.keras import callbacks
from xgboost import XGBClassifier

from model import load, best_threshold, build_network


def scores(name, yte, prob, t):
    pred = (prob > t).astype(int)
    print("%-14s ROC AUC %.4f | Acc %.4f | P %.4f | R %.4f | F1 %.4f"
          % (name, roc_auc_score(yte, prob), accuracy_score(yte, pred),
             precision_score(yte, pred), recall_score(yte, pred),
             f1_score(yte, pred)))
    return roc_auc_score(yte, prob)


def main():
    X, y = load()
    print("Rows:", len(X), "| features:", X.shape[1], "| churn rate: %.3f" % y.mean())

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2,
                                          random_state=42, stratify=y)
    Xtr, Xv, ytr, yv = train_test_split(Xtr, ytr, test_size=0.15,
                                        random_state=7, stratify=ytr)

    # The network needs scaled inputs. XGBoost gets the raw values.
    sc = StandardScaler()
    Str, Sv, Ste = sc.fit_transform(Xtr), sc.transform(Xv), sc.transform(Xte)

    # ---- Neural network: same as model.py ----
    nn = build_network(Str.shape[1])
    w = compute_class_weight("balanced", classes=np.unique(ytr), y=ytr)
    nn.fit(Str, ytr, validation_data=(Sv, yv), epochs=100, batch_size=64,
           class_weight={0: w[0], 1: w[1]}, verbose=0,
           callbacks=[callbacks.EarlyStopping(monitor="val_loss", patience=10,
                                              restore_best_weights=True),
                      callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5,
                                                  patience=4, min_lr=1e-5)])
    nn_t, _ = best_threshold(yv, nn.predict(Sv, verbose=0).ravel())
    nn_prob = nn.predict(Ste, verbose=0).ravel()
    nn_auc = scores("Neural net", yte, nn_prob, nn_t)

    # ---- XGBoost: the same rows, no scaling ----
    scale = (ytr == 0).sum() / (ytr == 1).sum()
    xgb = XGBClassifier(n_estimators=600, learning_rate=0.05, max_depth=3,
                        subsample=0.9, colsample_bytree=0.8,
                        scale_pos_weight=scale, eval_metric="auc",
                        early_stopping_rounds=50, random_state=42, n_jobs=4)
    xgb.fit(Xtr, ytr, eval_set=[(Xv, yv)], verbose=False)
    xgb_t, _ = best_threshold(yv, xgb.predict_proba(Xv)[:, 1])
    xgb_prob = xgb.predict_proba(Xte)[:, 1]
    xgb_auc = scores("XGBoost", yte, xgb_prob, xgb_t)

    print("\nTrees used: %d | threshold %.2f" % (xgb.best_iteration + 1, xgb_t))
    print("ROC AUC gap (XGBoost - neural net): %+.4f" % (xgb_auc - nn_auc))

    imp = xgb.feature_importances_
    imp = sorted(zip(X.columns, imp), key=lambda p: p[1], reverse=True)
    print("\nTop 10 XGBoost features:")
    for name, value in imp[:10]:
        print("%.4f  %s" % (value, name))


if __name__ == "__main__":
    main()
