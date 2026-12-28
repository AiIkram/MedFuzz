
# MedFuzz Environment

## Environment

- Platform: Kaggle
- Python: 3.13.16
- PyTorch: 2.11.0+cu130
- CUDA: 13.0
- GPU: 2 x NVIDIA Tesla T4

## Dependencies

The required Python dependencies and their tested versions
are listed in `requirements.txt`.

PyTorch is provided by the Kaggle environment.

## Installation

Install the dependencies using:

pip install -r requirements.txt

## Environment Validation

Run:

python env_check.py

The validation script checks:

- CUDA and GPU availability
- PyTorch 3D convolution
- NIfTI reading and writing
- SimpleITK image handling
- MONAI transformations
- nnU-Net imports

A GPU is required for complete validation.
