---
title: Are you ready?
---

This test checks the skills that this book uses from N5 Complex Analysis and N7 Functional Analysis, and from N6 Measure, N3 Real Analysis and A2 Advanced Linear Algebra in their closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:n8-answers, and each answer names the section of N5, N6, N7, N3 or A2 that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 4, 5, 7, 8, 10 and 15 are needed from Chapter 1 on, and Questions 2 and 14 from Chapter 2 on. Questions 9 and 12 are needed for Chapter 3, and Questions 1, 3 and 6 for Chapter 5. Question 11 is needed for Chapter 6, and Question 13 for Chapter 9.

## Complex analysis

1. Compute $\int_{-\infty}^{\infty} dx/(1 + x^2)$ by the residue theorem, with a half disc in the upper half-plane. Then compute $\int_{-\infty}^{\infty} \cos x/(1 + x^2) \, dx$ in the same way, with $e^{iz}$ in the place of $\cos z$.
2. For $0 \le r < 1$ let $P_r(t) = (1 - r^2)/(1 - 2r\cos t + r^2) = \sum_{n \in \mathbb{Z}} r^{|n|} e^{int}$. Compute the Poisson integral $\frac{1}{2\pi}\int_{-\pi}^{\pi} P_r(\varphi - t)\cos t \, dt$. Which harmonic function of $x + iy = re^{i\varphi}$ is it?

## Measure and integration

3. Compute $\int_{\mathbb{R}^2} e^{-(x^2 + y^2)} \, dx \, dy$ in polar coordinates. Deduce the values of $\int_{\mathbb{R}} e^{-x^2} \, dx$ and $\int_{\mathbb{R}} e^{-\pi x^2} \, dx$.
4. Find the norms $\|f\|_1$ and $\|f\|_2$ of $f(x) = e^{-|x|}$ on $\mathbb{R}$.
5. Let $f = g = 1_{[0, 1]}$ on $\mathbb{R}$. Compute $f * g$ and its norms in $L^1$ and in $L^2$. Check Young's inequality $\|f * g\|_p \le \|f\|_1 \|g\|_p$ for $p = 1$ and for $p = 2$.
6. Show that $\int_{\mathbb{R}} e^{-x^2}\cos(tx) \, dx$ tends to $\int_{\mathbb{R}} e^{-x^2} \, dx$ as $t \to 0$. Which theorem lets you take the limit inside the integral, and with which bound?
7. Let $f(x, y) = e^{-|x| - |y|}$ on $\mathbb{R}^2$. Why may you integrate $f$ in either order? Compute $\int_{\mathbb{R}^2} f$.
8. Let $\mu$ be the Haar measure of the circle group $\mathbb{T} = \{z \in \mathbb{C} : |z| = 1\}$ with $\mu(\mathbb{T}) = 1$. Find the measure of the arc $\{e^{it} : 0 \le t \le \pi/3\}$.

## Hilbert spaces and operators

9. In $L^2[-\pi, \pi]$, find the projection of $f(x) = x$ onto the span of $1$, $\cos x$ and $\sin x$. Find the squared distance from $f$ to this span.
10. Compute the coefficients $c_n = \frac{1}{2\pi}\int_{-\pi}^{\pi} \theta e^{-in\theta} \, d\theta$ of the sawtooth. What does Bessel's inequality say about $\sum_{n=1}^{N} 1/n^2$?
11. Let $g = 1_{[0, 1]}$, and let $Tf = f * g$ on $L^2(\mathbb{R})$. Show that $\|T\| \le 1$. Compute $\|Tf\|_2$ for $f = 1_{[0, n]}$, and find $\|T\|$.
12. Give a sequence of functions on $[0, 1]$ that tends to 0 in $L^2$ and converges at no point of $[0, 1]$.

## Linear algebra and real analysis

13. For $N = 4$ the discrete Fourier transform of A2 is $X_k = \frac{1}{2}\sum_{j=0}^{3} e^{-2\pi ijk/4} x_j$. Compute it for $x = (1, 1, 0, 0)$, and check that $\|X\| = \|x\|$.
14. Find the total variation of $\sin x$ on $[0, 2\pi]$.
15. Show that $\sum_{k=1}^{\infty} \cos(kx)/k^2$ converges uniformly on $[0, 2\pi]$. Use the M-test to bound the distance from its sum to the partial sum $\cos x + \cos(2x)/4$.
