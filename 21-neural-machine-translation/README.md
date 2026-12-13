# Neural Machine Translation (English to French)

**Level:** Advanced

## What this project does
A sequence-to-sequence model with an encoder, a decoder and attention, trained on a small English-French corpus.

## Data
`fra-eng/fra.txt` (English-French sentence pairs).

## Tools
Python 3, TensorFlow/Keras, NumPy, Matplotlib

## What I did
- Read and cleaned the sentence pairs.
- Built the encoder and decoder with GRU layers.
- Trained with teacher forcing.
- Sampled translations and checked them by hand.

## How to run
Run `NMT_RNN_Implementation.ipynb`. The `fra.txt` file is in `fra-eng/`.

## Results
After 6 epochs: training accuracy 0.9746, validation accuracy 0.8744.

The accuracy is per token, not per sentence. Short sentences translate well.
Long sentences lose words.

## Next steps
Add a BLEU score and try the Hugging Face `transformers` version for comparison.

---
Built while studying Data Science / AI. Feedback is welcome.
