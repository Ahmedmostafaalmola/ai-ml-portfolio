# CNN Image Classifier - Six Categories

**Level:** Intermediate-Advanced

## What this project does
A convolutional neural network built with Keras to classify images into six categories.

## Data
Intel Image Classification from Kaggle: 14,034 train images and 3,000 test images
in six classes (buildings, forest, glacier, mountain, sea, street).
https://www.kaggle.com/puneet6060/intel-image-classification

## Tools
Python 3, TensorFlow/Keras, NumPy, Matplotlib

## What I did
- Read the images with OpenCV and one scale, 0 to 1, for both training and prediction.
- Built a CNN: three Conv2D blocks, GlobalAveragePooling, Dropout.
- Added light augmentation and early stopping.
- Trained on the full dataset, then read the confusion matrix and the per class recall.

## How to run
```bash
pip install -r requirements.txt
python train_cnn.py --data cnn_img --epochs 15
```

`cnn_img` must hold `seg_train/<class>/` and `seg_test/<class>/`.
The old notebook `CNN(Six_categories).ipynb` is kept for history. Use `train_cnn.py`.

## Results
The first run gave test accuracy 0.143 (1 of 7 classes). The model did not learn.
Three bugs caused it:

1. Training stopped after 2 epochs.
2. Train images were read with `plt.imread` (RGB, 0 to 1) but prediction images with
   `cv2.imread` (BGR, 0 to 255). The model saw a different input in each case.
3. No normalisation and no augmentation.

The fixed pipeline is in `train_cnn.py`. Full Intel dataset: 14,034 train images,
3,000 test images, six classes. Run on CPU for 8 epochs.

| Score | Value |
|-------|-------|
| Test accuracy | 0.694 |
| Train accuracy (inference mode) | 0.702 |
| Random guess | 0.167 |

Per class recall:

| Class | Recall |
|-------|--------|
| forest | 0.945 |
| glacier | 0.745 |
| mountain | 0.697 |
| buildings | 0.634 |
| sea | 0.573 |
| street | 0.573 |

Most errors are sea read as glacier (90 cases) and buildings read as street (103 cases).
The two pairs look alike in small images.

This is still 8 epochs on a CPU. A GPU run for 20 to 30 epochs with the same script
should reach about 0.85.

## Next steps
Run the same script on a GPU for 20 to 30 epochs to reach about 0.85.
Then export the model and serve it with Flask.

---
Built while studying Data Science / AI. Feedback is welcome.
