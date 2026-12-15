---
title: Notes
---

## History

In his Cours d'analyse of 1821 Augustin-Louis Cauchy stated that the sum of a convergent series of continuous functions is continuous [@bradley2009]. Niels Henrik Abel pointed out in 1826 that a series of sines from the work of Fourier is a counterexample, since its sum jumps. Bradley and Sandifer discuss the theorem and the objection in their notes to the translation [@bradley2009]. The missing hypothesis is uniform convergence. Karl Weierstrass studied it and made it a standard tool in his lectures at Berlin from 1856 on [@oconnor1998w]; the M-test carries his name.

Ulisse Dini proved the theorem of @prop:fs-dini in his book of 1878 on the foundations of the theory of functions of a real variable [@oconnor2000u].

Weierstrass presented his continuous function without a derivative to the Berlin Academy in 1872. Paul du Bois-Reymond published it in 1875 [@duboisreymond1875]. Weierstrass needed $b$ to be an odd integer and $ab > 1 + 3\pi/2$; G. H. Hardy proved in 1916 that $0 < a < 1$ and $ab \ge 1$ are enough [@hardy1916]. Teiji Takagi published the simpler function of @sec:fs-nowhere-differentiable in 1903, and it was found again several times later; Allaart and Kawamura survey its history and its properties [@allaart2012].

Weierstrass proved the approximation theorem in 1885, with a proof by integrals against the function $e^{-x^2}$. Sergei Bernstein gave the proof of @sec:fs-approximation in 1912, with an argument from probability: the coin tosses of @def:bernstein-polynomial. Pinkus describes these proofs and many others [@pinkus2000]. Paul de Casteljau, at Citroën, and Pierre Bézier, at Renault, used the Bernstein basis to design the shapes of car bodies around 1960; de Casteljau's algorithm dates from 1959 [@farouki2012].

## Where it goes

Chapter 15 applies the M-test to power series $\sum a_k x^k$: they converge uniformly on each closed interval inside the interval of convergence, so their sums are continuous. By @cor:fs-termwise they may be integrated and differentiated term by term. Chapter 16 defines $\exp$, $\sin$ and $\cos$ as such sums and gets their derivatives this way. In later volumes the uniform norm becomes the norm of the space of continuous functions on $[a, b]$, and @prop:uniform-cauchy says that this space is complete. The Weierstrass approximation theorem grows into the Stone-Weierstrass theorem, which replaces polynomials by other families of functions, and Fourier series raise the questions of this chapter for sums of sines and cosines. Bernstein polynomials and de Casteljau's algorithm are the basis of the Bézier curves in drawing programs and in the design of fonts.

## Other books

Rudin [@rudin1976, Chapter 7] covers the whole chapter in a compact form. His Theorem 7.13 is Dini's theorem. His Theorem 7.18 gives a nowhere differentiable function built from a sawtooth at the scales $4^{-n}$, and his Theorem 7.26 is the approximation theorem, proved with integrals against polynomial kernels. Abbott [@abbott2015, Chapter 6] discusses each loss of @sec:fs-pointwise at length, and his Section 5.4 builds a sawtooth function close to Takagi's. Spivak [@spivak2008, Chapter 24] treats uniform convergence with a view to power series. Pinkus [@pinkus2000] is a readable history of approximation by polynomials, and Farouki [@farouki2012] follows the Bernstein basis from 1912 to computer graphics.
