---
title: Are you ready?
---

This test checks the skills that this book uses from N1 Calculus and A1 Linear Algebra. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:n2-answers, and each answer names the section of N1 or A1 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1 to 3, 13 and 14 are needed from Chapter 1 on, and Questions 4 to 6 from Chapter 3 on. Questions 7 and 8 are needed for Chapters 6, 7 and 9, and Question 15 for Chapters 6, 7, 9 and 11. Questions 9 and 10 are needed for Chapters 3, 10, 12 and 13. Question 11 is needed for Chapters 10 and 11, and Question 12 for Chapter 8.

## Limits and continuity

1. Let $x_n = \cos(n\pi/2) + 1/n$ for $n = 1, 2, 3, \dots$. Find the supremum of the set of its terms. Is it one of the terms? Find three convergent subsequences with three different limits. Why does the Bolzano-Weierstrass theorem promise at least one convergent subsequence?
2. Prove with $\varepsilon$ and $\delta$ that $f(x) = x^2$ is continuous at $3$. Then let $g(x) = x/|x|$ for $x \ne 0$ and $g(0) = 0$. Use a sequence to show that $g$ is not continuous at $0$.
3. Let $f(x) = 1/x$. Does $f$ have a largest value on $[1, 2]$? On $(0, 1]$? Is $f$ uniformly continuous on $[1, 2]$? On $(0, 1]$?

## Derivatives

4. Let $f(x) = x^3$. Write $f(2 + h) = 8 + 12h + r(h)$, find $r(h)$, and show that $r(h)/h \to 0$ as $h \to 0$. What is the tangent line of the graph at $x = 2$?
5. Differentiate $\sin(t^2)$ and $e^{\cos t}$. Then let $f(x) = x^3 + x$. Show that $f$ has an inverse function on $\mathbb{R}$, and find $(f^{-1})'(2)$.
6. Use the mean value theorem to prove that $|\arctan x - \arctan y| \le |x - y|$ for all real $x$ and $y$.
7. Find the Taylor polynomial of order 2 of $f(x) = \sqrt{1 + x}$ at $0$. Use the remainder of Lagrange to show that its error is less than $10^{-4}$ for $|x| \le 0.1$.
8. Let $f(x) = x^3 - 3x$. Find its critical points, and decide with the second derivative whether each one is a local minimum or a local maximum. Then find the largest and the smallest value of $f$ on $[-2, 3]$.

## Integrals and numerical methods

9. Let $f = 0$ on $[0, 2]$, except at one point, where $f(1) = 3$. Use lower and upper sums to prove that $f$ is integrable on $[0, 2]$ with the integral $0$.
10. Compute $\int_0^1 x e^{x^2} \, dx$. Then find the derivative of $F(x) = \int_0^{x^2} \cos t \, dt$.
11. Show that $\int_1^\infty dx/x^2$ converges, and find its value. Does $\int_1^\infty dx/x$ converge? Then use $\int_{-\infty}^{\infty} e^{-x^2} \, dx = \sqrt{\pi}$ to find $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx$.
12. Show that $g(x) = \cos x$ maps $[0, 1]$ into itself and that $|g(x) - g(y)| \le \sin(1) \, |x - y|$ for $x$ and $y$ in $[0, 1]$. What does this say about the iteration $x_{k+1} = \cos x_k$? Then do two steps of Newton's method for $x^2 - 2 = 0$ from $x_0 = 1$.

## Linear algebra

13. Let $\mathbf{u} = (1, 2, 2)$ and $\mathbf{v} = (2, -2, 1)$. Find their lengths and the angle between them. Find the cross product $\mathbf{u} \times \mathbf{v}$ and the area of the parallelogram on $\mathbf{u}$ and $\mathbf{v}$. Then find an equation of the plane through the origin that contains $\mathbf{u}$ and $\mathbf{v}$.
14. Let $S$ turn the plane by $90^\circ$ counterclockwise about the origin, and let $T(x, y) = (x + 2y, 3y)$. Write the matrices of $S$, $T$ and $T \circ S$. Find the determinant of $T \circ S$ in two ways. What is the area of the image of the unit square under $T \circ S$? Is $T \circ S$ invertible?
15. Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Find its eigenvalues and an orthogonal basis of eigenvectors. Write the quadratic form $q(\mathbf{x}) = \mathbf{x}^{\mathsf T} A \mathbf{x}$, and decide whether $A$ is positive definite. Find the largest and the smallest value of $q$ on the unit circle. Is $B = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$ positive definite?
