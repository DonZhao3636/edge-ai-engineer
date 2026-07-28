# Edge AI Engineer

## Nine-Month Goal

I am a UCSD Electrical and Computer Engineering undergraduate building the practical skills required to become an Edge AI Systems Engineer.

Over the next nine months, I will develop documented engineering projects involving computer vision, neural-network inference, performance measurement, and deployment to edge hardware. My target platforms include Apple Silicon, Qualcomm, and NVIDIA hardware.

## Month 1 Project

### Real-Time Edge AI Vision System

The planned system architecture is:

Camera → OpenCV → Neural Network → Inference → Visualization

## Skills Being Developed

* Linux and WSL
* Git and GitHub
* Python
* OpenCV
* PyTorch
* Convolutional neural-network fundamentals
* Engineering documentation and workflow

## Day 1: Development Environment

* [x] Installed Ubuntu through WSL 2
* [x] Configured WSL networking
* [x] Installed Git, Python, and pip
* [x] Connected VS Code to Ubuntu
* [x] Installed the VS Code Python extension
* [x] Created an isolated Python virtual environment
* [x] Configured Git identity and email privacy
## Day 2: Image Representation

### Concepts learned

- A digital image is an array of pixel values.
- A color image usually has the shape `(height, width, channels)`.
- OpenCV stores color channels in BGR order.
- Image indexing follows `image[rows, columns]`.
- Increasing both image dimensions by 2 increases the pixel count and memory use by 4.

### Work completed

- Installed and verified OpenCV.
- Created `camera_capture.py` with camera-error handling and safe cleanup.
- Confirmed that WSL does not expose the Windows webcam.
- Created a synthetic image using NumPy.
- Manipulated pixel regions using array slicing.
- Saved the generated image with OpenCV.

### Test result

The generated image has three equally sized horizontal regions: blue, green, and red.