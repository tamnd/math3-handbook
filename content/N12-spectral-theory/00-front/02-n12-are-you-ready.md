---
title: Are you ready?
---

This test checks the skills that this book uses from N8 Fourier Analysis, and from N6 and N7 in its closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:n12-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 2, 4, 5, 7 and 13 are needed from Chapter 1 on, and Questions 6 and 15 from Chapter 2 on. Questions 1, 3, 8, 11 and 12 are needed for Chapter 3, and Questions 10 and 14 for Chapter 4. Question 9 is needed for Chapter 9, the trace in Question 10 for Chapter 11, and the dispersive bound in Question 14 for Chapter 12.

## Measure and integration

1. Let $\nu$ be the measure on $[0, 1]$ whose distribution function is the Cantor function, and let $\mu = \delta_{1/2} + \lambda + \nu$, where $\lambda$ is Lebesgue measure on $[0, 1]$. Write the Lebesgue decomposition of $\mu$ with respect to $\lambda$. Which part has a density, and what is the density?
2. Let $g$ be a real measurable function on $\mathbb{R}$, and let $f \in L^2(\mathbb{R})$. Show that $\int |e^{itg(x)} - 1|^2 \, |f(x)|^2 \, dx \to 0$ as $t \to 0$. Which theorem do you use, and which function dominates?
3. On $C([0, 1])$ let $\Lambda(\varphi) = \sum_{n \ge 1} 2^{-n}\varphi(1/n)$. Show that $\Lambda$ is a positive linear functional. Which measure $\mu$ gives $\Lambda(\varphi) = \int \varphi \, d\mu$, and what is $\mu([0, 1])$?

## Functional analysis

4. Let $D$ be the set of $a \in \ell^2$ with $\sum n^2|a_n|^2 < \infty$, and let $Ta = (n a_n)$ on $D$. Show that the graph of $T$ is closed in $\ell^2 \times \ell^2$, and that $T$ is not bounded. Why does this not contradict the closed graph theorem?
5. On $L^2(0, 1)$ let $(Mf)(x) = xf(x)$. Find the spectrum of $M$, and show that $M$ has no eigenvalue. For $\lambda \in (0, 1)$, find unit vectors $f_k$ with $\lVert (M - \lambda)f_k \rVert \to 0$.
6. Let $T$ be a bounded self-adjoint operator on a Hilbert space, and let $z = a + ib$ with $b \ne 0$. Show that $\lVert (T - z)x \rVert \ge |b|\,\lVert x \rVert$ for every $x$. What does this give for the norm of $(z - T)^{-1}$?
7. On $L^2(0, 1)$ let $(Vf)(x) = \int_0^x f(y) \, dy$. Show that $V^n$ is the integral operator with the kernel $(x - y)^{n-1}/(n - 1)!$ for $y < x$ and 0 for $y > x$, and that $\lVert V^n \rVert \le 1/(n - 1)!$. Find the spectral radius and the spectrum of $V$. Is 0 an eigenvalue?
8. On $L^2(0, 1)$ let $(Kf)(x) = \int_0^1 \min(x, y) f(y) \, dy$. Find the eigenvalues and the normalized eigenfunctions of $K$.
9. Use the function $f = 1$ in the Rayleigh quotient of $K$ in Question 8 to find a lower bound for the largest eigenvalue of $K$. Compare it with the exact value.
10. For $K$ of Question 8, compute $\int_0^1\!\int_0^1 \min(x, y)^2 \, dx \, dy$ and $\int_0^1 \min(x, x) \, dx$. Which sums of the eigenvalues of $K$ are they?
11. Let $T$ be a bounded self-adjoint operator with $\sigma(T) = [0, 1] \cup \{2\}$. Find $\lVert T^2 - 2T \rVert$. Show that there is a continuous function $g$ on $\sigma(T)$ for which $g(T)$ is a projection, not 0 and not the identity, that commutes with $T$.
12. For $M$ of Question 5 and a continuous function $f$ on $[0, 1]$, which operator is $f(M)$? Find $\sqrt{M}$ and $(M + 1)^{-1}$.

## Fourier analysis

13. Use the transform $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi}\,dx$. For $f$ in the Schwartz space of $\mathbb{R}$, show that $-f''$ has the transform $4\pi^2\xi^2\hat{f}$ and that $\lVert f' \rVert_2^2 = \langle f, -f'' \rangle$. For which $f \in L^2(\mathbb{R})$ is $\xi^2\hat{f}$ in $L^2(\mathbb{R})$?
14. Let $u$ solve $iu_t + u_{xx} = 0$ on $\mathbb{R}$ with $u(\cdot, 0) = f$ in the Schwartz space. Write $\hat{u}(\xi, t)$ in terms of $\hat{f}$, and show that $\lVert u(\cdot, t) \rVert_2 = \lVert f \rVert_2$ for all $t$. Which bound does N8 give for $|u(x, t)|$ in terms of $\lVert f \rVert_1$?
15. Let $h_0(x) = e^{-\pi x^2}$. Show that $h_0$ is its own transform, and that $-h_0'' + 4\pi^2x^2h_0 = 2\pi h_0$.
