---
title: Are you ready?
---

This test checks the skills that this book uses from N11 Elliptic Equations, from G4 Manifolds and from the books before them. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:n20-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 4 and 14 are needed for Chapter 1, and Question 6 for Chapter 2. Questions 5, 10, 11 and 12 are needed for Chapter 3, and Question 13 for Chapter 4. Question 9 is needed for Chapter 8, Question 15 for Chapter 10, and Questions 7 and 8 for Chapter 11.

## Measures

1. The Cantor set $C$ consists of two copies of itself, each smaller by the factor 3. What is its Hausdorff dimension $s$? By which factor does $\mathcal{H}^s$ of a set grow if the set is enlarged by the factor 3?
2. Let $f$ be 1 on the square $[0, 1]^2$ and 0 outside it. Find the limit of the averages of $f$ over small discs around an inner point, around the middle of a side and around a corner. What does Lebesgue's differentiation theorem say about these limits?
3. Look at the intervals $(0, 2)$, $(1, 4)$, $(3, 5)$ and $(4.5, 8)$. Choose disjoint ones as in the proof of Vitali's covering lemma, the longest first. Check that the chosen intervals, enlarged three times around their centers, cover the union.
4. Let $\mu_j$ be the measure on $\mathbb{R}$ with the mass $1/j$ at each of the points $1/j, 2/j, \ldots, j/j$. Let $\nu_j$ be the unit mass at the point $j$. For a continuous $f$ with compact support, find the limits of $\int f \, d\mu_j$ and of $\int f \, d\nu_j$. Where does the mass of $\nu_j$ go?
5. Let $f(x) = \max(1 - |x|, 0)$ on $\mathbb{R}^2$. What are the sets $\{f > t\}$ for $0 < t < 1$? Find $\int f \, dx$ with the layer cake formula.

## Weak derivatives and elliptic equations

6. What is the weak derivative of $|x|$ on $(-1, 1)$? Show that the function that is 0 on $(-1, 0)$ and 1 on $(0, 1)$ has no weak derivative in $L^1_{\mathrm{loc}}(-1, 1)$. What is its derivative as a distribution?
7. Let $u$ be a weak solution of $-\operatorname{div}(A\nabla u) = 0$ in the unit ball with $|u| \le 1$. The matrix $A$ is measurable, and its constants of ellipticity are 1 and 4. What does the theorem of De Giorgi, Nash and Moser say about $u$ in the ball of radius $1/2$? On what do its constants depend?
8. Write the area of the graph of $u$ over a plane region $U$. Which equation does $u \in C^2(U)$ solve if its graph has the least area for its boundary values? Do $ax + by + c$ and $x^2 + y^2$ solve it?

## Forms and submanifolds

9. Let $\omega = x \, dy - y \, dx$ on $\mathbb{R}^2$. Find $d\omega$, and find the integral of $\omega$ over the unit circle by Stokes's theorem.
10. Let $f(r, \theta) = (r\cos\theta, r\sin\theta)$. Find the pullback $f^*(dx \wedge dy)$.
11. Let $F(x, y, z) = x^2 + y^2 - z^2$. For which $c$ is $c$ a regular value of $F$? What goes wrong for $c = 0$?
12. Find the area of the parallelogram in $\mathbb{R}^3$ with the sides $(1, 0, 2)$ and $(0, 1, 2)$ in two ways: from its three $2 \times 2$ minors, and from the matrix of the inner products of the sides.

## Compactness and harmonic functions

13. The functions $f_j : [0, 1] \to [0, 1]$ all satisfy $|f_j(x) - f_j(y)| \le |x - y|$. What does the theorem of Arzelà and Ascoli give? What do you know about the limit?
14. Let $\ell_j$ be linear functionals of norm at most 1 on a separable Banach space. What does the theorem of Banach and Alaoglu say about a subsequence? Can all $\ell_j$ have the norm 1 and the limit be 0?
15. A function $u$ is harmonic near the closed unit disc, and $u(\cos\theta, \sin\theta) = \cos^2\theta$. Find $u(0)$. Another function $v$ is harmonic on the whole plane with $|v| \le 1$. Bound $|\nabla v(0)|$ from a disc of radius $R$, and let $R \to \infty$. What follows for $v$?
