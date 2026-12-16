---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:c1-are-you-ready at the start of the book. After each answer, the brackets name the section that teaches the skill. If you missed a question, read that section, and then do the question again.

1. The Taylor polynomial is $T_3(x) = 1 + x + x^2/2 + x^3/6$, and the remainder is $e^{\xi} x^4/24$ for a $\xi$ between $0$ and $x$. For $0 \le x \le 1/2$, $e^{\xi} \le e^{1/2} < 1.65$ and $x^4 \le 1/16$, so the error is at most $1.65/384 < 0.0043$. (N1, Sections 9.1 and 9.2.)
2. If $a = b$ there is nothing to prove. Otherwise the mean value theorem gives a $\xi$ between $a$ and $b$ with $\sin a - \sin b = \cos \xi \, (a - b)$, and $\lvert \cos \xi \rvert \le 1$. (N1, Section 8.3.)
3. On $[0, 1]$ the cosine decreases from $1$ to $\cos 1 \approx 0.540$, so $g$ maps $[0, 1]$ into $[0.540, 1]$, which lies in $[0, 1]$. Also $\lvert g'(x) \rvert = \sin x \le \sin 1 \approx 0.841$. By the contraction theorem, $g$ has exactly one fixed point $r$ in $[0, 1]$, and $x_n \to r$ for every start in $[0, 1]$, with $\lvert x_n - r \rvert \le (\sin 1)^n \lvert x_0 - r \rvert$. The fixed point is $r \approx 0.739085$. (N1, Section 13.3.)
4. Newton's step is $x_{n+1} = x_n - (x_n^2 - 2)/(2x_n)$. So $x_1 = 1 + 1/2 = 3/2$ and $x_2 = 3/2 - (1/4)/3 = 17/12 \approx 1.416667$. The error of $x_2$ is about $0.00245$, and one more step gives $577/408$, with an error of about $2 \cdot 10^{-6}$. (N1, Section 13.4.)
5. With $h = 1/2$ the rule gives $h(f(0)/2 + f(1/2) + f(1)/2) = \frac12(0 + \frac14 + \frac12) = 3/8$. The integral is $1/3$, so the error is $3/8 - 1/3 = 1/24$. Here $f'' = 2$, and the bound is $1 \cdot \frac14 \cdot 2/12 = 1/24$. The bound is attained, since $f''$ is constant. (N1, Section 13.5.)
6. The function $x - x^2$ is $0$ at the ends and has its largest value $1/4$ at $x = 1/2$, so the maximum is $1/4$. On $[0, 1/2]$, $\sup \lvert x^n \rvert = 2^{-n} \to 0$, so the convergence is uniform. On $[0, 1)$, $\sup x^n = 1$ for every $n$, so it is not. (N1, Section 14.2.)
7. $y_1(t) = 1 + \int_0^t 1 \, ds = 1 + t$, and $y_2(t) = 1 + \int_0^t (1 + s) \, ds = 1 + t + t^2/2$. By the mean value theorem, $\lvert \sin y - \sin z \rvert \le \lvert y - z \rvert$, as in question 2. (N1, Section 17.6.)
8. $y_1 = 1 + 0.25 \cdot (-2) = 0.5$ and $y_2 = 0.5 + 0.25 \cdot (-1) = 0.25$. The exact value is $e^{-1} \approx 0.3679$, so the error is about $0.118$. (N1, Section 17.7.)
9. The column sums of the absolute values are $4$ and $6$, so $\lVert A \rVert_1 = 6$. The row sums are $3$ and $7$, so $\lVert A \rVert_\infty = 7$. (A2, Section 13.1; N2, Section 1.4.)
10. The Jacobian matrix has rows $(2x, 2y)$ and $(y, x)$. At $(2, 1)$ its rows are $(4, 2)$ and $(1, 2)$, and its determinant is $8 - 2 = 6$. (N2, Section 4.4.)
11. Subtract 2 times row 1 from row 2 and 4 times row 1 from row 3. This gives the rows $(2, 1, 1)$, $(0, 1, 1)$ and $(0, 3, 5)$. Then subtract 3 times row 2 from row 3, which gives $(0, 0, 2)$. So $L$ has rows $(1, 0, 0)$, $(2, 1, 0)$ and $(4, 3, 1)$, and $U$ has rows $(2, 1, 1)$, $(0, 1, 1)$ and $(0, 0, 2)$. (A1, Section 3.7.)
12. $l_{11} = \sqrt{4} = 2$, $l_{21} = 2/2 = 1$ and $l_{22} = \sqrt{5 - 1} = 2$. So $L$ has rows $(2, 0)$ and $(1, 2)$. (A1, Section 12.5.)
13. For a symmetric positive definite matrix the singular values are the eigenvalues. The eigenvalues of $B$ are $3$ and $1$, so $\kappa_2(B) = 3$. The eigenvalues of $C$ are $1.999$ and $0.001$, so $\kappa_2(C) = 1999$. A relative change $\varepsilon$ in $\mathbf{b}$ changes the solution by at most $\kappa_2 \varepsilon$ in relative terms, and the bound can be reached. So $C$ can turn a small change into a change about 2000 times larger, and $B$ cannot. (A1, Section 13.4.)
14. The discs have the center $4$ and the radii $1$, $2$ and $1$. The matrix is symmetric, so its eigenvalues are real, and they lie in $[4 - 2, 4 + 2] = [2, 6]$. No eigenvalue is $0$, so the matrix is invertible, and every eigenvalue is positive, so the symmetric matrix is positive definite. The second matrix has the eigenvalues $1/2$ and $-1/2$, so its spectral radius is $1/2$, and its powers tend to the zero matrix. (A2, Sections 13.2 and 13.4.)
15. With $\omega = e^{-2\pi i/4} = -i$, $X_k = \frac12 \sum_{j=0}^{3} (-i)^{jk} x_j$. This gives $X_0 = 2$, $X_1 = \frac12(1 - 2i - 1) = -i$, $X_2 = \frac12(1 - 2 + 1) = 0$ and $X_3 = \frac12(1 + 2i - 1) = i$. Then $\lVert X \rVert^2 = 4 + 1 + 0 + 1 = 6 = 1 + 4 + 1 + 0 = \lVert x \rVert^2$. (A2, Section 8.7.)
