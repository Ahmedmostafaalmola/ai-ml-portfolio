# AI & Machine Learning Portfolio

A collection of 25 projects I built while studying Data Science and AI.
They start from Python basics and end with deep learning, NLP and small web apps.
Each folder is one project and has its own `README.md` with the data, the tools and the real result.

**Author:** Ahmed Almola — Computer Science graduate

---

## Highlights

| Project | What it shows | Result |
|---------|---------------|--------|
| [14 · Customer churn](14-customer-churn-prediction) | Found a data leak, fixed it, then compared a neural network with XGBoost on the same rows | ROC AUC 0.840–0.848 (network), 0.852 (XGBoost) |
| [17 · CNN image classifier](17-cnn-image-classifier) | Trained a CNN from scratch on six image classes | Test accuracy 0.694 (0.143 before the fix) |
| [22 · BERT question answering](22-bert-question-answering) | Fine-tuned BERT for extractive question answering | See the notebook |
| [24 · Hotel reservation web app](24-hotel-reservation-web-app) | Flask app that serves a trained model | Runs locally |

## Projects

| # | Project | Focus | Main tools |
|---|---------|-------|------------|
| 01 | [python-basics](01-python-basics) | Syntax, strings, loops, functions | Python |
| 02 | [oop-fundamentals](02-oop-fundamentals) | Classes, inheritance, objects | Python |
| 03 | [numpy-pandas-practice](03-numpy-pandas-practice) | Arrays, tables, data cleaning | NumPy, Pandas |
| 04 | [oop-quiz-game](04-oop-quiz-game) | Classes in a small game | Python |
| 05 | [calculator-cli](05-calculator-cli) | Functions and input handling | Python |
| 06 | [file-handling-python](06-file-handling-python) | Files, folders, text | Python |
| 07 | [statistics-foundations](07-statistics-foundations) | Mean, spread, normal distribution | NumPy, Matplotlib |
| 08 | [linear-algebra-basics](08-linear-algebra-basics) | Vectors, matrices, operations | NumPy |
| 09 | [linear-regression](09-linear-regression) | Simple, multiple and polynomial regression | Scikit-learn, Pandas |
| 10 | [classification-basics-titanic](10-classification-basics-titanic) | Tree, random forest, KNN | Scikit-learn |
| 11 | [medical-insurance-regression](11-medical-insurance-regression) | Regression on insurance charges | Scikit-learn |
| 12 | [bank-marketing-classification](12-bank-marketing-classification) | Classification on campaign data | Scikit-learn |
| 13 | [perceptron-and-tensorflow-basics](13-perceptron-and-tensorflow-basics) | First neural network | TensorFlow, Keras |
| 14 | [customer-churn-prediction](14-customer-churn-prediction) | Leakage, class weights, model comparison | TensorFlow, XGBoost |
| 15 | [fraud-detection-autoencoder](15-fraud-detection-autoencoder) | Anomaly detection | Keras |
| 16 | [computer-vision-basics](16-computer-vision-basics) | Images, filters, hand landmarks | OpenCV, MediaPipe |
| 17 | [cnn-image-classifier](17-cnn-image-classifier) | CNN from scratch | TensorFlow, Keras |
| 18 | [transfer-learning-vgg16-resnet](18-transfer-learning-vgg16-resnet) | VGG16 and ResNet101 on a new task | Keras |
| 19 | [yolov5-object-detection](19-yolov5-object-detection) | Custom object detection | YOLOv5, PyTorch |
| 20 | [nlp-rnn-lstm-gru](20-nlp-rnn-lstm-gru) | Text models | Keras, NLTK |
| 21 | [neural-machine-translation](21-neural-machine-translation) | Seq2seq translation (French to English) | Keras |
| 22 | [bert-question-answering](22-bert-question-answering) | Fine-tuned BERT for QA | Transformers, PyTorch |
| 23 | [llm-chatbot-notebook](23-llm-chatbot-notebook) | Large language model chatbot | Transformers |
| 24 | [hotel-reservation-web-app](24-hotel-reservation-web-app) | Model in a web app | Flask |
| 25 | [ai-chatbot-web-app](25-ai-chatbot-web-app) | Chatbot in a web app | Flask, Transformers |

## Tech stack

- **Language:** Python 3
- **Data:** Pandas, NumPy
- **Machine learning:** Scikit-learn, XGBoost
- **Deep learning:** TensorFlow / Keras, PyTorch
- **NLP:** Transformers, NLTK
- **Vision:** OpenCV, MediaPipe, YOLOv5
- **Web:** Flask, HTML, CSS
- **Notebooks:** Jupyter

## How to run a project

```bash
cd 14-customer-churn-prediction
pip install -r requirements.txt
python model.py        # or open the notebook
```

Each project README lists the exact files to open or run.

## How this repository is built

- One folder per project, numbered from the simplest to the most advanced.
- Every result number in a README comes from a real run, not from an estimate.
- Scripts that train a model are separate from the notebooks, so a result can be checked again.
- Data files are included when they are small enough to keep the project reproducible.

## Notes

- Notebook outputs are kept, so a notebook can be read without running it.
- Scores of a neural network move a little between runs, because the weights start at random values.
  Where this happens, the README gives the range.

---

Feedback is welcome. You can open an issue or send me a message on GitHub.
