# Fraud Detection with an Autoencoder

**Level:** Intermediate-Advanced

## What this project does
An unsupervised approach to fraud: train an autoencoder on normal transactions only, then flag transactions with a high reconstruction error.

## Data
Credit card transaction data used in the notebook.

## Tools
Python 3, TensorFlow/Keras, Scikit-learn, Imbalanced-learn, Matplotlib

## What I did
- Trained an autoencoder on normal transactions.
- Measured the reconstruction error for normal and fraud cases.
- Chose a threshold and evaluated with precision, recall and the confusion matrix.

## How to run
Run the notebook. Add the credit card CSV file that the notebook expects.

## Results
The notebook has no saved output, so there is no score in the file yet.

To get the numbers: add the credit card CSV file, run all cells,
and record the precision, recall and the reconstruction error threshold.

## Next steps
Compare with a supervised model (Random Forest / XGBoost) and report both precision and recall.

---
Built while studying Data Science / AI. Feedback is welcome.
