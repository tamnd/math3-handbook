---
title: Are you ready?
---

This test checks the skills that this book uses from N4 Ordinary Differential Equations, N5 Complex Analysis, N6 Measure, N8 Fourier Analysis and N3 Real Analysis. It has 15 questions. Do them with a pencil and a simple calculator. Most people need about 60 minutes. The answers are at the back of the book, in @sec:n23-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Question 9 is needed for almost every chapter. Questions 6 and 7 are needed for Chapter 1, Questions 8 and 14 for Chapter 2, and Question 13 for Chapter 3. Questions 8, 10, 11, 12 and 14 are needed for Chapter 4, Questions 2, 5 and 7 for Chapter 5, and Questions 5, 7 and 14 for Chapter 6. Questions 1, 5 and 6 are needed for Chapter 7, Questions 4 and 11 for Chapter 8, and Questions 1, 2, 4 and 7 for Chapter 9. Questions 3, 5, 7, 10 and 14 are needed for Chapter 10, Questions 5, 10, 11 and 12 for Chapter 11, and Question 15 for Chapters 12 and 13.

## Differential equations

1. Consider the equation $x^2 y'' + x y' + (x^2 - \frac19) y = 0$. What kind of point is 0? Find the indicial equation and its roots. Does the method of Frobenius give two independent solutions as series, without a logarithm?
2. Two solutions of $y'' + \frac1x y' + y = 0$ on $(0, \infty)$ have the Wronskian 2 at $x = 1$. Find their Wronskian for all $x > 0$. Can both solutions and their first derivatives stay bounded as $x$ tends to 0?
3. Solve $y' + 2y = e^{-t}$ with $y(0) = 1$ by the Laplace transform. Which fact on the transform does the last step use?
4. Let $y$ be a real solution of $y'' + \left(1 + \frac{1}{4x^2}\right) y = 0$ on $(0, \infty)$ that is not the zero function. Show that $y$ has a zero in each interval $(a, a + \pi)$ with $a > 0$.

## Complex functions

5. Compute $\int_{-\infty}^\infty \frac{\cos x}{x^2 + 1} \, dx$ with a residue. Why do you put $e^{iz}$ into the integral, and not $\cos z$?
6. Compute $\Gamma(\frac14) \, \Gamma(\frac34)$ without a table. Find the residue of $\Gamma$ at $-2$.
7. Let $z^{1/2} = e^{\frac12 \operatorname{Log} z}$ for $z$ outside $(-\infty, 0]$. Find the limits of $z^{1/2}$ as $z$ tends to $-4$ from the upper half plane and from the lower half plane. Is $(zw)^{1/2} = z^{1/2} w^{1/2}$ for $z = w = e^{3\pi i/4}$?
8. What do you know about the zeta function at the point 1, and about its zeros on the line $\operatorname{Re} s = 1$? What follows for $-\frac{\zeta'(s)}{\zeta(s)} - \frac{1}{s - 1}$ near the points of this line?

## The integral of Lebesgue

9. Find $\lim_{n \to \infty} \int_0^\infty \frac{n \sin(x/n)}{x (1 + x^2)} \, dx$, and name the theorem that you use. Let $f_n$ be $n$ on $(0, \frac1n)$ and 0 elsewhere. Why does the same theorem not apply to $\int f_n \, dx$?
10. Let $f$ and $g$ be in $L^1(\mathbb{R})$. For which $x$ does $(f * g)(x) = \int f(x - y) g(y) \, dy$ exist, and how large is its norm in $L^1$? What happens to $\int \lvert f(x - h) - f(x) \rvert \, dx$ as $h$ tends to 0?

## Fourier series and transforms

11. Let $a > 0$. Write the Fourier transform of $e^{-ax^2}$, with $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} \, dx$. What does its value at 0 say?
12. Let $f(x) = \max(0, 1 - \lvert x \rvert)$. Write $f$ as a convolution, and find $\hat f$ and its zeros. What is $\int \hat f(\xi) \, d\xi$?
13. Find the limit of the means of the partial sums of $1 - 1 + 1 - 1 + \cdots$, and its Abel sum. Do the same for $1 - 2 + 3 - 4 + \cdots$, if the limits exist.
14. Use Poisson summation to compute $\sum_{n = -\infty}^{\infty} e^{-\pi n^2/100}$ with an error far below $10^{-100}$. What does the Fourier transform of a function in $L^1(\mathbb{R})$ do at infinity?

## Best approximation

15. Show that $p(x) = \frac34 x$ is a best approximation of $x^3$ on $[-1, 1]$ among the real polynomials of degree at most 2. What is the largest error? Look at the points $-1, -\frac12, \frac12, 1$.
