"""CNN - six category image classifier (fixed training).

The old notebook had three problems:
1. It trained for only 2 epochs, so the loss never moved.
2. It read training images with `plt.imread` (RGB, 0-1) but prediction images
   with `cv2.imread` (BGR, 0-255). The model saw a different input in each case.
3. It had no augmentation, so 14,000 images were not enough to generalise.

This script fixes all three and adds early stopping.

Data: Intel Image Classification on Kaggle.
    https://www.kaggle.com/puneet6060/intel-image-classification
Layout expected:
    <data>/seg_train/<class>/*.jpg
    <data>/seg_test/<class>/*.jpg

Usage:
    python train_cnn.py
    python train_cnn.py --data D:/data --epochs 8
"""

import argparse
import os
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, callbacks

MODEL_OUT = "cnn_six_categories.keras"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="cnn_img", help="folder with seg_train and seg_test")
    ap.add_argument("--epochs", type=int, default=15)
    ap.add_argument("--img", type=int, default=100)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--out", default=MODEL_OUT)
    args = ap.parse_args()

    train_dir = os.path.join(args.data, "seg_train")
    test_dir = os.path.join(args.data, "seg_test")
    if not os.path.isdir(train_dir):
        raise SystemExit(
            "Dataset not found: %s\n"
            "Download 'Intel Image Classification' from Kaggle and unpack it so "
            "that seg_train and seg_test exist inside the data folder." % train_dir)

    train = tf.keras.utils.image_dataset_from_directory(
        train_dir, image_size=(args.img, args.img), batch_size=args.batch,
        seed=42, label_mode="int", shuffle=True)
    test = tf.keras.utils.image_dataset_from_directory(
        test_dir, image_size=(args.img, args.img), batch_size=args.batch,
        seed=42, label_mode="int", shuffle=False)

    names = train.class_names
    print("Classes:", names, flush=True)
    print("Train batches:", len(train), "| Test batches:", len(test), flush=True)

    # Keep the data in memory once, so each epoch is much faster on CPU.
    train = train.cache().prefetch(tf.data.AUTOTUNE)
    test = test.cache().prefetch(tf.data.AUTOTUNE)

    # One scale for both train and test. This line fixes problem 2.
    norm = layers.Rescaling(1.0 / 255)

    # A light augmentation only. Heavy rotation and zoom made the loss
    # unstable on CPU with a small number of epochs.
    augment = tf.keras.Sequential([
        layers.RandomFlip("horizontal"),
        layers.RandomZoom(0.05),
    ])

    model = models.Sequential([
        layers.Input(shape=(args.img, args.img, 3)),
        augment,
        norm,
        layers.Conv2D(32, 3, padding="same", activation="relu"),
        layers.MaxPooling2D(),
        layers.Conv2D(64, 3, padding="same", activation="relu"),
        layers.MaxPooling2D(),
        layers.Conv2D(128, 3, padding="same", activation="relu"),
        layers.MaxPooling2D(),
        layers.GlobalAveragePooling2D(),
        layers.Dense(128, activation="relu"),
        layers.Dropout(0.4),
        layers.Dense(len(names), activation="softmax"),
    ])

    model.compile(optimizer=tf.keras.optimizers.Adam(1e-3),
                  loss="sparse_categorical_crossentropy",
                  metrics=["accuracy"])

    es = callbacks.EarlyStopping(monitor="val_loss", patience=4,
                                 restore_best_weights=True)
    rl = callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5,
                                     patience=2, min_lr=1e-6)

    hist = model.fit(train, validation_data=test, epochs=args.epochs,
                     callbacks=[es, rl], verbose=2)
    print("Epochs run:", len(hist.history["loss"]), flush=True)
    print("Best val accuracy: %.4f" % max(hist.history["val_accuracy"]), flush=True)

    print("\nTrain set in inference mode:", flush=True)
    model.evaluate(train, verbose=2)
    print("Test set:", flush=True)
    loss, acc = model.evaluate(test, verbose=2)
    print("\nTest loss %.4f | Test accuracy %.4f" % (loss, acc), flush=True)

    model.save(args.out)
    print("Saved:", args.out, flush=True)

    y_true, y_pred = [], []
    for images, labels in test:
        p = model.predict(images, verbose=0).argmax(axis=1)
        y_true.extend(labels.numpy().tolist())
        y_pred.extend(p.tolist())
    cm = tf.math.confusion_matrix(y_true, y_pred).numpy()
    print("\nConfusion matrix:")
    print(cm, flush=True)
    print("Rows and columns follow this order:", names, flush=True)

    # Per class accuracy
    for i, n in enumerate(names):
        total = cm[i].sum()
        print("  %-10s recall %.3f" % (n, cm[i][i] / total if total else 0), flush=True)


if __name__ == "__main__":
    main()
