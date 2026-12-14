# Notation

This folder holds `registry.yaml`, the notation registry. Each symbol of the book has one entry: its LaTeX, its macro, its meaning, its concept and the volume that introduces it. A symbol has one meaning in the whole book, except where the registry lists a local meaning with its scope.

The toolchain writes the macros of the registry into the LaTeX of the book and into its MathML table, generates the table of symbols of each chapter, and builds the notation appendix of each volume. A symbol without a macro in the registry is a warning.

The full rules are in `docs/writing.md` (section 7).
