---
title: Are you ready?
---

This test checks the skills that this book uses from A1 Linear Algebra, N2 Multivariable Calculus, N3 Real Analysis and N6 Measure. It has 15 questions. Do them with a pencil. Most people need about 60 minutes. The answers are at the back of the book, in @sec:g26-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 6 and 8 are needed for Chapter 1. Questions 5, 9, 10 and 11 are needed for Chapter 2, and Questions 12 and 15 for Chapter 5. Questions 4 and 14 are needed for Chapter 6, and Question 7 for Chapter 8. Question 3 is needed for Chapter 9, and Question 13 for Chapter 10.

## Linear algebra

1. The four points $(0, 0)$, $(2, 0)$, $(0, 2)$ and $(2, 2)$ lie in the plane. Find numbers $\lambda_1, \lambda_2, \lambda_3, \lambda_4$, not all 0, with $\sum \lambda_i = 0$ and $\sum \lambda_i x_i = 0$. Why do such numbers exist for each $n + 2$ points of $\mathbb{R}^n$?
2. The subspaces $U$ and $W$ of $\mathbb{R}^5$ have the dimensions 4 and 3. Which dimensions can $U \cap W$ have?
3. Let $A = \begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix}$. Show that $E = \{x \in \mathbb{R}^2 : \langle x, Ax \rangle \le 1\}$ is an ellipse. Find the lengths and the directions of its half-axes, and find its area.
4. Find the area of the parallelogram in $\mathbb{R}^3$ with the sides $a = (1, 0, 1)$ and $b = (0, 1, 1)$. Let $c = (1, 1, 0)$. What is the volume of the parallelepiped with the edges $a$, $b$ and $c$?

## Calculus of several variables

5. Let $f(x, y) = x^2 + xy + y^2$. Show that $f$ is convex. Write the tangent plane at $(1, 0)$, and say on which side of it the graph lies.
6. Find the distance of the plane $x + 2y + 2z = 9$ from the origin and the nearest point of the plane. On which side of the plane is the point $(1, 1, 1)$?
7. Find the largest value of $x + 2y + 2z$ on the unit sphere and on the ellipsoid $\frac{x^2}{4} + y^2 + z^2 = 1$. Where does the ellipsoid have it?
8. Let $F$ be a nonempty closed subset of $\mathbb{R}^n$, which can be unbounded, and let $p$ be a point. Show that $F$ has a point that is nearest to $p$. Give an example with more than one nearest point.

## Metric spaces

9. Find the Hausdorff distance between the closed unit disc and the square $[-1, 1]^2$.
10. The functions $f_1, f_2, \ldots$ on $[0, 2\pi]$ satisfy $|f_k(s)| \le 3$ and $|f_k(s) - f_k(t)| \le 3|s - t|$ for all $s$, $t$ and $k$. Why does some subsequence converge uniformly? What can you say about its limit? Show with the functions $\sin(k t)$ that the second condition is needed.

## Measure and integral

11. Find the volume of $T = \{(x, y, z) : x, y, z \ge 0, \ x + y + z \le 1\}$ by slices. What is the volume of the same set in $\mathbb{R}^n$?
12. Let $f(x) = 1 - |x|^2$ on the closed unit disc of $\mathbb{R}^2$, and $f = 0$ outside. Find the area of $\{f > t\}$ for $0 \le t < 1$, and compute $\int f$ from these areas.
13. Let $\rho$ be a positive continuous function on the sphere $S^{n-1}$, and let $K$ be the set of all $t u$ with $u \in S^{n-1}$ and $0 \le t \le \rho(u)$. Write the volume of $K$ as an integral over the sphere. Check the formula for the ball of radius 2 in $\mathbb{R}^3$.
14. For a continuous function $f$ on the unit circle let $\Lambda(f) = f(1, 0) + f(0, 1) + f(-1, 0) + f(0, -1)$. Which measure $\mu$ has $\Lambda(f) = \int f \, d\mu$ for all $f$? Is it the only one? Now let $\mu_k$ have the mass $\frac1k$ at each of the $k$ corners of a regular $k$-gon in the circle. What is the weak limit of $\mu_k$ as $k \to \infty$?
15. Let $f \colon [0, 1] \to \mathbb{R}$ be continuous and increasing. Does $f$ have a derivative almost everywhere? Must $\int_0^1 f'(t) \, dt = f(1) - f(0)$ hold? What changes if $|f(s) - f(t)| \le C |s - t|$ for all $s$ and $t$?
