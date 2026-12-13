# Question Answering with a Fine-Tuned BERT

**Level:** Advanced

## What this project does
Takes a context paragraph and a question, and returns the answer span from the context with BERT.

## Data
SQuAD style data used in the notebook.

## Tools
Python 3, PyTorch / TensorFlow, Hugging Face Transformers, Tokenizers

## What I did
- Loaded a fine-tuned BERT model for question answering.
- Tokenized the question and context together.
- Read the start and end logits and decoded the answer span.
- Tested the model on new paragraphs.

## How to run
Run `01. Question_Answering_with_a_Fine_Tuned_BERT.ipynb`. Install `transformers` and `torch` first.

## Results
The notebook has no printed score.

The model is the fine-tuned SQuAD model from Hugging Face. The BERT paper reports F1 93.2 on SQuAD v1.1.
Add your own test result here: run the example questions and write the answer quality you see.

## Next steps
Add a small script that takes a paragraph and a question from the terminal, and wrap it in a simple web page.

---
Built while studying Data Science / AI. Feedback is welcome.
