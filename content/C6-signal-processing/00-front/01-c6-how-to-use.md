---
title: How to use this book
---

A machine records the sound of a tone 8000 times a second and stores the numbers. The tone has the frequency 7000 Hz. Play the numbers back, and you hear a tone of 1000 Hz. Nothing is broken: the values of $\cos(2\pi \cdot 7000\, t)$ and $\cos(2\pi \cdot 1000\, t)$ agree at every time $t = n/8000$. So the two tones give the same list of numbers, and no program can tell them apart afterwards. What must a machine do before it samples, so that the list still holds the sound? And once we have the list, how can we clean it, shorten it, or find a tone that hides in noise? N8 proved the theorems about the Fourier transform that answer the first question. This book turns such theorems into filters, programs and error bounds for sounds and pictures. @fig:c6-chapter-graph shows the ten chapters of the book and how they depend on each other.

::: figure fig:c6-chapter-graph {fig=c6-front-chapter-graph width=0.95}
The ten chapters of this book in four parts, with short titles. The boxes of each part share a color. A solid arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of solid arrows reaches it. A dashed arrow says that only some sections make the use or are used, and the text beside it names them. For example, "5.6 in 7.7" says that Section 7.7 uses Section 5.6. Two uses are not drawn: Chapters 9 and 10 use Section 1.1, and Section 9.3 uses Section 1.7.
:::

## Why read it

A phone call, a photograph and a medical scan all reach us as lists of numbers. Between the microphone and the ear, programs remove noise, change the sampling rate and make the lists shorter. The methods look different, but a few ideas carry them all. The first idea is that a linear system which treats all moments alike is, with few exceptions, a convolution, and the Fourier transform turns a convolution into a product. The second idea is that sampling folds the spectrum, so a signal whose frequencies all lie below half the sampling rate can be recovered from its samples. The third idea is that most sounds and pictures need few large numbers when we describe them with the right vectors.

The book follows these ideas in order. Part I studies systems, samples and the fast Fourier transform. Part II designs filters. Part III asks how a signal can be described in time and in frequency at once, builds wavelets, and works on pictures. Part IV studies signals with few nonzero numbers. The milestone of the book is a theorem of compressed sensing, a subject that began with papers of Candès, Romberg and Tao and of Donoho in 2006. It says that a vector with few nonzero entries can be recovered exactly from few suitable measurements, by minimizing the sum of the absolute values. Chapter 10 proves a later theorem of this kind with a short proof, and shows that random matrices with enough rows satisfy its condition with high probability.

When you finish the book, you can:

- find the impulse response of a linear time-invariant system, prove when it determines the system, and decide from it whether the system is stable;
- explain what sampling does to a spectrum, choose a rate, and bound the errors of a hold, a quantizer and a one-bit converter;
- read a computed spectrum, choose a window, and use the fast Fourier transform for any length, for long convolutions and for Toeplitz systems;
- design a filter by a window, by least squares or with the smallest largest error, and compute the best linear filter against noise;
- pass between a difference equation, its poles and zeros and its frequency response, test stability without finding roots, and factor a power spectrum;
- compute and invert a short-time Fourier transform, work with frames, and prove that no orthonormal basis of Gabor type is well located in both time and frequency;
- build an orthonormal wavelet basis from a filter, and compute with it in linear time;
- prove that $p$ vanishing moments need a filter with $2p$ taps and that such a filter exists for each $p$ (Daubechies);
- blur, sharpen, restore and compress an image, and reconstruct a picture from its projections;
- measure how sparse a signal is, remove noise by a threshold, and prove when greedy methods and $\ell^1$ minimization find the sparsest representation;
- prove that $\ell^1$ minimization recovers every sparse vector when the matrix has the restricted isometry property with a small enough constant;
- prove that random matrices with enough rows have this property with high probability.

## Who this book is for

The book is for students in the fourth year of university who have finished N8 Fourier Analysis, C3 Numerical Linear Algebra, P1 Probability and C4 Optimization. You need not have studied electrical engineering or image processing. It is also for engineers who want the proofs behind their tools, and for adults who learn on their own. You may study with friends or a class, listen to the filters together and compare the pictures.

From N8 you need the core, which is Chapters 1, 2, 3, 5 and 6. You also need Sections 4.1, 4.2, 4.5, 4.6, 7.1 to 7.3 and 7.6, Chapter 9, and Sections 11.1, 11.2, 11.6 and 11.7. They hold the Fourier series and the Fourier transform, Plancherel's theorem, the sampling theorem and the transform on finite groups. Chapter 6 starts from Sections 11.1, 11.2 and 11.7, and Section 9.5 uses Section 11.6. The path to C6 in N8 does not name Sections 4.2 and 11.6, so read these two as well.

From C3 you need Chapters 1, 2, 4, 5, 12 and 13. They hold condition numbers, rounding errors, least squares, the singular value decomposition, conjugate gradients and preconditioning.

From P1 you need Chapters 1 to 7, 9 and 10. They hold expectation, variance, the normal law, independence, moment generating functions and the exponential tail bounds. Chapters 1 to 4 and 8 use them for noise and random signals, Chapter 9 for the largest of many noisy numbers, and Chapter 10 for random matrices.

From C4 you need Chapters 1 to 7, 10 and 11. They hold convex functions, linear programs, duality and the proximal methods. Chapter 4 uses the stochastic gradient method, and Chapters 8 to 10 use the others.

The closure of this book also holds N1, N2, N3, N5, N6, N7, C1, A1, A2, D1, F1, F3, G1 and the school volumes except S22. From N5 you need the identity theorem for Chapter 4, and Laurent series, residues and Rouché's theorem for Chapter 5. From N3 you need the Hölder condition for Chapter 7. From N6 you need the $L^p$ spaces, Fubini's theorem, Fatou's lemma and dominated convergence, and from N7 Hilbert spaces, Banach limits and the Wiener algebra. From C1 you need rounding errors, interpolation, the best approximation by polynomials, the fast Fourier transform, preconditioners and linear difference equations. N4 Ordinary Differential Equations, C5 Data Analysis and D12 Algorithms are not in the closure. Five link sections point to them: Sections 1.9 and 5.9 to N4, Sections 8.9 and 9.10 to D12, and Section 10.9 to C5. You can skip these link sections. Take the test @sec:c6-are-you-ready first. Allow about 45 minutes. Each answer names the section that teaches the skill. @sec:c6-recall lists what the book recalls from earlier volumes.

## How a chapter goes

Each chapter has the same parts.

1. A figure and an opening question, such as why a recorded tone can sound too low. The chapter looks at a sound, a picture or a computation before it states a theorem.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section gives definitions, theorems with proofs, and worked examples. A long proof starts with its plan in numbered steps, and the proof follows the plan.
5. Programs. Each chapter has a package in the language Go, in the folder `examples/C6` of the source of the book, with tests that check it.
6. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
7. Notes: the history of the ideas, where they go in later mathematics, and other books.
8. A summary.
9. Eighteen exercises on a ladder of four steps, and twenty-one in Chapter 10. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from research papers. One exercise asks you to compute with the program of the chapter, and one asks you to write a proof in Lean. Every exercise has a solution or a hint.

A few theorems are stated without proof, because their proofs need more than this book can hold. Landau's theorem on the density of samples in Chapter 2, Hudson's theorem on the Wigner distribution in Chapter 6 and the result on random rows of the Fourier matrix in Chapter 10 are among them. The text marks each of these theorems and says where to find its proof.

Lean is a computer program that checks every step of a proof, and F1 teaches how to read it, from Section 1.6 on. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. The Lean library Mathlib has the discrete Fourier transform, Fourier series in $L^2$, Plancherel's theorem on the line, the Poisson summation formula and Gaussian measures. Our search of the library at the end of 2026 found no sampling theorem, no wavelet and no restricted isometry. So the Lean exercises of this book work with the sums, the inequalities and the linear algebra inside the proofs.

## How to read

Read with a pencil, and with a program that can draw a graph. When a section describes a filter, find its taps, which are the numbers of its impulse response. Find its gain, the factor for the size of a tone, at the frequencies 0 and $\pi$, and what it does to a jump. When it states a bound, compare the bound with the example that follows. After you read a proof, close the book and write it again in your own words.

The book keeps four rules.

- The same small examples run through the book, and a chapter that uses one meets it before a theorem. There are four signals: a tone of 440 Hz, a block signal of eight numbers, a noisy record and a vector with 8 nonzero entries. The fifth example is a recursive filter. @sec:c6-recall describes each of them.
- A sound, a picture or a computation comes before each definition. Every method of design is followed by a filter with its measured errors, and a bound by a case where you can compare it with the truth.
- Every number that the text prints is computed again by a Go program, so you can compute it again.
- Each chapter has 9 or 10 figures, each drawn by a program in the folder `figs/C6`. A figure program that shows a computed fact checks that fact, such as an attenuation, an energy or a count of recovered vectors.

You can check some numbers of the book now. The recursive filter $y[n] = 0.9\, y[n-1] + 0.1\, x[n]$ leaves a constant as it is, and it multiplies the fastest signal $(-1)^n$ by $1/19 = 0.0526316$. If we hold each sample until the next one comes, the spectrum is multiplied by a factor. At half the sampling rate the size of the factor is $2/\pi$, a loss of 3.92 decibels. The block signal $(3, 5, 4, 8, 13, 11, 7, 5)$ has the averages $(4, 6, 12, 6)$, then $(5, 9)$ and then $7$. A vector of length 256 can have its 8 nonzero entries in $\binom{256}{8} = 409663695276000$ different sets of places, and Chapter 10 finds the right set from 64 numbers in an experiment.

The pictures of the book are made by formulas in its own programs: discs, bars, gratings and a phantom of ellipses, a test picture that stands for a slice of a body. So you can make each of them again. Every program that needs randomness takes a seed, so it prints the same numbers each time.

## Notation

A signal in discrete time is $x[n]$ with $n \in \mathbb{Z}$ and square brackets, and a signal in continuous time is $f(t)$ or $x(t)$. The unit impulse is $\delta$, with $\delta[0] = 1$ and $\delta[n] = 0$ for the other $n$. The shift is $(Sx)[n] = x[n-1]$. The space $\ell^p$ is $\ell^p(\mathbb{Z})$ unless a chapter says otherwise, and its norm is $\|x\|_p$. The number of nonzero entries of $x$ is written $\|x\|_0$, although it is not a norm. The convolution of sequences is $x * h$, and the circular convolution is $\circledast$, as in C1.

The Fourier transform on the line is that of N8, $\hat f(\xi) = \int f(t)\, e^{-2\pi i t \xi}\, dt$ for an integrable $f$. So $\xi$ is in hertz when $t$ is in seconds. The transform of a sequence is $\hat x(\omega) = \sum_n x[n]\, e^{-in\omega}$. It has the period $2\pi$, and $\omega$ is in radians per sample. A frequency $\xi$ at the sampling rate $F$ corresponds to $\omega = 2\pi\xi/F$. The function $\operatorname{sinc}(u) = \sin(\pi u)/(\pi u)$, with the value 1 at 0, is that of N8.

The discrete Fourier transform of $N$ numbers is $X[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i k n/N}$, without a factor, as in Mathlib and in most software. The unitary form of A2 has the factor $1/\sqrt N$, and the text names that form each time it uses it. The z-transform is $X(z) = \sum_n x[n]\, z^{-n}$, so $\hat x(\omega) = X(e^{i\omega})$ where both sums converge. A filter of order $M$ has the $M + 1$ taps $h[0], \dots, h[M]$. A gain $g$ in decibels is $20 \log_{10} g$.

In Chapter 7 the low-pass filter $h$ has the sum $\sqrt 2$, the scaling function is $\varphi$ and the wavelet is $\psi$, with $\psi_{j,k}(x) = 2^{j/2}\, \psi(2^j x - k)$. So a large $j$ is a fine scale. In Chapters 9 and 10 the matrix $A$ has $m$ rows and $N$ columns, $k$ is the number of nonzero entries, and $A_S$ holds the columns of $A$ with index in $S$. The logarithm $\log_2$ is written with its base, and $\log$ without a base is the natural logarithm. A reference such as "N8, Theorem 7.21" points to a result of N8.

## The four parts

Part I, Chapters 1 to 3, is about systems and sampling. Chapter 1 finds the systems that commute with a shift, defines their impulse response and their frequency response, and finds a known shape in noise. Chapter 2 samples a signal, rounds the samples and rebuilds the signal, with a bound for each error. Chapter 3 studies the discrete Fourier transform in practice: windows, fast methods for every length, Toeplitz systems, rounding errors and noisy spectra.

Part II, Chapters 4 and 5, is about filters. Chapter 4 designs filters with finitely many taps by three methods, finds the best linear filter against noise, and lets a filter learn. Chapter 5 studies recursive filters through the poles and zeros of the z-transform, with a stability test and the factorization of Fejér and Riesz.

Part III, Chapters 6 to 8, is about time, frequency and scale. Chapter 6 cuts a sound into short pieces, defines frames, and proves the Balian-Low theorem. Chapter 7 builds wavelets from filters and proves Daubechies's theorem. Chapter 8 works on images: edges, blur, total variation, compression and the reconstruction of a picture from its shadows.

Part IV, Chapters 9 and 10, is about sparsity. Chapter 9 measures sparsity, removes noise by a threshold, and proves when a sparsest representation is unique and when two fast methods find it. Chapter 10 reaches the milestone, the exact recovery of sparse vectors from few measurements.

## Reading paths

You can read the book in order. The paths below are shorter. The program of @fig:c6-chapter-graph checks that each path holds every chapter and section that it uses.

- The core, for every reader: Chapters 1 to 3.
- The path to filters: the core, then Chapters 4 and 5.
- The path to images: the core, then Chapters 4 and 8.
- The path to wavelets: the path to filters, then Chapters 6 and 7.
- The path to the milestone: Section 1.1, Sections 9.1, 9.4, 9.7 and 9.8, and Chapter 10. Leave out Prony's method in Section 10.7, which uses Sections 5.2 and 5.3, and the phantom in Section 10.8, which uses Sections 8.6 and 8.8.
- A course of one semester: Chapters 1 to 4, Sections 5.1 to 5.6, Chapter 6 without Section 6.6, and Sections 7.1 to 7.7.
