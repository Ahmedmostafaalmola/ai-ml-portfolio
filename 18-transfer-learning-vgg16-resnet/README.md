# Transfer Learning with VGG16 and ResNet101

**Level:** Advanced

## What this project does
Reused two pre-trained ImageNet models as feature extractors, then fine-tuned the top layers for a new image task.

## Data
Image dataset used in the notebooks.

## Tools
Python 3, TensorFlow/Keras, NumPy, Matplotlib

## What I did
- Loaded VGG16 and ResNet101 without the top layer.
- Froze the base and added a small classifier head.
- Trained the head, then unfroze a few layers for fine tuning.
- Compared both models on the same data.

## How to run
Run `VGG16(2).ipynb` or `ResNet101(3).ipynb`. The weights download on the first run.

## Results
| Model | Test accuracy |
|-------|---------------|
| VGG16 (frozen base + new head) | 0.9669 |
| ResNet101 | 0.6780 |

VGG16 learned fast with a small head. ResNet101 needed a lower learning rate and a first warm-up epoch;
the first epoch shows a very large validation loss (19,265) before it settles.

## Next steps
Repeat with EfficientNet and add a short table that compares the three models.

---
Built while studying Data Science / AI. Feedback is welcome.
