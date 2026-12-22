---
title: Where to go next
---

You can now compute Fourier coefficients and Fourier transforms, and decide when a Fourier series converges and in which sense. You can sum a series with the kernels of Fejér and Poisson, and you can use Parseval's identity and Plancherel's theorem. You can prove the Poisson summation formula and compute the transform of a tempered distribution. You have met the transform on finite abelian groups with the fast Fourier transform, Pontryagin duality, the uncertainty principles, and the first uses of the transform on differential equations. These skills open several roads.

## N9 Partial Differential Equations and N11 Elliptic Equations

Chapter 12 solved the heat, wave and Laplace equations on $\mathbb{R}^n$ and in a half-plane, where the transform turns each derivative into a multiplication. N9 solves the three model equations on domains with a boundary as well. Its milestone solves the Dirichlet problem in a ball by Poisson's formula, the heat equation by the heat kernel and the wave equation in $\mathbb{R}^3$ by Kirchhoff's formula. It needs N4 Ordinary Differential Equations as well as this book. N11 starts from N9 and studies weak solutions of elliptic equations in Sobolev spaces, such as the spaces $H^s$ of Section 8.7. Its milestone is the theorem of De Giorgi, Nash and Moser: such a solution is Hölder continuous even when the coefficients are only bounded and measurable.

## N12 Spectral Theory

The multipliers of Chapter 12 are functions of $-\Delta$, read through the transform. The heat equation applies $e^{t\Delta}$, and the Schrödinger equation applies $e^{it\Delta}$. N12 makes such functions of an operator precise for every self-adjoint operator, bounded or not. Its milestone is the spectral theorem for unbounded self-adjoint operators, with Stone's theorem on unitary groups. It returns to the harmonic oscillator of Section 11.3, whose eigenfunctions are the Hermite functions of Section 6.4.

## N13 Harmonic Analysis

Section 6.6 met the Hilbert transform, and Section 6.7 the transform on $L^p$. Chapter 2 used the maximal function of N6 for the means of a Fourier series. N13 proves the bounds behind these tools: the maximal inequality, the interpolation theorems of Riesz-Thorin and Marcinkiewicz, and the Hausdorff-Young inequality. Its milestone is the theorem of Calderón and Zygmund, which says that the Hilbert transform and its relatives are bounded on $L^p(\mathbb{R}^n)$ for $1 < p < \infty$. It also treats Carleson's theorem, which this book states without proof.

## N23 Special Functions, Asymptotics and Approximation

Chapter 7 summed the theta function, and Section 6.4 met the Hermite functions. N23 studies the gamma function, the Bessel functions and the orthogonal polynomials, with the methods that find the size of a sum or an integral as a parameter grows. Its milestone is Wiener's Tauberian theorem, which rests on the Fourier transform of $L^1(\mathbb{R})$ and gives the prime number theorem. It needs N4 as well.

## N24 Integral Equations

Chapter 12 solved an equation of convolution type on the whole line by dividing transforms. On a half-line the same equation is a Wiener-Hopf equation, and its matrix on the circle is a Toeplitz matrix. N24 solves these equations. Its milestone is the index theorem of Gohberg and Krein: a Toeplitz operator whose continuous symbol does not vanish on the circle is Fredholm, and its index is minus the winding number of the symbol.

## C6 Signal Processing

Section 7.6 proved the sampling theorem, Chapter 9 built the fast Fourier transform, and Section 11.7 measured a signal in time and in frequency at once. C6 uses these tools on sound and images. It designs filters, studies the discrete transform in practice, and goes on to wavelets and compressed sensing. It needs C3 Numerical Linear Algebra, P1 Probability and C4 Optimization as well.

## D8 Additive Combinatorics

Chapter 9 built the Fourier transform of a finite abelian group, and Section 11.6 showed that a function and its transform cannot both have small support. D8 uses the transform on large groups, such as $\mathbb{Z}/N\mathbb{Z}$ and $\mathbb{F}_2^n$, to find arithmetic progressions in dense sets of integers. It proves Roth's theorem, and its milestone is the polynomial Freiman-Ruzsa theorem of 2023. It needs D7 Extremal Combinatorics, N16 Ergodic Theory, A3 Groups and P5 Information Theory as well.

## Alongside this book

Five books outside the closure meet this one in its Link sections. N4 Ordinary Differential Equations expands the solutions of boundary value problems in sines, which Section 2.9 links to, and separates the variables of the equations of Section 12.7. N10 Dynamical Systems proves Weyl's theorem of Section 4.4 again by ergodic theory, which Section 4.8 links to. P3 Probability Theory uses the transform of a density as its characteristic function, which Section 5.8 links to. It also states Bochner's theorem, which Section 10.8 links to. C1 Numerical Analysis computes the trigonometric interpolant of Section 7.7 and studies its aliasing. A8 Representations of Finite Groups carries the transform of Chapter 9 to the groups that are not abelian, which Section 9.8 links to.

## Books

Stein and Shakarchi, Fourier Analysis: An Introduction, covers Fourier series, the transform on $\mathbb{R}$ and $\mathbb{R}^n$, and the finite abelian groups at the level of this book. It ends with Dirichlet's theorem on primes in arithmetic progressions. Katznelson, An Introduction to Harmonic Analysis, treats the series on the circle in more detail. It goes on to the transform on the line, Banach algebras and the locally compact abelian groups. Körner, Fourier Analysis, has many short chapters with history and uses in probability, differential equations and number theory.
