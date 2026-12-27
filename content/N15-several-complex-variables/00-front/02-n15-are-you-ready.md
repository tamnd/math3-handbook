---
title: Are you ready?
---

This test checks the skills that this book uses from N5 Complex Analysis, N7 Functional Analysis, G4 Smooth Manifolds, A7 Commutative Algebra and A10 Homological Algebra. It has 15 questions. Do them with a pencil. Most people need about 75 minutes. The answers are at the back of the book, in @sec:n15-answers, and each answer names the section that teaches the skill.

If you get 10 or more of the first 12 right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 5, 6 and 10 are needed for Chapter 1. Questions 3 and 12 are needed for Chapter 2, and Question 4 for Chapter 7. Questions 7, 8 and 9 are needed for Chapter 5, and Question 11 for Chapter 11.

Questions 13, 14 and 15 are needed only for Chapters 7 to 10 and for Sections 12.7 and 12.8. If you want the milestone of the book, you can leave them for later.

## One complex variable

1. The entire function $f$ satisfies $\lvert f(z) \rvert \le 5 + \lvert z \rvert^{3/2}$ for all $z \in \mathbb{C}$. Show that $f$ is a polynomial of degree at most 1.
2. The function $f$ is holomorphic on the unit disc, and $f\left(\frac1k\right) = 0$ for $k = 2, 3, 4, \ldots$ What is $f$? The function $g(z) = \sin \frac{\pi}{1 - z}$ is holomorphic on the unit disc too. Find infinitely many zeros of $g$. Why is $g$ not the zero function?
3. The function $f$ is holomorphic for $0 < \lvert z \rvert < 1$, and $\lvert f(z) \rvert \le \lvert z \rvert^{-1/2}$ there. Show that $f$ extends to a holomorphic function on the disc.
4. How many zeros does $z^5 - 5z + 1$ have in $\lvert z \rvert < 1$? How many does it have in $\lvert z \rvert < 2$? Count them with multiplicity.
5. The functions $f_1, f_2, \ldots$ are holomorphic on the unit disc with $\lvert f_m \rvert \le 1$. For each $k \ge 2$ the numbers $f_m\left(\frac1k\right)$ tend to 0 for $m \to \infty$. Show that $f_m \to 0$ uniformly on each compact subset of the disc.
6. Let $f(z) = z \bar z^2$. Compute $\frac{\partial f}{\partial z}$ and $\frac{\partial f}{\partial \bar z}$. At which points is $f$ complex differentiable? Let $g$ be holomorphic without zeros. Show that $\log \lvert g \rvert$ is harmonic.

## Hilbert spaces and distributions

7. For $f \in L^2(0, 1)$ let $\ell(f) = \int_0^{1/2} f$. Find the function $g$ with $\ell(f) = \int_0^1 \bar g f$ for all $f$, and find the norm of $\ell$. Which constant is nearest to the function $x$ in $L^2(0, 1)$, and how far is it from $x$?
8. The vectors $x_m$ converge weakly to $x$ in a Hilbert space. Show that $\lVert x \rVert \le \liminf \lVert x_m \rVert$. Give a sequence of unit vectors that converges weakly to 0. Which sequences in a Hilbert space have a weakly convergent subsequence for sure?
9. Let $f_m \to f$ and $f_m' \to g$ in $L^2(\mathbb{R})$, where $f_m'$ is the derivative in the sense of distributions. Show that $f' = g$. Which property of the operator $f \mapsto f'$ is this? What are the first and the second derivative of the distribution $\lvert x \rvert$?

## Forms and manifolds

10. Let $\omega = \frac{x \, dy - y \, dx}{x^2 + y^2}$ on the plane without the origin. Compute $d\omega$. Is $\omega$ the differential of a function?
11. Find $\int x \, dy \wedge dz$ over the unit sphere of $\mathbb{R}^3$, with the normal that points out.
12. The set $K$ is compact, $U$ is open in $\mathbb{R}^n$, and $K \subset U$. Why is there a smooth function on $\mathbb{R}^n$ that is 1 near $K$ and 0 outside a compact subset of $U$? Let $p$ be a smooth real function on $\mathbb{R}^n$. For which numbers $c$ is the set $p = c$ a smooth hypersurface with $dp \ne 0$ at each point?

## Rings and sheaves

13. Let $\mathfrak{m} = (x, y)$ be the maximal ideal of $\mathbb{C}[[x, y]]$. Do $x + y^2$ and $y - x^3$ generate $\mathfrak{m}$? Do $x + y^2$ and $x - y^2$ generate it?
14. Let $R = \mathbb{C}[x, y] / (y^2 - x^3)$. Show that $R$ is a finite extension of $\mathbb{C}[x]$, and give a basis. What is the dimension of $R$? Which prime ideals of $R$ meet $\mathbb{C}[x]$ in the ideal $(x)$?
15. On the circle $S^1$ let $\mathcal{C}$ be the sheaf of continuous functions with complex values, and $\mathcal{C}^*$ the sheaf of those without zeros. Which short exact sequence does the exponential function give? Is the function $z$ on $S^1$ the exponential of a continuous function? What does the long exact sequence say about $H^1(S^1, \mathbb{Z})$?
