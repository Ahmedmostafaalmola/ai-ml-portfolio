# NLP Text Classification: RNN, LSTM and GRU

**Level:** Advanced

## What this project does
Text preprocessing with tokenizer and padding, then three recurrent models trained on the same data to see the difference.

## Data
Text dataset used in the notebook.

## Tools
Python 3, TensorFlow/Keras, NLTK, Matplotlib

## What I did
- Cleaned the text: lower case, remove punctuation, tokenize, pad sequences.
- Built and trained a SimpleRNN, an LSTM and a GRU.
- Compared the training curves and the validation scores.

## How to run
Run the notebooks. The tokenizer and padding steps run one time.

## Results
| Model | Validation accuracy |
|-------|---------------------|
| SimpleRNN | 0.8899 |
| LSTM | 0.9101 |
| GRU | 0.7175 (3 epochs only) |

The LSTM gives the best result. The GRU needs more epochs to be comparable.

## Next steps
Compare with a pre-trained embedding (GloVe) and add a confusion matrix.

---
Built while studying Data Science / AI. Feedback is welcome.
