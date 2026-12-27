---
title: How to use this book
---

A thin ring of metal has length $2\pi$, and $u(\theta, t)$ is the temperature at the angle $\theta$ at the time $t$. At time 0 one half of the ring has the temperature 1 and the other half has the temperature $-1$. So $u(\theta, 0)$ is the square wave $\operatorname{sign}\theta$ on $(-\pi, \pi)$. The heat flows by the equation $u_t = u_{\theta\theta}$. Fourier wrote the square wave as a sum of waves:
$$ \operatorname{sign}\theta = \frac{4}{\pi}\Bigl(\sin\theta + \frac{\sin 3\theta}{3} + \frac{\sin 5\theta}{5} + \cdots\Bigr) . $$
The wave $\sin k\theta$ solves the heat equation once it is multiplied by $e^{-k^2 t}$. So the temperature is
$$ u(\theta, t) = \frac{4}{\pi}\sum_{k \text{ odd}} e^{-k^2 t}\,\frac{\sin k\theta}{k} . $$
At $t = 1$ the wave $\sin 3\theta$ carries the factor $e^{-9} \approx 0.0001$. So after one unit of time the temperature is almost a single wave, and $u(\pi/2, 1) \approx 4/(\pi e) \approx 0.468$. The same series raises three questions at $t = 0$. At $\theta = \pi/2$ it gives Leibniz's series $1 - 1/3 + 1/5 - \cdots = \pi/4$. Near the jump at 0 its partial sums overshoot, and their peak tends to $1.17898$ and not to 1. Parseval's identity turns its coefficients into the sum $(8/\pi^2)\sum_{k \text{ odd}} 1/k^2 = 1$, and $\sum 1/n^2 = \pi^2/6$ follows in two lines. This book says when such a series converges, and in which sense. It then replaces the series by an integral for a function on the whole line, and by a finite sum for a function on a finite group. @fig:n8-chapter-graph shows the twelve chapters of the book in four parts and how they depend on each other.

::: figure fig:n8-chapter-graph {fig=n8-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the four parts. The shaded Chapters 1, 2, 3, 5 and 6 are the core. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses every chapter from which a path of arrows reaches it, so Chapter 12 uses Chapters 1 to 8. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn. The arrow from Chapter 3 to Chapter 10 crosses the arrow from Chapter 5 to Chapter 6, and no drawing of these arrows avoids every crossing.
:::

## Why read it

Fourier analysis writes a function as a sum of waves. A wave $e^{in\theta}$ on the circle, or $e^{2\pi i x\xi}$ on the line, is the simplest function to differentiate, to translate and to convolve. Each of these operations multiplies the wave by a number. So a linear equation with constant coefficients becomes one equation for numbers for each wave. This is how the heat equation above was solved. The same idea evaluates $\zeta(2) = \pi^2/6$, and it proves Weyl's theorem that the fractional parts of $n\sqrt{2}$ fill $[0, 1]$ evenly. Of the first 1000 multiples $n\sqrt{2}$, 501 have a fractional part below $1/2$. It explains why a signal that is sampled often enough can be recovered from its samples. It also gives the fast Fourier transform, which computes the discrete transform on 1024 points with 5120 multiplications in place of $1\,048\,576$.

The hard questions are about convergence. The Fourier series of a continuous function can diverge at a point, while the means of its partial sums always converge to the function. On the line the series becomes an integral, the Fourier transform. The milestone of the book says that the Fourier transform is an isomorphism of the space of tempered distributions that restricts to a unitary map of $L^2(\mathbb{R}^n)$. With this one map, the delta and a polynomial have transforms too.

When you finish the book, you can:

- compute the Fourier coefficients of a periodic function, read its smoothness from their decay, and sum series such as $\sum 1/n^2$, $\sum 1/n^4$ and $\sum 1/(1 + n^2)$ with them;
- decide whether a Fourier series converges at a point by the tests of Dini and of Dirichlet and Jordan, and sum it by the means of Cesàro and Abel when it does not converge;
- use the kernels of Dirichlet, Fejér and Poisson, and explain the Gibbs phenomenon;
- prove Parseval's identity, compute in the Sobolev spaces of the circle, and prove the isoperimetric inequality and Weyl's equidistribution theorem with Fourier series;
- compute Fourier transforms on $\mathbb{R}^n$, invert them on the Schwartz space, and extend the transform to a unitary map of $L^2$ by Plancherel's theorem;
- prove the Poisson summation formula, the transformation law of the theta function and the sampling theorem;
- compute the Fourier transform of a tempered distribution, such as the delta, a polynomial or the Dirac comb, and state and prove the milestone;
- compute the characters and the Fourier transform of a finite abelian group, and count the operations of the fast Fourier transform;
- name the dual groups of $\mathbb{R}^n$, the circle, $\mathbb{Z}$ and the finite abelian groups, and state the Pontryagin duality theorem;
- prove the uncertainty principles of Heisenberg and Hardy and the Paley-Wiener theorem;
- solve the heat, wave, Laplace and Schrödinger equations on $\mathbb{R}^n$ with the Fourier transform.

## Who this book is for

The book is for students in the fourth year of university who have finished N5 Complex Analysis and N7 Functional Analysis. It is also for adults who learn on their own. It is the first analysis book of the fourth year. N9 Partial Differential Equations, N12 Spectral Theory, N13 Harmonic Analysis, N23 Special Functions, Asymptotics and Approximation and N24 Integral Equations start from it. D8 Additive Combinatorics and C6 Signal Processing start from it too.

From N7 you need the core, Chapters 1 to 5, and Chapters 6 to 10 and 12, as N7 says in its path to this book. They give orthonormal bases with Parseval's identity, the Banach-Steinhaus theorem, the weak-star topology and the distributions. This book also uses the Banach algebras of N7, Chapter 11, which its path to this book does not name. Section 3.5 meets the Wiener algebra, and Sections 10.3 and 10.4 use the Gelfand transform from that chapter.

From N5 you need the core, Chapters 1 to 6, and Chapters 8, 11 and 12; N5 has no path to this book. These chapters give Fourier integrals by residues, the Poisson kernel of the disc and the order of an entire function. They also give the theta function, whose transformation law Chapter 7 of this book proves.

From N6 you need the core, Chapters 1 to 6, and Chapters 7, 8, 10 and 11, as N6 says in its path to harmonic analysis and partial differential equations. They give Fubini's theorem and convolution, the spaces $L^p$ with Young's inequality, the maximal function, the Lebesgue points and the Gaussian integrals in $\mathbb{R}^n$. Section 3.6 and Chapter 10 also use the Riesz representation theorem and the Haar measure of N6, Chapter 12, which N7 uses as well.

From N3 you need the core, Chapters 1 to 7, and Chapters 8, 9, 12 and 13, as N3 says in its path to N6 and N7. They give the M-test, a continuous function whose Fourier series diverges, and the functions of bounded variation. Chapters 2 to 4 also use the density of the trigonometric polynomials, which N3, Chapter 14 proves by the Stone-Weierstrass theorem. From A2 you need its analysis path, Chapters 1 to 6, 8, 9 and 13. Its Chapter 8 builds the discrete Fourier transform and computes the coefficients of the sawtooth. For Chapter 10 you need from G1 the topological groups of Chapter 3, the compact spaces of Chapter 5, Tychonoff's theorem of Chapter 9 and the compact-open topology of Chapter 12. Chapters 4 and 12 use Green's theorem and the heat equation of N2, Chapters 13 and 15. Chapter 5 uses the improper integrals of N1, Chapter 12, and Chapter 9 uses the residue classes of F1, Chapter 9 and the roots of unity of S23, Chapter 10.

The closure of this book also holds A1 and F3, and the school volumes. Take the test @sec:n8-are-you-ready first. It takes about 45 minutes. Each answer names the section of N5, N6, N7, N3 or A2 that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. Each section starts with a function whose coefficients or transform you can compute by hand. Then it gives the definitions, the theorems with full proofs, and more examples. A long proof starts with its plan in numbered steps, and the proof follows the plan. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the partial sums of the square wave, the sum of the theta function, the fast Fourier transform and the heat equation on a long interval. The programs are in the folder `examples/N8` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Fourier series on the circle, the Fourier transform on $\mathbb{R}^n$ with its inversion, and the Poisson summation formula. It also has the Schwartz space, the tempered distributions and the Pontryagin dual. Many definitions and theorems of this book are tied to their names in Mathlib, and each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, some of them from classic papers and books. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs are long or need the tools of later books. Carleson's theorem, which says that the Fourier series of a function in $L^2$ converges almost everywhere, is one of them. The text marks each of them, says where to find its proof, and checks it on examples. Seven chapters end with a Link section, Sections 2.9, 4.8, 5.8, 7.7, 9.8, 10.8 and 12.7. It shows where the chapter meets a book outside the closure. These books are N4 Ordinary Differential Equations, N10 Dynamical Systems, P3 Probability Theory, C1 Numerical Analysis and A8 Representations of Finite Groups. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book. Read each proof with a pencil. Before you read a proof, try to find the idea yourself for a few minutes. After you read it, close the book and write the proof again in your own words.

Compute before you read a theorem. Five functions come back through the whole book.

- The square wave $\operatorname{sign}\theta$ on $(-\pi, \pi)$. Its coefficients are $2/(\pi i n)$ for odd $n$ and 0 for even $n$. They decay like $1/n$, as the coefficients of a function with a jump do. Its partial sums overshoot near the jump by about 9 percent of the jump.
- The triangle wave $|\theta|$ on $[-\pi, \pi]$. Its coefficients are $\pi/2$ for $n = 0$, $-2/(\pi n^2)$ for odd $n$ and 0 for the other even $n$. Its series converges uniformly. At $\theta = 0$ it gives $\sum_{k \text{ odd}} 1/k^2 = \pi^2/8$, and Parseval's identity gives $\sum 1/n^4 = \pi^4/90 \approx 1.0823$.
- The sawtooth $\theta$ on $(-\pi, \pi)$, from A2 and N7, Section 2.6. Its coefficients are $(-1)^n i/n$ for $n \neq 0$ and 0 for $n = 0$.
- The Gaussian $e^{-\pi x^2}$ on $\mathbb{R}$. It is its own Fourier transform, and its integral is 1.
- The Poisson kernel $P_r(\theta) = (1 - r^2)/(1 - 2r\cos\theta + r^2)$ of N5, for $0 \le r < 1$. Its coefficients are $r^{|n|}$. On the line its form $y/(\pi(x^2 + y^2))$, for $y > 0$, has the transform $e^{-2\pi y|\xi|}$.

Before you read a general theorem, check it on one of them.

See each theorem on the circle or on a finite group first. Most theorems on $\mathbb{R}^n$ have a version on the circle, where the transform is a sequence, and on a finite group, where it is a finite sum. Write that version down and check it. The text does the same, and then shows what changes on $\mathbb{R}^n$.

Run the program of the chapter after you have done a small case by hand. The peak of the partial sums of the square wave is 1.1823 with 5 nonzero terms, 1.1798 with 10 and 1.1790 with 50, and it tends to 1.17898. The theta function $\vartheta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t}$ has $\vartheta(1) \approx 1.0864$, and the program checks this value against a closed form. The fast Fourier transform on 1024 points needs 5120 multiplications, and the direct sum needs $1024^2 = 1\,048\,576$.

## Notation

$\mathbb{T}$ is the circle $\mathbb{R}/2\pi\mathbb{Z}$, and a function on $\mathbb{T}$ is a function of period $2\pi$ on $\mathbb{R}$. Integrals on $\mathbb{T}$ are taken with the measure $d\theta/2\pi$, so that $\mathbb{T}$ has measure 1. N6 writes $\mathbb{T}$ for the unit circle in $\mathbb{C}$, and the map $\theta \mapsto e^{i\theta}$ identifies the two. For $f$ on $\mathbb{T}$, $\hat{f}(n)$ is its $n$-th Fourier coefficient, and $S_N f$ is the partial sum of its series from $-N$ to $N$. $D_N$, $F_N$ and $P_r$ are the kernels of Dirichlet, Fejér and Poisson. So $S_N f = f * D_N$, and $F_N$ is a mean of the kernels $D_n$. $f * g$ is the convolution of $f$ and $g$, on $\mathbb{T}$, on $\mathbb{R}^n$ or on a group. For $f$ on $\mathbb{R}^n$, $\hat{f}$ and $\mathcal{F}f$ are its Fourier transform, and $\check{f}$ is its inverse transform. $e(x)$ is $e^{2\pi i x}$. $\mathcal{S}(\mathbb{R}^n)$ is the Schwartz space and $\mathcal{S}'(\mathbb{R}^n)$ is the space of tempered distributions. $H^s$ is the Sobolev space of order $s$, on $\mathbb{T}$ or on $\mathbb{R}^n$. For an abelian group $G$, $\widehat{G}$ is its dual group.

Two conventions hold in the whole book. On the circle the coefficients are
$$ \hat{f}(n) = \frac{1}{2\pi}\int_{-\pi}^{\pi} f(\theta)\,e^{-in\theta}\,d\theta , $$
and on $\mathbb{R}^n$ the transform and its inverse are
$$ \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x)\,e^{-2\pi i x \cdot \xi}\,dx , \qquad f(x) = \int_{\mathbb{R}^n} \hat{f}(\xi)\,e^{2\pi i x \cdot \xi}\,d\xi . $$
With the second convention $e^{-\pi x^2}$ is its own transform, and the inversion formula has no constant. Mathlib uses the same convention. N5, Section 6.5 uses the kernel $e^{-i\xi x}$ on $\mathbb{R}$ instead. Its integral $\int f(x)\,e^{-i\xi x}\,dx$ is $\hat{f}(\xi/2\pi)$ in this book.

Some letters have other meanings in earlier books. N5 writes $\theta$ for the theta function, and this book writes $\vartheta$, since $\theta$ is the angle on the circle. $H^s$ is a Sobolev space here, while N6 writes $\mathcal{H}^s$ for the Hausdorff measure. $H$ is the Hilbert transform. The heat kernel is $H_t$ on the circle in Chapter 4 and $K_t$ on $\mathbb{R}^n$ in Chapter 12. A reference such as "N6, Section 8.6" points to a section of N6. A numbered statement of an earlier book is cited in the same way, with the name of the book first, as "N5, Proposition" and its number.

## The four parts

Part I, Chapters 1 to 4, is about Fourier series. Chapter 1 computes coefficients, reads smoothness from their decay and proves the Riemann-Lebesgue lemma. Chapter 2 asks when the series converges at a point. It meets the kernels of Dirichlet, Fejér and Poisson, the Gibbs phenomenon, and a continuous function whose series diverges. Chapter 3 gives Parseval's identity, the Sobolev spaces of the circle and the measures on the circle. Chapter 4 puts the series to work on the isoperimetric inequality, Weyl's equidistribution theorem and the heat equation on the circle. Part II, Chapters 5 to 8, is about the Fourier transform on $\mathbb{R}^n$. Chapter 5 builds it and proves the inversion formula on the Schwartz space. Chapter 6 proves Plancherel's theorem and meets the Hermite functions and the Hilbert transform. Chapter 7 proves the Poisson summation formula, with the theta function and the sampling theorem. Chapter 8 extends the transform to the tempered distributions and proves the milestone. Part III, Chapters 9 and 10, is about groups. Chapter 9 gives the transform on a finite abelian group and the fast Fourier transform. Chapter 10 makes the series, the transform on $\mathbb{R}^n$ and the finite transform into cases of one transform, and proves Pontryagin duality. Part IV, Chapters 11 and 12, is about uncertainty and equations. Chapter 11 proves that a function and its transform cannot both be small. Chapter 12 solves the heat, wave, Laplace and Schrödinger equations on $\mathbb{R}^n$.

## Reading paths

You can read the book in order. The paths below are shorter, and each path after the core leads to a group of later books. Each path holds every section that its sections use, and the program of @fig:n8-chapter-graph checks this section by section.

- The core, for every reader: Chapters 1, 2, 3, 5 and 6.
- The path to N9 Partial Differential Equations and N11 Elliptic Equations: the core, then Sections 4.1, 4.5 and 4.6, Sections 7.1 to 7.3, and Chapters 8 and 12.
- The path to N12 Spectral Theory and N13 Harmonic Analysis: the core, then Sections 4.1, 4.5 and 4.6, Sections 7.1 to 7.3 and 7.6, and Chapter 8. After these come Sections 9.1 to 9.3 and Chapters 10 and 11.
- The path to C6 Signal Processing: the core, then Sections 4.1, 4.5 and 4.6 and Sections 7.1 to 7.3 and 7.6. After these come Chapter 9 and Sections 11.1, 11.2 and 11.7.
- The path to D8 Additive Combinatorics: Chapter 1, Sections 2.1 to 2.6, Chapter 3, Section 4.4, Chapter 9 and Section 11.6.
- A course of one semester: Chapters 1 to 3, Sections 4.1 to 4.6, Chapters 5 and 6, and Sections 7.1 to 7.4 and 8.1 to 8.5. Chapter 9 can serve as a project.
