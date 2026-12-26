---
title: Are you ready?
---

This test checks the skills that this book uses from N7 Functional Analysis, N8 Fourier Analysis, N5 Complex Analysis, N2 Multivariable Calculus and A2 Advanced Linear Algebra. It has 15 questions. Do them with a pencil. Most people need about 75 minutes. The answers are at the back of the book, in @sec:n24-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 6 and 8 are needed for Chapter 1. Questions 2, 3, 5 and 15 are needed for Chapter 2, and Questions 13 and 14 for Chapter 5. Questions 7, 9 and 10 are needed for Chapter 6, Question 4 for Chapter 7, and Questions 11 and 12 for Chapter 8.

## Operators

1. Let $(Ku)(x) = \int_0^1 x y \, u(y) \, dy$ on $C[0, 1]$ with the sup norm. Find the norm of $K$. Why does $u - \frac12 K u = g$ have exactly one solution for each $g \in C[0, 1]$? Find it for $g = 1$.
2. Which of these operators on $L^2(0, 1)$ are compact? (a) $u \mapsto x u(x)$. (b) $u \mapsto \int_0^x u(y) \, dy$. (c) $u \mapsto u - \int_0^1 u(y) \, dy$. What does a compact operator do with a sequence that converges weakly to 0?
3. Let $K$ be a compact operator on a Banach space. The equation $u - Ku = 0$ has only the solution $u = 0$. What can you say about $u - Ku = g$? Now let $Ku = \int_0^1 u(y) \, dy$ on $L^2(0, 1)$. For which $g$ does $u - Ku = g$ have a solution, and what are all solutions?
4. The operator $L$ on $\ell^2$ sends $(x_0, x_1, x_2, \ldots)$ to $(x_1, x_2, x_3, \ldots)$. Find the null space, the range and the index of $L$. What is the index of $L^3$? What is the index of $L^3 + K$ with a compact operator $K$?
5. Let $(Vu)(x) = \int_0^x u(y) \, dy$ on $L^2(0, 1)$. Its singular values are $\frac{2}{(2n - 1)\pi}$ for $n = 1, 2, \ldots$. Find the Hilbert-Schmidt norm of $V$ from its kernel. Which sum does this give?
6. What is a character of a commutative Banach algebra? The function $a(\theta) = \frac52 - 2\cos\theta$ has an absolutely convergent Fourier series and no zero. What does Wiener's lemma say about $\frac1a$? Check it with the formula $\sum_{k \in \mathbb{Z}} r^{|k|} e^{ik\theta} = \frac{1 - r^2}{1 + r^2 - 2r\cos\theta}$ for $r = \frac12$.

## Fourier series and integrals

7. Let $f(\theta) = \sum_{k \ge 0} 2^{-k} e^{ik\theta}$. Find the mean of $|f|^2$ over the circle. Which numbers $c_k$, $k \in \mathbb{Z}$, are the Fourier coefficients of a function in $L^2$ of the circle?
8. Find $\int_{-\infty}^\infty e^{-|x|} e^{i\omega x} \, dx$ for real $\omega$. Let $k(x) = e^{-|x|}$. What is the same integral for the convolution $k * k$? What is its limit as $\omega \to \infty$ if $e^{-|x|}$ is replaced by any function in $L^1(\mathbb{R})$?
9. The Hilbert transform $H$ on $L^2(\mathbb{R})$ multiplies the Fourier transform by $-i \operatorname{sgn} \xi$. What is $H^2$? What is the norm of $Hf$? Is $H$ compact?

## Complex analysis

10. The unit circle has the positive orientation. Find $F(z) = \frac{1}{2\pi i} \int_{|\tau| = 1} \frac{\tau + 1/\tau}{\tau - z} \, d\tau$ for $|z| < 1$ and for $|z| > 1$. What is the difference of the two formulas at a point $z$ of the circle?
11. Let $a(z) = z^2 + \frac{z}{2}$. How many times does the curve $a(e^{i\theta})$, $0 \le \theta \le 2\pi$, go around the point 0? How many times does it go around the point 1?
12. An entire function $f$ satisfies $|f(z)| \le 5 + |z|^{3/2}$ for all $z$. What can $f$ be? What is $f$ if it tends to 0 as $z \to \infty$?
13. Find the function $u$ that is harmonic in the unit disc, continuous on the closed disc, and equal to $3 + \cos 2\theta$ on the circle. Why is there only one? How do you find $u(0)$ without a formula for $u$?

## Two dimensions and matrices

14. Let $D$ be a region with a smooth closed boundary curve $\Gamma$ and the outer normal $n$. Let $u$ be harmonic in a neighborhood of the closed region. Show that $\int_\Gamma \partial_n u \, ds = 0$. What is the integral of $\partial_n \log |x|$ over a circle around 0? Why is this no contradiction?
15. Let $\mu_1, \ldots, \mu_N$ be the eigenvalues of a complex matrix $A = (a_{ij})$, with multiplicity. Compare $\sum |\mu_j|^2$ with $\sum |a_{ij}|^2$ for the matrix with the rows $(1, 1)$ and $(0, 1)$. Prove that the first sum is never larger than the second.
