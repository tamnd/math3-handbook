---
title: Are you ready?
---

This test checks the skills that this book uses from N8 Fourier Analysis, and from N3, N6 and N7 in its closure. It has 15 questions. Do them with a pencil and no computer. Most people need about 60 minutes. The answers are at the back of the book, in @sec:n13-answers, and each answer names the section that teaches the skill.

If you get 12 or more right, start with Chapter 1. If you miss a question, read the section that its answer names before you reach the chapter of this book that needs it. Questions 1, 2, 3 and 5 are needed from Chapter 1 on, and Questions 4, 6 and 7 from Chapter 2 on. Questions 8, 10, 12 and 14 are needed for Chapter 3, Question 13 for Chapter 4, and Question 11 for Chapter 5. Question 9 is needed for Chapter 7, and Question 15 for Chapter 10.

## Measure and $L^p$ spaces

1. Let $a > 0$ and $f(x) = |x|^{-a}$ on $\mathbb{R}^3$. For which $p \ge 1$ is $f$ in $L^p$ of the unit ball, and for which is it in $L^p$ of the complement of the unit ball? Find the measure of the set where $f > t$ for $t > 0$.
2. Let $f$ be measurable on $\mathbb{R}$ with $0 \le f \le 1$, and let the set where $f > t$ have measure at most $A/t$ for every $t > 0$. Show that $\int f^2 \, dx \le 2A$.
3. Let $f \in L^1(\mathbb{R}^n)$ and $\alpha > 0$, and let $B_1, \ldots, B_N$ be balls such that the mean of $|f|$ over each of them is larger than $\alpha$. Show that the union of the balls has measure at most $\frac{3^n}{\alpha}\int |f| \, dx$. Why can you not add the measures of all the balls?
4. Let $1 < p < \infty$ and $g \in L^p(\mathbb{R})$, and let $h(x) = \int_{x-1}^x g(y) \, dy$. Show that $|h(x)| \le \lVert g \rVert_{L^p}$ for each $x$, and that $\lVert h \rVert_{L^p} \le \lVert g \rVert_{L^p}$.
5. Let $f \in L^1(\mathbb{R})$ and $A_k f(x) = k\int_x^{x + 1/k} f(y) \, dy$. What is the limit of $A_k f(x)$ for almost every $x$? Does $A_k f$ converge in $L^1(\mathbb{R})$? Say why.

## Functional analysis

6. Let $1 < p < \infty$, and let $g$ be a function on $\mathbb{R}^n$ that is integrable on each ball. Let $\left|\int fg \, dx\right| \le A\lVert f \rVert_{L^p}$ for each bounded measurable $f$ that is 0 outside a ball. What follows for $g$? Which theorem says that each bounded functional on $L^p$ comes from such a function?
7. A linear map $T$ is defined on the continuous functions with compact support, and $\lVert Tf \rVert_{L^2} \le 3\lVert f \rVert_{L^2}$ for each of them. Show that $T$ has exactly one continuous extension to $L^2(\mathbb{R}^n)$. If $Tf_k \to Tf$ in $L^2$, does $Tf_k(x)$ converge for almost every $x$?
8. Let $S_1, S_2, \ldots$ be bounded linear operators on a Banach space $X$. If $S_N f$ converges for every $f \in X$, what do you know of the norms $\lVert S_N \rVert$? Now let these norms be at most $C$, and let $S_N f \to f$ for all $f$ in a dense subset. Show that $S_N f \to f$ for every $f \in X$.
9. Let $f_k$ be a sequence with $\lVert f_k \rVert \le 1$ in $L^p(0, 1)$. What can you say of a subsequence if $1 < p < \infty$? Show with $f_k = k\,1_{(0, 1/k)}$ that this is false for $p = 1$.

## Fourier analysis

10. Use the transform $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi} \, dx$. Find $\hat{f}$ for the indicator function $f$ of $[-\frac{1}{2}, \frac{1}{2}]$. Find $\int |\hat{f}|^2 \, d\xi$ with no integration. Why is $\hat{f}$ not integrable?
11. Let $f$ be a Schwartz function on $\mathbb{R}^n$ and $g(x) = f(2^j x)$. Express $\hat{g}$ by $\hat{f}$. If $\hat{f}(\xi) = 0$ for $|\xi| > 1$, where can $\hat{g}$ be different from 0? What is $\lVert g \rVert_{L^p}/\lVert f \rVert_{L^p}$?
12. The Hilbert transform $H$ on $L^2(\mathbb{R})$ has the multiplier $-i\operatorname{sign}\xi$. Show that $\lVert Hf \rVert_{L^2} = \lVert f \rVert_{L^2}$ and $H(Hf) = -f$. The function $f(x) = 1/(1 + x^2)$ has the transform $\pi e^{-2\pi|\xi|}$. Find $Hf$.
13. For a Schwartz function $u$ on $\mathbb{R}^2$ write $\partial_1\partial_2 u$ as a multiplier operator $T_m$ applied to $\Delta u$. Find $m$ and the norm of $T_m$ on $L^2(\mathbb{R}^2)$.
14. Find the Fourier transform of $\cos 2\pi x$ as a tempered distribution on $\mathbb{R}$. Why is there no transform of this function in the sense of $L^1$ or $L^2$?
15. Let $f$ be a Schwartz function on $\mathbb{R}^n$, and let $u$ solve $\partial_t u = i\Delta u$ with $u(x, 0) = f(x)$. Find $\hat{u}(\xi, t)$. Why does $\lVert u(\cdot, t) \rVert_{L^2}$ not depend on $t$? What does the bound $|u(x, t)| \le (4\pi|t|)^{-n/2}\lVert f \rVert_{L^1}$ say about a wave that starts in a small set?
