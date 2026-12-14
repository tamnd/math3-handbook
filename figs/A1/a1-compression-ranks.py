"""A1, Chapter 13, fig:compression-ranks. A grey picture and its best approximations of rank 1, 5, 20 and 50.

The picture is the 128 x 128 matrix of Section 13.7 (c13kit.picture, the same as examples/A1/svd/testdata/
picture.pgm). Panels from left to right: the picture (rank 66), then A_k for k = 1, 5, 20, 50, the sums of the first
k terms sigma_i u_i v_i^T. The program draws the panels as pixels with Pillow (each pixel 3 x 3 dots, values rounded
and cut to 0..255) and writes base.png. It checks the spectral errors |A - A_k| / sigma_1 against the Go test:
0.1628, 0.0534, 0.0129, 0.0034.
"""

import numpy as np
from c13kit import picture

K = (1, 5, 20, 50)
A = picture()
U, S, Vt = np.linalg.svd(A)
APPROX = [U[:, :k] @ np.diag(S[:k]) @ Vt[:k] for k in K]
ERR = [np.linalg.norm(A - B, 2) / S[0] for B in APPROX]
assert np.allclose(ERR, (0.1628, 0.0534, 0.0129, 0.0034), atol=5e-5)


def draw(base):
    from PIL import Image

    scale, gap = 3, 18
    side = 128 * scale
    out = Image.new("L", (5 * side + 4 * gap, side), 255)
    for n, M in enumerate([A] + APPROX):
        img = Image.fromarray(np.clip(np.rint(M), 0, 255).astype(np.uint8), "L")
        out.paste(img.resize((side, side), Image.NEAREST), (n * (side + gap), 0))
    out.save(base + ".png", dpi=(300, 300))
