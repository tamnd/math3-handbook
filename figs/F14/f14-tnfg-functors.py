"""F14, Chapter 10, fig:tnfg-functors. Two homomorphisms, and the functors on representations.

The program restricts the characters of S_3 to the rotations and composes the character of Z/2 with the sign, and finds
the images of the irreducible representations from the scalar products.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

from _f14 import Diagram

z = np.exp(2j * np.pi / 3)
S3 = {"K": lambda k, s: 1, "L": lambda k, s: (-1) ** s, "V": lambda k, s: 0 if s else z ** k + z ** -k}   # c^k t^s
C3 = {"K": lambda k: 1, "M": lambda k: z ** k, "M^*": lambda k: z ** -k}
C2 = {"K": lambda s: 1, "L'": lambda s: (-1) ** s}
RESTRICT = {v: [m for m, f in C3.items() if abs(sum(S3[v](k, 0) * np.conj(f(k)) for k in range(3))) > 1] for v in S3}
INFLATE = {l: [v for v, f in S3.items() if abs(sum(C2[l](s) * np.conj(f(k, s)) for k in range(3) for s in (0, 1))) > 1]
           for l in C2}
assert RESTRICT == {"K": ["K"], "L": ["K"], "V": ["M", "M^*"]} and INFLATE == {"K": ["K"], "L'": ["L"]}

ALT = ("Above: a row of arrows from Z/3 by the inclusion to S_3 and by the sign to Z/2. Below: the categories Rep(Z/3), "
       "Rep(S_3) and Rep(Z/2) with functors that go to the left. Under each category stand its irreducible "
       "representations. Under Rep(Z/2) these are K and L prime, and arrows send them to K and L under Rep(S_3). There "
       "stands also V, and no arrow goes to it. From there arrows send K and L to K under Rep(Z/3), and V to both M and M "
       "star.")
X = (0.0, 4.2, 8.4)


@figure("f14-tnfg-functors", size=(FULL, 2.7), alt=ALT)
def functors(a):
    d = Diagram(a)
    for k, (g, name) in enumerate((("\\mathbb{Z}/3", "\\mathbb{Z}/3"), ("S_3", "S_3"), ("\\mathbb{Z}/2", "\\mathbb{Z}/2"))):
        d.obj(f"g{k}", (X[k], 4.3), g)
        d.obj(f"r{k}", (X[k], 3.0), f"\\operatorname{{Rep}}({name})", color="accent")
        d.half[f"r{k}"] = (0.75, 0.2)
    d.arr("g0", "g1", "\\text{inclusion}")
    d.arr("g1", "g2", "\\text{sign}")
    d.arr("r1", "r0", color="accent")
    d.arr("r2", "r1", color="accent")
    a.path([(-0.9, 2.55), (9.3, 2.55)], color="light", width=style.CONSTR)
    for k, names in enumerate((C3, S3, C2)):
        for i, n in enumerate(names):
            d.obj(f"{k}{n}", (X[k], 2.0 - 0.85 * i), n)
    for v, images in RESTRICT.items():
        for m in images:
            d.arr(f"1{v}", f"0{m}")
    for l, images in INFLATE.items():
        for v in images:
            d.arr(f"2{l}", f"1{v}")
