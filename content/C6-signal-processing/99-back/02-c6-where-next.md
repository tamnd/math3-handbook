---
title: Where to go next
---

You can now describe a linear system by its impulse response and by its frequency response, and decide if it is stable. You can sample a signal and bound what is lost, read a computed spectrum, and design a filter for a given purpose. You can cut a sound into pieces, build a wavelet basis from a filter, and restore or compress a picture. You proved that $\ell^1$ minimization finds a sparse vector from few measurements when the matrix has the restricted isometry property, and that random matrices with enough rows have it with high probability. These skills open several roads.

## C5 Data Analysis

Section 10.9 named two neighbors of the milestone. The Johnson-Lindenstrauss lemma maps many points to a space of few dimensions and nearly keeps their distances, with the same kind of tail bound as Section 10.6. Matrix completion fills the gaps of a table of low rank, with the nuclear norm in place of the 1-norm. C5 Data Analysis proves the lemma in its Chapter 10 and studies matrix completion in its Chapter 12, among many other methods that find structure in data. It needs P2 Statistics and D3 Graph Theory as well as C3 and C4.

## D5 Coding Theory

A code also recovers a message from linear measurements when few entries are wrong. The syndrome of a received word depends only on the errors, and the decoder looks for the sparsest error with this syndrome. D5 Coding Theory studies the same question over finite fields, where no norm helps and algebra does the work. It needs D2 Combinatorics and A5 Galois Theory.

## N13 Harmonic Analysis

Chapter 7 showed that wavelets form a basis of $L^2(\mathbb{R})$, and Chapter 6 used the Hilbert transform on the same space. N13 is the volume of the series on operators such as the Hilbert transform on the spaces $L^p$. It needs only N8 and its closure. It is not written yet.

## N24 Integral Equations

Section 3.6 solved finite Toeplitz systems. N24 is the volume on integral equations, and its plan includes infinite Toeplitz matrices as operators. It needs only N8 and its closure. It is not written yet.

## C24 Control Theory

Chapters 1, 4 and 5 took a system as given and shaped its output with a filter. Control theory feeds the output back to the input to steer the system. C24 is the volume of the series on this subject. It needs N10, C4 and P4. It is not written yet, and this book makes no claim on what it will contain.

## Choosing a road

If you liked the filters and the rounding errors, go back to C3 and read its chapters on iterative methods again with Toeplitz matrices in mind. If you liked the random matrices of Chapter 10, read C5. If you liked the uniqueness of the sparsest representation, read D5. If you liked the proofs of Chapters 6 and 7, continue with N7 Functional Analysis beyond the chapters that this book used, and later with N13, when it is written.

## Books

Oppenheim and Schafer [@oppenheimschafer2010] is the standard book for engineers on systems, filters and the discrete transform, with many problems. Mallat [@mallat2009] covers most of Parts III and IV, from time-frequency analysis to wavelets and sparse representations. Daubechies [@daubechies1992] gives ten lectures on frames and wavelets, with the construction of her bases. Gröchenig [@grochenig2001] treats time-frequency analysis with full proofs, and goes far beyond Chapter 6. Foucart and Rauhut [@foucartrauhut2013] prove the theorems of compressed sensing with care, from the null space property to random rows of the Fourier matrix.
