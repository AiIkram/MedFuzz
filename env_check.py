
import torch
import numpy as np
import nibabel as nib
import SimpleITK as sitk
import monai
import nnunetv2
from importlib.metadata import version
# 1. GPU validation
assert torch.cuda.is_available(), (
    "CUDA is not available! GPU is required."
)

device = torch.device("cuda")

print("GPU:", torch.cuda.get_device_name(0))
print("CUDA:", torch.version.cuda)

# 2. PyTorch 3D convolution
x = torch.randn(
    1, 1, 32, 32, 32,
    device=device
)

conv = torch.nn.Conv3d(1, 4, 3).to(device)
y = conv(x)

assert y.shape == (1, 4, 30, 30, 30)

print("3D convolution:", tuple(y.shape))

# 3. NIfTI validation
image = np.random.rand(
    16, 16, 16
).astype(np.float32)

nib.save(
    nib.Nifti1Image(image, np.eye(4)),
    "test.nii.gz"
)

loaded = nib.load("test.nii.gz")

assert loaded.shape == image.shape

print("NIfTI test passed!")

# 4. SimpleITK validation
sitk_image = sitk.GetImageFromArray(image)

assert sitk_image.GetSize() == (16, 16, 16)

print("SimpleITK test passed!")

# 5. MONAI functional test
from monai.transforms import (
    Compose,
    EnsureChannelFirst,
    ScaleIntensity,
    Resize
)

transform = Compose([
    EnsureChannelFirst(channel_dim="no_channel"),
    ScaleIntensity(),
    Resize((32, 32, 32))
])

result = transform(image)

assert result.shape == (1, 32, 32, 32)

print("MONAI:", monai.__version__)
print("MONAI functional test passed!")

# 6. nnU-Net validation
from nnunetv2.inference.predict_from_raw_data import (
    nnUNetPredictor
)

print("nnU-Net:", version("nnunetv2"))
print("nnU-Net import passed!")

print("\nAll environment checks passed!")
