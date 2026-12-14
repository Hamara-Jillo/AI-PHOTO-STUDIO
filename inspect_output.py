
from PIL import Image
from pathlib import Path
import numpy as np
import sys

path = Path(sys.argv[1])

with Image.open(path) as image:

    print("Format:", image.format)
    print("Mode:", image.mode)
    print("Dimensions:", image.size)

    if image.mode != "RGBA":
        print("ERROR: Output is not RGBA.")
        sys.exit(1)

    alpha = np.asarray(image.getchannel("A"))

    total = alpha.size

    transparent = np.count_nonzero(alpha == 0)
    opaque = np.count_nonzero(alpha == 255)
    partial = np.count_nonzero(
        (alpha > 0) & (alpha < 255)
    )

    print("\nAlpha channel:")
    print(f"Fully transparent: {transparent / total:.2%}")
    print(f"Fully opaque:      {opaque / total:.2%}")
    print(f"Partially opaque:  {partial / total:.2%}")

    print("\nTransparency verification passed.")
