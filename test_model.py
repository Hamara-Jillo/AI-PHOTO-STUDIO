
from engine.model import BackgroundRemovalModel
import torch

print("Starting BiRefNet test...")

model = BackgroundRemovalModel()

print("\nModel information:")
print("Device:", next(model.get_model().parameters()).device)
print("Training mode:", model.get_model().training)

print("\nSUCCESS: BiRefNet is ready for inference.")
