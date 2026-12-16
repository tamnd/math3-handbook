---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:n4-are-you-ready at the start of the book. After each answer, the brackets name the section of N1, N2, N3, A1 or A2 that teaches the skill. If you missed a question, read that section, and then do the question again.

1. Separate the variables: $y^{-2} \, dy = t \, dt$, so $-1/y = t^2/2 + C$. At $t = 0$ this gives $C = -1$, and then $y = \frac{2}{2 - t^2}$. The solution exists on $(-\sqrt{2}, \sqrt{2})$, and $y \to \infty$ at both ends. (N1, Section 17.3.)
2. Multiply by $e^{2t}$: $(e^{2t} y)' = e^{3t}$. Integrate from 0 to $t$ to get $e^{2t} y = \frac{1}{3}(e^{3t} - 1)$, so $y = \frac{1}{3}(e^{t} - e^{-2t})$. (N1, Section 17.4.)
3. By the mean value theorem, $\sin y - \sin z = \cos c \, (y - z)$ for a $c$ between $y$ and $z$, and $|\cos c| \le 1$. The function $g(y) = y^2$ is not Lipschitz on $\mathbb{R}$, since $\frac{g(y) - g(z)}{y - z} = y + z$ is not bounded. On $[-R, R]$ we have $|y + z| \le 2R$, so $g$ is Lipschitz with constant $2R$. (N1, Section 17.6, and N3, Section 5.5.)
4. Here $A^2 = -I$, so the series of $e^{tA}$ splits into the even and the odd powers: $e^{tA} = \cos t \, I + \sin t \, A = \begin{pmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{pmatrix}$. (A1, Section 9.5.)
5. The characteristic polynomial is $(\lambda - 1)^2 - 4$, so the eigenvalues are $3$ and $-1$, with eigenvectors $(1, 1)$ and $(1, -1)$. Write $(1, 0) = \frac{1}{2}(1, 1) + \frac{1}{2}(1, -1)$. Then $x(t) = \frac{1}{2} e^{3t} (1, 1) + \frac{1}{2} e^{-t} (1, -1)$. (A1, Sections 8.4 and 9.4.)
6. Write $J = 2I + N$ with $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. The matrices $2I$ and $N$ commute and $N^2 = 0$, so $e^{tJ} = e^{2t}(I + tN) = e^{2t} \begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$. (A2, Section 6.7.)
7. Yes. The matrix is symmetric with eigenvalues $3$ and $1$, both positive. Also, $2x^2 + 2xy + 2y^2 = x^2 + y^2 + (x + y)^2 > 0$ for $(x, y) \ne (0, 0)$. (A1, Section 12.4.)
8. The Jacobian matrix is $Df(x, y) = \begin{pmatrix} 1 - y & -x \\ y & -1 + x \end{pmatrix}$. At $(0, 0)$ it is $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, and at $(1, 1)$ it is $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. (N2, Section 4.4.)
9. The gradient is $(3x^2 - 3, \, 2y)$, which is zero at $(1, 0)$ and $(-1, 0)$. The Hessian matrix is $\begin{pmatrix} 6x & 0 \\ 0 & 2 \end{pmatrix}$. At $(1, 0)$ it is positive definite, so $(1, 0)$ is a local minimum. At $(-1, 0)$ it has eigenvalues $-6$ and $2$, so $(-1, 0)$ is a saddle point. (N2, Sections 7.3 and 7.4.)
10. Yes. The function $\phi(x, y) = x^2 y + y^3$ has $\nabla \phi = (2xy, \, x^2 + 3y^2) = F$. (N2, Section 12.5.)
11. The curve goes around the unit circle twice in the positive direction, so its winding number about the origin is 2. (N2, Section 12.6.)
12. By the mean value theorem, $|g(x) - g(y)| \le \frac{1}{2} |x - y|$, since $|g'(x)| = \frac{1}{2} |\sin x| \le \frac{1}{2}$. So $g$ is a contraction with constant $\frac{1}{2}$, and $\mathbb{R}$ is complete. The equation $2x = \cos x$ says $x = g(x)$, so it has exactly one real solution, and the iteration $x_{n+1} = g(x_n)$ converges to it from every start. (N3, Section 8.1.)
13. For $|x| \le R$ the terms satisfy $\left|\frac{x^n}{n!}\right| \le \frac{R^n}{n!}$. The series $\sum \frac{R^n}{n!}$ converges by the ratio test, so the Weierstrass M-test gives uniform convergence on $[-R, R]$. (N1, Section 14.5.)
14. The ratio of the term with index $n + 1$ to the term with index $n$ has absolute value $\frac{x^2}{4(n + 1)^2}$, which tends to 0 for every $x$. So the radius of convergence is infinite. From $\Gamma(s + 1) = s \, \Gamma(s)$ we get $\Gamma(5/2) = \frac{3}{2} \cdot \frac{1}{2} \cdot \Gamma(1/2) = \frac{3\sqrt{\pi}}{4}$. (N1, Sections 15.1 and 12.7.)
15. Use $\sin(mt) \sin(nt) = \frac{1}{2}\bigl(\cos((m - n)t) - \cos((m + n)t)\bigr)$. For $m \ne n$, both cosines integrate to sines that vanish at $0$ and at $\pi$, so the integral is $0$. For $m = n$, the first term is $\frac{1}{2}$, and the integral is $\frac{\pi}{2}$. (N1, Section 12.3.)
