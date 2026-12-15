"""F4, Chapter 1, fig:ide-toolchain. The four layers under a Lean project, each with its version and the file that fixes it.

From the bottom: elan, the installer that keeps toolchains; the toolchain leanprover/lean4:v4.36.0, which holds the
Lean compiler and Lake; Mathlib at the tag v4.36.0; and the project on top. On the right of each layer is the file
that fixes its version. The versions are those of math3-lean on server3 (lean-toolchain and lake-manifest.json,
2026-12-15). The program checks that Lean and Mathlib carry the same version number, which the Mathlib tags promise.
"""

from mhb.figlib import FULL, figure, tint

LEAN = "v4.36.0"
MATHLIB = "v4.36.0"
assert LEAN == MATHLIB
LAYERS = [  # bottom to top: name, what it does, the file that fixes it
    ("elan", "installs toolchains and picks one for each folder", "(none: elan updates itself)"),
    ("Lean " + LEAN, "the compiler, the kernel, and the build tool Lake", "lean-toolchain"),
    ("Mathlib " + MATHLIB, "the library: definitions, theorems, tactics", "lakefile.toml, lake-manifest.json"),
    ("your project", "your own Lean files", "MyProject/*.lean"),
]

ALT = ("Four stacked boxes. From the bottom: elan, which installs toolchains and picks one for each folder; Lean "
       "v4.36.0, the compiler, the kernel and the build tool Lake; Mathlib v4.36.0, the library of definitions, "
       "theorems and tactics; and your project, your own Lean files. Beside each box is the file that fixes its "
       "version: none for elan, lean-toolchain for Lean, lakefile.toml and lake-manifest.json for Mathlib.")

H = 0.42
W = 3.3


@figure("f4-ide-toolchain", size=(FULL, 2.2), alt=ALT)
def toolchain(c):
    for i, (name, what, pin) in enumerate(LAYERS):
        y = i * (H + 0.08)
        top = i == len(LAYERS) - 1
        c.rounded_rect(0, y, W, y + H, 0.05, color="accent" if top else "ink", width=0.6,
                       fill=tint("accent", 0.88) if top else tint("muted", 0.92))
        c.text((0.1, y + H * 0.68), r"\textbf{" + name + "}", pos="right", size="footnotesize")
        c.text((0.1, y + H * 0.28), what, pos="right", size="scriptsize")
        c.text((W + 0.15, y + H / 2), r"\texttt{" + pin.replace("_", r"\_") + "}" if "(" not in pin else pin,
               pos="right", size="scriptsize", color="muted")
        c.segment((W, y + H / 2), (W + 0.1, y + H / 2), color="muted", width=0.4)
    c.text((W + 0.15, len(LAYERS) * (H + 0.08) + 0.05), r"\textit{fixed by}", pos="right", size="scriptsize",
           color="muted")
