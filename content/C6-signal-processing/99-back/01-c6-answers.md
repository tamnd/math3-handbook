---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:c6-are-you-ready at the start of the book. After each answer, the brackets name the section that teaches the skill, and the label of its main result. If you missed a question, read that section, and then do the question again.

1. For $\xi \ne 0$ we get $\hat f(\xi) = \int_{-1/2}^{1/2} e^{-2\pi i x \xi}\, dx = \dfrac{e^{\pi i \xi} - e^{-\pi i \xi}}{2\pi i \xi} = \dfrac{\sin \pi\xi}{\pi\xi}$, and $\hat f(0) = 1$. This is $\operatorname{sinc}(\xi)$. (N8, Section 5.1, @ex:ftr-four.)
2. Yes. The sampling theorem says it, with $W = 2$, since $[-1, 1] = [-\frac W2, \frac W2]$ and the points are $n/W$. It also gives $f(x) = \sum_n f(\frac n2) \operatorname{sinc}(2x - n)$. (N8, Section 7.6, @thm:psum-sampling.)
3. Only the term $n = 0$ is not $0$, and it is $1$ for each $k$. So $(A_0, A_1, A_2, A_3) = (1, 1, 1, 1)$. An impulse holds all frequencies equally. (N8, Section 9.6, @thm:fagr-fft.)
4. The transform keeps inner products in $L^2(\mathbb{R})$. So the integral is $\int \overline{f(x)}\, g(x)\, dx$, the length of $[0, \frac12]$, which is $\frac12$. (N8, Section 6.3, @thm:plch-plancherel.)
5. The singular values are $4$, $1$ and $\frac12$. The condition number is the largest divided by the smallest, $4 / \frac12 = 8$. (A1, Section 13.4, @def:condition-number, and C3, Section 1.4, @thm:cond-perturbation.)
6. The normal equations are $3a + 3b = 7$ and $3a + 5b = 10$. So $b = \frac32$ and $a = \frac56$, and the line is $y = \frac56 + \frac32 t$. The residuals are $\frac16$, $-\frac13$ and $\frac16$, and their sum is $0$. (A1, Section 11.2, @def:normal-equations, and C3, Section 4.6, @alg:qrl-lsq.)
7. After at most $3$ steps, one for each distinct eigenvalue. In floating point the method can need a few more. (C1, Section 8.6, @cor:itm-cg-distinct, and C3, Section 12.3.)
8. The variance of the sum is $100 \cdot 4 = 400$. The mean is the sum divided by $100$, so its variance is $400/100^2 = 0.04$, and its standard deviation is $0.2$. (P1, Section 7.5, @thm:variance-of-sum.)
9. The standard deviation is $3$, and $(X - 10)/3$ has the standard normal law. So $\mathbb{P}(X > 16) = 1 - \Phi(2) = 0.0228$. (P1, Section 6.3, @thm:normal-affine.)
10. The probability is at most $20 \cdot 0.002 = 0.04$, by the union bound. The events need not be independent. (P1, Section 1.4, @thm:union-bound.)
11. The subgradients of $|x|$ at $0$ are the numbers in $[-1, 1]$. Those of $|x| + \frac x2$ at $0$ are the numbers in $[-\frac12, \frac32]$. This interval holds $0$, so $x = 0$ is a minimizer. (C4, Section 2.5, @def:cvxf-subgradient, @prop:cvxf-optimality-subgradient.)
12. With a surplus variable $s \ge 0$ the constraint becomes $x_1 + x_2 - s = 3$. So the dual is: maximize $3u$ subject to $u \le 1$, $u \le 2$ and $-u \le 0$. Its optimal value is $3$ at $u = 1$. The first problem has the value $3$ at $(3, 0)$, so the two values are equal. (C4, Section 5.6, @def:lpsx-dual, @thm:lpsx-duality.)
13. This is soft thresholding at $1$. So the answer is $3 - 1 = 2$, and with $0.5$ in place of $3$ it is $0$, since $0.5 \le 1$. (C4, Section 10.2, @def:prox-soft-thresholding, @prop:prox-soft-thresholding.)
14. Since $\dfrac{1}{z^2 - 1} = \dfrac{1}{(z - 1)(z + 1)}$, the residue at $1$ is $\frac{1}{1 + 1} = \frac12$. The pole at $-1$ lies outside the circle. So the integral is $2\pi i \cdot \frac12 = \pi i$. (N5, Sections 6.1 and 6.2, @prop:res-simple-pole, @thm:res-residue-theorem.)
15. The second row gives $x_2 = -x_3$, and the first gives $x_1 = -2x_2 = 2x_3$. So the null space is the line spanned by $(2, -1, 1)$. (A1, Section 4.5, @def:null-space.)
