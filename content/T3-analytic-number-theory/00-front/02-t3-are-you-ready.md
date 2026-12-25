---
title: Are you ready?
---

This test checks the skills that this book uses from T1 Elementary Number Theory and from N5 Complex Analysis, and two skills from N3. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:t3-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 3, 6, 7, 8 and 9 are needed from Chapter 1 on, and Questions 13, 14 and 15 from Chapter 2 on. Questions 10 and 12 are needed for Chapter 3, Questions 4 and 5 for Chapter 4, and Question 11 for Chapter 6.

## Number theory

1. Find $\varphi(60)$, $\mu(60)$, $\mu(30)$, $\tau(60)$, $\Lambda(32)$ and $\Lambda(60)$. What is the sum of $\Lambda(d)$ over all divisors $d$ of 60?
2. Let $f(n) = \sum_{d \mid n} \mu(d)/d$. Write $f$ with the help of $\varphi$, and find $f(30)$. Which Dirichlet convolution gives $\varphi$?
3. Find $\tau(1) + \tau(2) + \cdots + \tau(10)$ in two ways: from the values of $\tau$, and by counting the pairs $(a, b)$ of positive integers with $ab \le 10$ by the hyperbola method.
4. Show that 3 is a primitive root modulo 7, and find the index of 2 to this base. Use indices to solve $x^3 \equiv 1$ and $x^2 \equiv 2$ modulo 7.
5. Find the Legendre symbols of 3, of 5 and of 15 modulo 43. Then find a number whose square is 15 modulo 43.
6. Find $e^{\theta(10)}$ and $e^{\psi(10)}$, where $\theta(x)$ is the sum of $\log p$ over the primes $p \le x$ and $\psi(x)$ is the sum of $\Lambda(n)$ over the integers $n \le x$. What is the second number in words? What do Chebyshev's bounds say about $\pi(x)$?

## Integrals and series

7. Find the Riemann-Stieltjes integral of $x^2$ with the integrator $\lfloor x \rfloor$ from $1/2$ to $7/2$. Then use integration by parts to write $1 + \frac12 + \cdots + \frac1N$ as an ordinary integral with $\lfloor x \rfloor$ in it.
8. Does $\sum_{n \ge 1} n^{-x}$ converge uniformly for $x \ge 2$? Does it converge uniformly for $x > 1$?

## Complex analysis

9. Let $s = \sigma + it$. Find $|n^{-s}|$. Why is $\sum_{n \ge 1} n^{-s}$ holomorphic for $\operatorname{Re} s > 1$, and what is its derivative?
10. Let $x > 0$. Find the poles of $\dfrac{x^s}{s(s + 1)}$ as a function of $s$ and the residues there.
11. Let $f(s) = \dfrac{s^2(s - 1)}{s - 3}$. Find the integral of $f'(s)/f(s)$ over the circle $|s| = 2$, and over the circle $|s| = 4$. Both circles run once counterclockwise.
12. Let $x \ge 1$ and $T > 0$. Show that the integral of $x^s/s^2$ along the straight segment from $iT$ to $2 + iT$ is at most $2x^2/T^2$ in absolute value.
13. Where are the poles of $\Gamma(s)$? Does $\Gamma$ have zeros? Find $\Gamma(5/2)$ and $\Gamma(-1/2)$ from $\Gamma(1/2) = \sqrt{\pi}$.
14. Which poles has $\zeta(s)$, and what are the residues? The functional equation says that $\pi^{-s/2}\,\Gamma(s/2)\,\zeta(s)$ does not change when $s$ is replaced by $1 - s$. Use it with $\zeta(2) = \pi^2/6$ to find $\zeta(-1)$, and use it to show that $\zeta(-2) = 0$.
15. Hadamard's theorem writes an entire function of order 1 with $f(0) \ne 0$ as a product over its zeros $a_1, a_2, \ldots$ and one more factor. Write this product. What does it give for $f(z) = \dfrac{\sin \pi z}{\pi z}$, and why is the extra factor equal to 1?
