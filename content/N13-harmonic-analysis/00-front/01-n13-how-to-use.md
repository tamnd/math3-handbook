---
title: How to use this book
---

A signal is a sum of waves. Shift each of its waves by a quarter of its own period, and add them again. How large can the result be?

Take the block that is 1 on the interval $[0, 1]$ and 0 elsewhere. The shifted waves add up to the function $\frac{1}{\pi}\log\left|\frac{x}{x - 1}\right|$. The energy, which is the integral of the square, is still 1, since no wave has changed its size. But the block had the bound 1, and the new function has no bound. At the distance $1/1000$ from the edge $x = 1$ its value is about 2.2, and at the distance $10^{-6}$ it is about 4.4. Far away it falls only like $1/(\pi x)$, so its integral over the line is infinite.

So two bounds are lost, the one for the largest value and the one for the integral. How much is left between them? For each height $\alpha > 0$, the set where the new function is above $\alpha$ in absolute value has the length $2/\sinh(\pi\alpha)$. This is 0.17 for $\alpha = 1$ and less than 0.008 for $\alpha = 2$. So the large values are rare, and the integral of $|\,\cdot\,|^p$ is finite for each $p$ with $1 < p < \infty$.

The milestone of this book is the theorem of Calderón and Zygmund. It says that this holds for every signal, with one constant for each $p$, and in every dimension. It holds for a large class of operators, the singular integrals. Their kernels are so large at one point that their integrals converge only by cancellation.

Now take a picture in the plane. Keep the waves whose frequency lies in a square around 0, and delete the others. For each $p$ between 1 and $\infty$ the $L^p$ norm grows by at most a constant factor. Next, put a disc in the place of the square. Then there is such a constant for $p = 2$ only. The proof uses a set of area 0 that holds a segment of length 1 in every direction. The way from the first of these facts to the second is the way through this book, and @fig:n13-chapter-graph shows it.

::: figure fig:n13-chapter-graph {fig=n13-front-chapter-graph width=0.95}
The twelve chapters of this book, with short titles, in frames for the five parts. The shaded Chapters 1 to 4 lead to the milestone. An arrow from one chapter to another says that the second chapter uses the first. A chapter also uses chapters from which a path of arrows reaches it, and Chapter 12 uses six of the chapters before it. A chapter often uses only a few sections of a chapter that it uses, and the reading paths below take this into account. Only the arrows that no other path of arrows gives are drawn.
:::

## Why read it

Many questions in analysis ask for the size of an operator. Does the solution of an equation stay small if the data are small? Do the partial sums of a Fourier series stay close to the function? How fast does a wave spread? The answer is an inequality between two norms.

In $L^2$ the theorem of Plancherel often gives this inequality in one line. For other norms the Fourier transform does not show the size of a function, and the proofs need other tools. This book builds them. It cuts a function at a height, into cubes, or into bands of frequency. It estimates each piece in the norm that fits it, and then it adds the pieces again. The same few cuts prove most theorems of the book.

When you finish the book, you can:

- control a function by its maximal function, on balls, on cubes and for a general measure;
- prove a bound at two end points and get the bounds between them, by the theorems of Riesz and Thorin, of Marcinkiewicz, and of Stein;
- cut a function into a good part and a bad part, and prove the theorem of Calderón and Zygmund;
- cut a function into pieces by frequency, and read its size and its smoothness from the pieces;
- decide for many symbols if they give a bounded operator on $L^p$;
- use the space BMO in the place of $L^\infty$, and the Hardy space $H^1$ in the place of $L^1$;
- test a weight, and carry an estimate over to a weighted space;
- find the main term of an oscillating integral, and bound the error;
- prove the theorem of Stein and Tomas, and use it for the Schrödinger equation;
- build a set of area 0 that holds a unit segment in every direction, and say what it forbids.

## Who this book is for

The book is for students in the first year of a graduate program who have finished N8 Fourier Analysis. It is also for adults who learn on their own. N19 Microlocal Analysis, N22 Evolution Equations and T19 The Circle Method start from it. Four research volumes start from it too: N29 on geometric function theory, N32 on nonlinear equations, N36 on Kakeya sets, and N37 on pointwise convergence.

You do not need partial differential equations, probability theory or manifolds. You need these parts of earlier books.

- From N8: its path to this book. This is the core, Sections 4.1, 4.5, 4.6, 7.1 to 7.3 and 7.6, Chapter 8, Sections 9.1 to 9.3, and Chapters 10 and 11. Sections 12.4 to 12.6 are needed too, on the half-plane, on multipliers and on the free Schrödinger equation. That path does not name them. Plancherel's theorem, tempered distributions and the Hilbert transform on $L^2$ are used most.
- From N7: its path to N8. The duals of the spaces $L^p$, the Banach-Steinhaus theorem and weak compactness are used most.
- From N6: the core, Chapters 1 to 6, and Chapters 7, 8, 10, 11 and 12. They give the $L^p$ spaces, convolution, the maximal function, Vitali's covering lemma, polar coordinates and Radon measures. Chapter 12 of this book also needs Hausdorff measure and dimension, in N6, Sections 13.3 to 13.6.
- From N5: the maximum modulus principle, Poisson's formula, and the integrals of Dirichlet and Fresnel.
- From N3: the theorem of Arzelà and Ascoli, and functions of bounded variation.
- From N2: the inverse function theorem and the divergence theorem.

The closure of this book also holds A1, A2, F1, F3, G1 and N1, and school volumes. Take the test @sec:n13-are-you-ready first. It takes about 60 minutes. Each answer names the section that teaches the skill, so a wrong answer tells you what to read before you start.

## How a chapter goes

Each chapter has the same parts.

1. A figure and a problem that the chapter solves. As a rule the problem is an operator that is computed on one function, such as the indicator function of an interval.
2. Goals: what you can do after the chapter.
3. Prerequisites: the chapters of this book and of earlier books that the chapter uses.
4. The sections. They have the definitions, the theorems with full proofs, and worked examples. Where a theorem is false at an end point, an example in the same section shows it. A long proof starts with its plan in words. A box with the name "Pitfall" names an error that is easy to make.
5. Algorithms. Each chapter gives algorithms with programs in the language Go. Examples are the maximal function of a table in linear time, the norm of a matrix from $\ell^p$ to $\ell^q$, and the exact area of a union of thin triangles. The programs are in the folder `examples/N13` of the source of the book, with tests that check their numbers against exact values.
6. Lean. Lean is a computer program that checks every step of a proof. Its library Mathlib has Plancherel's theorem, the three lines theorem of Chapter 2 and the covering theorem of Besicovitch of Chapter 1. It has no interpolation theorem and no singular integral on $L^p$, so most theorems of this book still wait for a formal proof. Each chapter has one exercise in Lean. A box with the name "In Lean" gives the Lean name of the statement above it and the statement as Lean reads it, and you can skip it. F1 teaches how to read Lean, from Section 1.6 on.
7. "Check yourself" at the end of each section: short questions, with answers at the end of the chapter.
8. Notes: the history of the ideas, where they go in later mathematics, and other books.
9. A summary.
10. Exercises on a ladder of four steps. One star (★) is a direct use of a section. Two stars (★★) need a choice of method or two sections together. Three stars (★★★) need an idea, and some of them have a hint. Four stars (★★★★) are harder problems, many of them from the original papers. Every exercise has a solution or a hint at the end of its chapter.

A few theorems are stated without proof, because their proofs need other tools or a book of their own. Carleson's theorem on Fourier series and the bound with the first power of the characteristic of an $A_2$ weight are two of them. The text marks each of them and says where to find its proof. Four chapters end with a section whose title starts with "Link". It shows where the chapter meets a book outside the closure. These books are N11 Elliptic Equations, N36 and N37. No later section of this book uses a Link section.

## How to read

Proofs are the main content of this book, and most of them prove an inequality. Read each proof with a pencil, and ask three questions of each inequality.

First, does it scale? Replace $f(x)$ by $f(rx)$ and see how both sides change. An inequality on the whole space can hold for all $f$ only if both sides change by the same factor. This test takes one minute, and it finds the only exponents that are possible.

Second, what happens at the end points? A theorem for $1 < p < \infty$ has a constant that depends on $p$. Ask how it grows as $p$ goes to 1 and to $\infty$, and what is true at $p = 1$. The weak bound, the space BMO and the Hardy space are three answers to this question.

Third, for which functions was the operator defined? Often the formula has a meaning only for smooth functions. The inequality then extends the operator to all of $L^p$, and it does not say that the formula holds there. That needs a bound for a maximal function, and it is a theorem of its own.

A few functions come back in many chapters. Test each new theorem on them.

- The indicator function of $[0, 1]$, for the maximal function, the Hilbert transform and the frequency pieces.
- The power $|x|^{-a}$ on $\mathbb{R}^n$. It is in weak $L^p$ for $ap = n$, in no $L^p$, and it is a weight.
- The function $\log|x|$. It has no bound, and its distance from its mean over a ball is bounded in the mean over that ball.
- The Gaussian $e^{-\pi|x|^2}$, which is its own Fourier transform. It gives equality in some inequalities.
- The indicator function of a long thin rectangle, times a wave along it. Chapters 11 and 12 are about such functions and the many directions that they can have.

## Notation

$|E|$ is the Lebesgue measure of a set $E$ in $\mathbb{R}^n$. $B_r(x)$ is the open ball of radius $r$ with center $x$. $Q$ is a cube with sides parallel to the axes, $\ell(Q)$ is its side length, and $2Q$ is the cube with the same center and twice the side. $f_Q$ is the mean of $f$ over $Q$. $1_E$ is the indicator function of $E$, and $\sigma$ is the surface measure on a sphere or on another surface.

$\lVert f \rVert_p$ is the norm of $L^p(\mathbb{R}^n)$, and $p'$ is the conjugate exponent, with $1/p + 1/p' = 1$. $d_f(\alpha)$ is the measure of the set where $|f| > \alpha$, and $\lVert f \rVert_{p,\infty}$ is the supremum of $\alpha\,d_f(\alpha)^{1/p}$ over $\alpha > 0$. $Mf$ is the maximal function of N6: $Mf(x)$ is the largest mean of $|f|$ over the balls with center $x$. $M_d f$ takes dyadic cubes in the place of the balls.

The Fourier transform is that of N8,
$$ \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x)\,e^{-2\pi i x \cdot \xi} \, dx . $$
$H$ is the Hilbert transform, with the multiplier $-i\operatorname{sign}\xi$, and $R_j$ is the Riesz transform with the multiplier $-i\xi_j/|\xi|$. $T_m$ is the operator with the multiplier $m$, so $T_m f$ has the transform $m\hat{f}$. $\Delta_j f$ is the piece of $f$ whose frequencies are near $2^j$, and $\Delta$ with no index is the Laplacian.

$H^1(\mathbb{R}^n)$ is the Hardy space. In N8 the same symbol is a Sobolev space, which is written $W^{1,2}(\mathbb{R}^n)$ here. The letter $\lambda$ is the large parameter of an oscillating integral, and a height is $\alpha$. The letter $C$ is a constant that can change from line to line, and the text says on what it depends. A reference such as "N8, Section 6.6" points to a section of N8.

The circle $\mathbb{T}$ is $\mathbb{R}/\mathbb{Z}$, so its functions have the period 1, and its waves are $e^{2\pi ikx}$ with integers $k$. In N8 the period is $2\pi$. The change of variables $\theta = 2\pi x$ goes from one to the other.

## The five parts

Part I, Chapters 1 and 2, has the two tools that every later chapter uses. Chapter 1 studies the maximal function on cubes, for general measures and at the end point $p = 1$. Chapter 2 proves the theorems of Riesz and Thorin and of Marcinkiewicz. They turn two bounds into all bounds between them. Part II, Chapters 3 and 4, is about singular integrals. Chapter 3 proves the theorem of M. Riesz on the Hilbert transform, on the line and on the circle. Chapter 4 cuts a function into a good and a bad part, and proves the milestone.

Part III, Chapters 5 and 6, cuts a function by frequency. Chapter 5 proves that the square function of the pieces has the size of the function in $L^p$. Chapter 6 decides which symbols give a bounded operator, by the theorems of Mikhlin and of Marcinkiewicz.

Part IV, Chapters 7 to 9, goes to the end points and to weights. Chapter 7 defines the space BMO and proves the inequality of John and Nirenberg. Chapter 8 cuts a function of the Hardy space into atoms, and proves that BMO is the dual of this space. Chapter 9 finds all weights for which the maximal function is bounded.

Part V, Chapters 10 to 12, uses curvature. Chapter 10 finds the size of an oscillating integral, and with it the decay of the Fourier transform of a surface. Chapter 11 proves the theorem of Stein and Tomas: the Fourier transform of a function in $L^p$ has a restriction to a sphere for some $p > 1$. Chapter 12 builds Besicovitch's set of area 0, and proves Fefferman's theorem on the disc from the start of this page.

## Reading paths

You can read the book in order. The paths below are shorter. Each path holds every section that its sections use, and the program of @fig:n13-chapter-graph checks this section by section.

- The milestone: Sections 1.1 to 1.4, 2.1 to 2.5, 3.1 to 3.3 and 4.1 to 4.6.
- The path to N22 Evolution Equations: Chapters 1 and 2, Sections 3.1 to 3.6, and Chapters 4 and 5. Then read Sections 6.1 to 6.6, 10.1 to 10.6 and 11.1 to 11.5.
- The path to N19 Microlocal Analysis: Chapters 1 and 2, Sections 3.1 to 3.6, and Chapters 4 and 5. Then read Sections 6.1 to 6.6, 7.1 to 7.4 and 10.1 to 10.8.
- The path to N29, N32 and N37: Chapters 1 to 5 and 7 to 9.
- The path to N36 and to T19 The Circle Method: Chapters 1 and 2, and Sections 3.1, 3.2, 4.1 to 4.4 and 4.8. Then read Sections 5.1 to 5.5 and 6.1 to 6.3, and Chapters 10 to 12.
- A course of one semester: Chapters 1 to 4, and Sections 5.1 to 5.4, 6.1 to 6.6 and 7.1 to 7.5. Chapter 12 can serve as a project.
