---
title: Are you ready?
---

This test checks the skills that this book uses from N9 Partial Differential Equations, and from N6, N7 and N8 in its closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:n11-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 8 and 9 are needed from Chapter 1 on, and Questions 3, 4 and 6 from Chapter 2 on. Questions 5, 7 and 15 are needed for Chapter 3, Question 10 for Chapter 4, and Questions 11, 12 and 14 for Chapter 5. Question 13 is needed for Chapter 7.

## Measure and $L^p$ spaces

1. Let $B$ be the unit ball of $\mathbb{R}^3$. For which real numbers $a$ is $|x|^{-a}$ in $L^2(B)$, and for which is it in $L^6(B)$?
2. Let $f_k = \sqrt{k}$ on $(0, 1/k)$ and $f_k = 0$ on the rest of $(0, 1)$. Find the limit of $f_k(x)$ for each $x$. Does $f_k$ converge in $L^1(0, 1)$? Does it converge in $L^2(0, 1)$?
3. Let $f \ge 0$ be measurable on $(0, 1)$, and let the set where $f > t$ have measure at most $t^{-3}$ for every $t > 0$. Show that $\int_0^1 f^2 \, dx \le 3$.
4. Let $f = 1_{[-1, 1]}$ on $\mathbb{R}$, and let $Mf(x)$ be the largest mean of $f$ over an interval with center $x$. Find $Mf(x)$ for $|x| > 1$, and the measure of the set where $Mf > 1/4$. Compare it with the bound that the maximal inequality gives, with the constant 3.

## Functional analysis

5. On $\mathbb{R}^2$ let $B(u, v) = u_1v_1 + u_2v_1 - u_1v_2 + u_2v_2$. Is $B$ symmetric? Find the largest $\alpha$ with $B(u, u) \ge \alpha|u|^2$ for all $u$. Which theorem says that for each $\ell \in \mathbb{R}^2$ there is exactly one $u$ with $B(u, v) = \ell \cdot v$ for all $v$, and which bound does it give for $|u|$?
6. Let $e_1, e_2, \ldots$ be an orthonormal sequence in a Hilbert space $H$, and let $T$ be a compact operator on $H$. Why does $e_k$ converge weakly to 0? What follows for $Te_k$? Why is the identity of $H$ not compact?
7. On $\ell^2$ let $T(a_1, a_2, a_3, \ldots) = (a_1, a_2/2, a_3/3, \ldots)$. For which $f \in \ell^2$ has $u - Tu = f$ a solution, and how many solutions are there? What does the Fredholm alternative say for a compact operator $T$ when $u - Tu = 0$ has only the solution 0?
8. Find the first and the second derivative of $|x|$ on $\mathbb{R}$ as a distribution. Is each of them a function?

## Fourier analysis

9. Use the transform $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi}\,dx$. The transform of $e^{-|x|}$ on $\mathbb{R}$ is $2/(1 + 4\pi^2\xi^2)$. For which $s$ is $e^{-|x|}$ in the space $H^s(\mathbb{R})$ of N8?
10. Let $u$ be a Schwartz function on $\mathbb{R}^2$. Show that $\lVert \partial_1\partial_2 u \rVert_{L^2} \le \frac{1}{2}\lVert \Delta u \rVert_{L^2}$.

## Partial differential equations

11. Let $u$ be harmonic in the unit disc of $\mathbb{R}^2$, continuous on the closed disc, and equal to $\cos^2\theta$ at the point of the unit circle with the angle $\theta$. Find $u(0)$. What is the largest value of $u$ on the closed disc? Can $u$ take this value inside the disc?
12. Find a constant $k$ so that $u = k(1 - |x|^2)$ solves $-\Delta u = 1$ in the unit ball of $\mathbb{R}^n$. Why is there no other solution that is continuous on the closed ball and 0 on the sphere?
13. Let $\Phi(x) = 1/(4\pi|x|)$ on $\mathbb{R}^3$ without 0. Compute the integral of $\nabla\Phi \cdot \nu$ over the sphere of radius $r$ with the outward unit normal $\nu$. What does the answer say about $-\Delta\Phi$ on $\mathbb{R}^3$?
14. Find the smallest eigenvalue $\lambda_1$ of $-\Delta$ on the square $(0, \pi)^2$ with the value 0 on the boundary. What is it for the square $(0, 2\pi)^2$? Which inequality between $\int |\nabla u|^2$ and $\int u^2$ does it give for test functions $u$ on the first square?
15. Let $U$ be bounded and open, let $f \in L^2(U)$, and let $u$ in the energy space $V(U)$ satisfy $\int_U \nabla u \cdot \nabla v \, dx = \int_U fv \, dx$ for every $v \in V(U)$. Show that there is no second such $u$, and that $\lVert \nabla u \rVert_{L^2} \le \lambda_1^{-1/2}\lVert f \rVert_{L^2}$, where $\lambda_1$ is the smallest eigenvalue of $-\Delta$ on $U$.
