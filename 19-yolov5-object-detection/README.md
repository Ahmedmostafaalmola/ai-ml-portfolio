# Custom Object Detection with YOLOv5

**Level:** Advanced

## What this project does
Trained YOLOv5 on a custom labelled dataset, then ran inference on new images.

## Data
Custom labelled image dataset in YOLO format.

## Tools
Python 3, PyTorch, YOLOv5, OpenCV

## What I did
- Prepared the dataset in YOLO format with a `data.yaml` file.
- Trained YOLOv5 from the pre-trained weights.
- Checked the precision, recall and mAP curves.
- Ran detection on new images.

## How to run
Open `YOLOv5_Custom_Training_(1).ipynb`. A GPU is much faster. The Colab path is the easy one.

## Results
The saved run stopped after the anchor check, so there is no mAP in the notebook.

Run the training cell to the end, then write the mAP50 here.

## Next steps
Export the model to ONNX and add 3 example detections with the confidence values.

---
Built while studying Data Science / AI. Feedback is welcome.
