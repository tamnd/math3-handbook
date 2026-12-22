---
title: Are you ready?
---

This test checks the skills that this book uses from N4 Ordinary Differential Equations and N8 Fourier Analysis, and from N2, N5, N6 and N7 in their closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 45 minutes. The answers are at the back of the book, in @sec:n9-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2 and 8 are needed from Chapter 1 on, and Question 4 from Chapter 2 on. Questions 3, 7 and 11 are needed for Chapter 3, and Question 6 for Chapter 4. Questions 9, 10 and 14 are needed for Chapter 5, Questions 5 and 13 for Chapter 7, Question 12 for Chapter 8, and Question 15 for Chapter 11.

## Several variables

1. Let $B$ be the unit ball of $\mathbb{R}^3$, with the outward unit normal $\nu$ on its boundary, and let $F(x) = x$. Compute $\int_B \operatorname{div} F \, dx$ and $\int_{\partial B} F \cdot \nu \, dS$. Which theorem says that they are equal?
2. Compute the Laplacian of $x^2 + y^2 - 2z^2$ on $\mathbb{R}^3$. Then compute the Laplacian of $1/|x|$ at a point $x \neq 0$ of $\mathbb{R}^3$. Write $r = |x|$ and use $\Delta w(r) = w''(r) + \frac{2}{r}w'(r)$.
3. Compute $\int_B |x|^2 \, dx$ over the unit ball $B$ of $\mathbb{R}^3$ in spherical coordinates. What is the mean of $|x|^2$ over $B$?

## Ordinary differential equations

4. Solve $x' = x^2$ with $x(0) = a > 0$. On which interval that contains 0 does the solution exist? What does the answer say about the flow of the field $x^2$ on $\mathbb{R}$?
5. Find all numbers $\lambda$ for which $-y'' = \lambda y$ with $y(0) = y(1) = 0$ has a solution that is not 0, and find these solutions. Why is no $\lambda \le 0$ among them?
6. The Green's function of $-y'' = f$ with $y(0) = y(1) = 0$ is $G(x, s) = x(1 - s)$ for $x \le s$ and $s(1 - x)$ for $s \le x$. Compute $y(x) = \int_0^1 G(x, s) \, ds$ and check that $-y'' = 1$.

## Complex analysis

7. The function $u(x, y) = e^x \cos y$ is the real part of a holomorphic function. Which one? Find the mean of $u$ over the circle of radius 3 with center 0.
8. Let $f$ be holomorphic in the disc $|z| < 2$ with $|f| \le 1$ there. Give a bound for $|f^{(k)}(0)|$ that holds for every such $f$.

## Measure and Hilbert spaces

9. Compute $\int_{\mathbb{R}^n} e^{-|x|^2/(4t)} \, dx$ for $t > 0$.
10. Let $g$ be bounded and measurable on $\mathbb{R}$, and let $F(t) = \int_{\mathbb{R}} e^{-tx^2} g(x) \, dx$ for $t > 0$. Show that $F'(t) = -\int_{\mathbb{R}} x^2 e^{-tx^2} g(x) \, dx$. Which bound do you need near a given $t_0 > 0$?
11. Let $\eta$ be a smooth function on $\mathbb{R}$ that is at least 0, vanishes outside $(-1, 1)$ and has integral 1. Let $\eta_\varepsilon(x) = \varepsilon^{-1}\eta(x/\varepsilon)$ with $0 < \varepsilon < 1$, and let $g = 1_{[-1, 1]}$. Where is $\eta_\varepsilon * g$ equal to 1, and where is it equal to 0?
12. Let $\ell(f) = \int_0^1 x f(x) \, dx$ on the real Hilbert space $L^2[0, 1]$. Find the function $w$ with $\ell(f) = \langle f, w \rangle$ for every $f$, and find $\|\ell\|$.
13. Let $e_1, e_2, \ldots$ be a complete orthonormal system of a Hilbert space, and let $T(\sum a_k e_k) = \sum k^{-2} a_k e_k$. Why is $T$ compact? Find the largest value of $\langle Tv, v \rangle$ over the unit vectors $v$ that are orthogonal to $e_1$.

## Fourier analysis

14. Find a solution $u(\theta, t)$ of $u_t = u_{\theta\theta}$ on the circle with $u(\theta, 0) = \cos\theta + \cos 3\theta$. Which of its two terms is larger at $\theta = 0$ and $t = 1$, and by which factor?
15. Use the Fourier transform of N8, $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi}\,dx$. Let $f$ be a Schwartz function on $\mathbb{R}$. The equation $u - u'' = f$ has a Schwartz solution $u$. Find $\hat{u}$ in terms of $\hat{f}$. Why is there no zero in the denominator, and what goes wrong for $u + u'' = f$?
