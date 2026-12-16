---
title: Solutions
---

## Check yourself

::: answer chk:lsys-systems
1. With $x_1 = y$ and $x_2 = y'$: $x_1' = x_2$ and $x_2' = x_1 - tx_2 + \sin t$. The system is linear, with the matrix $\begin{bmatrix} 0 & 1 \\ 1 & -t \end{bmatrix}$ and the forcing term $(0, \sin t)$. The matrix depends on $t$, so the coefficients are not constant.
2. The equation is $y''' = 2y'' - y$, so $a_2 = -2$, $a_1 = 0$, $a_0 = 1$ and $C = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -1 & 0 & 2 \end{bmatrix}$.
3. The masses move against each other when $u = x_1 + x_2 = 0$ for all $t$, that is when $x_2(0) = -x_1(0)$ and $x_2'(0) = -x_1'(0)$.
:::

::: answer chk:lsys-exponential
1. Here $A^2 = 0$, so $e^{tA} = I + tA = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$. Its derivative is $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} = A$, and $Ae^{tA} = A + tA^2 = A$.
2. By @eq:lsys-group and @eq:lsys-exp-bound, $\lVert \mathbf{x}_0 \rVert = \lVert e^{-tA}e^{tA}\mathbf{x}_0 \rVert \le e^{|t|\lVert A \rVert}\lVert e^{tA}\mathbf{x}_0 \rVert$. So a solution with $\mathbf{x}_0 \ne \mathbf{0}$ is never $\mathbf{0}$. This also follows from uniqueness, since $\mathbf{0}$ is a solution.
3. $\det e^{tA} = e^{t \operatorname{tr} A} = 1$.
:::

::: answer chk:lsys-computing
1. Here $\tau = 0$ and $q = -1$, so $w = 1$, $c = \cos t$, $s = \sin t$, and $e^{tA} = (\cos t)I + (\sin t)A = \begin{bmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{bmatrix}$.
2. $P_1 = A - \lambda_1 I = 0$ exactly when $A = \lambda_1 I$. Then all $P_k$ with $k \ge 1$ are $0$, and the formula gives $e^{tA} = r_1(t)I = e^{\lambda_1 t}I$.
3. The Jordan form is one block of size $3$ with $\lambda = -1$, so by @eq:lsys-jordan-exp the entries are combinations of $e^{-t}$, $te^{-t}$ and $t^2e^{-t}$.
:::

::: answer chk:lsys-planar
1. The first matrix has $T = 5$ and $D = -2 < 0$: a saddle. The second has $T = -2$ and $D = 5 > T^2/4 = 1$: a stable focus with the eigenvalues $-1 \pm 2i$, turning clockwise since $a_{21} = -2 < 0$.
2. The matrix $\begin{bmatrix} 0 & 1 \\ -1 & -c \end{bmatrix}$ has $T = -c$ and $D = 1$. It is a center for $c = 0$, a stable focus for $0 < c < 2$, a degenerate node for $c = 2$ and a stable node for $c > 2$.
3. Along the eigenline of the eigenvalue $2$, the unstable direction.
:::

::: answer chk:lsys-forced
1. With $A = -1$, $b = 1$, $t_0 = 0$ and $x_0 = 0$: $x(t) = \int_0^t e^{-(t - s)} \, ds = 1 - e^{-t}$. This is the solution that the formula for linear equations of Chapter 1 gives.
2. The equilibrium $-A^{-1}\mathbf{b}$, by @eq:lsys-step.
3. If $i\omega$ is an eigenvalue, $i\omega I - A$ is not invertible and the equation for $\mathbf{p}$ has no solution for some $\mathbf{c}$. Example: $y'' + y = \cos t$, the system with $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ and $\omega = 1$. Its solutions are $\frac12 t\sin t$ plus periodic functions, by @ex:lsys-undetermined, and none of them is periodic.
:::

::: answer chk:lsys-order-n
1. The roots of $\lambda^3 = 1$ are $1$ and $-\frac12 \pm \frac{\sqrt 3}{2}i$, so a basis is $e^t$, $e^{-t/2}\cos\frac{\sqrt 3}{2}t$ and $e^{-t/2}\sin\frac{\sqrt 3}{2}t$.
2. The number $1$ is a double root of $(x - 1)^2$, so $y = t^2(a + bt)e^t$. Then $D^2(at^2 + bt^3) = 2a + 6bt = t$ gives $y = \frac16 t^3 e^t$.
3. Here $\omega_0 = 2$, and @prop:lsys-resonance gives a peak exactly when $0 < c < 2\sqrt 2$.
:::

::: answer chk:lsys-laplace
1. By the shift rule, $\dfrac{s + 1}{(s + 1)^2 + 4}$.
2. $sY + Y = 1/s$, so $Y = \dfrac{1}{s(s + 1)} = \dfrac1s - \dfrac{1}{s + 1}$ and $y = 1 - e^{-t}$.
3. $H(s) = \dfrac{1}{s^2 + 4}$, and $h(t) = \frac12 \sin 2t$.
:::

## Exercises

::: solution exr:lsys-third-order
With $\mathbf{x} = (y, y', y'')$, $C = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -1 & 0 & 0 \end{bmatrix}$, with the characteristic polynomial $\lambda^3 + 1$. The eigenvalues are $-1$ and $\frac12 \pm \frac{\sqrt 3}{2}i$. By @thm:lsys-order-n-basis a real basis is $e^{-t}$, $e^{t/2}\cos\frac{\sqrt 3}{2}t$ and $e^{t/2}\sin\frac{\sqrt 3}{2}t$.
:::

::: solution exr:lsys-exp-simple
For the diagonal matrix, $e^{tA} = \operatorname{diag}(e^{2t}, e^{-t}, 1)$ and $\mathbf{x}(t) = (e^{2t}, e^{-t}, 1)$.

For the second matrix $N$, $N^2$ has a single $1$ in the corner $(1, 3)$ and $N^3 = 0$. So
$$ e^{tN} = I + tN + \frac{t^2}{2}N^2 = \begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}, \qquad \mathbf{x}(t) = \Big(1 + t + \frac{t^2}{2}, \ 1 + t, \ 1\Big) . $$
:::

::: solution exr:lsys-classify-five
1. $T = 4$, $D = 3 < T^2/4 = 4$: an unstable node, with the eigenvalues $1$ and $3$. It is not stable.
2. $T = 0$, $D = 9$: a center, eigenvalues $\pm 3i$, counterclockwise since $a_{21} = 3 > 0$. It is stable, but the solutions do not tend to $\mathbf{0}$: they run on ellipses.
3. $T = -2$, $D = 2 > 1$: a stable focus, eigenvalues $-1 \pm i$, counterclockwise since $a_{21} = 1$. All solutions tend to $\mathbf{0}$.
4. $T = 2$, $D = -3$: a saddle, eigenvalues $3$ and $-1$. It is not stable.
5. $T = -4$, $D = 4 = T^2/4$: the double eigenvalue $-2$, and $A \ne -2I$, so a stable degenerate node. All solutions tend to $\mathbf{0}$.
:::

::: solution exr:lsys-order-n-solve
The roots of $\lambda^2 - 3\lambda + 2$ are $1$ and $2$, so $y = c_1 e^t + c_2 e^{2t}$. The conditions $c_1 + c_2 = 1$ and $c_1 + 2c_2 = 0$ give $y = 2e^t - e^{2t}$.

The roots of $\lambda^2 + 4$ are $\pm 2i$, so $y = c_1 \cos 2t + c_2 \sin 2t$. Then $c_1 = 0$ and $2c_2 = 2$, and $y = \sin 2t$.
:::

::: solution exr:lsys-putzer-compute
Here $P_0 = I$, $P_1 = A - I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ and $P_2 = (A - I)P_1 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. The functions are $r_1 = e^t$; $r_2' = r_2 + e^t$ with $r_2(0) = 0$, so $r_2 = te^t$; and $r_3' = 2r_3 + te^t$ with $r_3(0) = 0$. Try $r_3 = (a + bt)e^t + ce^{2t}$: the coefficients of $te^t$ and $e^t$ give $b = 2b + 1$ and $a + b = 2a$, so $a = b = -1$, and $r_3(0) = 0$ gives $c = 1$. So $r_3 = e^{2t} - (1 + t)e^t$, and
$$ e^{tA} = e^t I + te^t P_1 + \big(e^{2t} - (1 + t)e^t\big)P_2 = \begin{bmatrix} e^t & te^t & 0 \\ 0 & e^t & 0 \\ 0 & 0 & e^{2t} \end{bmatrix} . $$
The matrix is block diagonal with the Jordan block $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and the block $[2]$, whose exponentials are $e^t\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$ and $e^{2t}$, in agreement.
:::

::: solution exr:lsys-real-form
$T = 2$ and $D = -3 + 8 = 5$, so $\lambda = 1 \pm \sqrt{1 - 5} = 1 \pm 2i$. For $\lambda = 1 + 2i$, the first row of $A - \lambda I$ is $(2 - 2i, -2)$, so $\mathbf{v} = (1, 1 - i)$, with $\mathbf{u} = (1, 1)$ and $\mathbf{w} = (0, -1)$. Check: $A\mathbf{u} = (1, 3) = \mathbf{u} - 2\mathbf{w}$ and $A\mathbf{w} = (2, 1) = 2\mathbf{u} + \mathbf{w}$, as @prop:lsys-real-pair says with $a = 1$, $b = 2$. With $P = \begin{bmatrix} 1 & 0 \\ 1 & -1 \end{bmatrix} = P^{-1}$, $c = \cos 2t$ and $s = \sin 2t$,
$$ e^{tA} = Pe^{tM}P^{-1} = e^t\begin{bmatrix} c + s & -s \\ 2s & c - s \end{bmatrix} . $$
@alg:lsys-expm2 gives $\tau = 1$, $q = -4$, $w = 2$ and $e^{tA} = e^t\big(cI + \frac{s}{2}(A - I)\big)$ with $A - I = \begin{bmatrix} 2 & -2 \\ 4 & -2 \end{bmatrix}$: the same matrix.
:::

::: solution exr:lsys-steady
By @ex:lsys-forced-spring with $\omega_0 = 1$ and $c = 1$, the steady state is $a(\omega)\cos(\omega t - \varphi(\omega))$ with
$$ a(\omega) = \frac{1}{\sqrt{(1 - \omega^2)^2 + \omega^2}}, \qquad \varphi(\omega) = \arg(1 - \omega^2 + i\omega) \in (0, \pi) . $$
By @prop:lsys-resonance, since $c^2 = 1 < 2$, the amplitude is largest at $\omega_r = 1/\sqrt 2 \approx 0.707$, where $a = 1/\sqrt{3/4} = 2/\sqrt 3 \approx 1.155$. At $\omega = 1$, $1 - \omega^2 + i\omega = i$, so $\varphi = \pi/2$, $a = 1$, and the steady state is $\cos(t - \pi/2) = \sin t$: it lags a quarter period behind the force.
:::

::: solution exr:lsys-laplace-tsin
Let $|f(t)| \le Me^{\alpha t}$ and $s > \alpha$. For $|h| < (s - \alpha)/2$,
$$ \frac{F(s + h) - F(s)}{h} + \int_0^\infty te^{-st}f(t) \, dt = \int_0^\infty e^{-st}f(t)\Big(\frac{e^{-ht} - 1}{h} + t\Big) dt . $$
By Taylor's formula, $|e^{-ht} - 1 + ht| \le \frac12 h^2t^2e^{|h|t}$, so the right side is at most $\frac{|h|}{2}\int_0^\infty Mt^2e^{-(s - \alpha - |h|)t} \, dt = \frac{|h|M}{(s - \alpha - |h|)^3}$, which tends to $0$. So $F'(s) = -\mathcal{L}\{tf\}(s)$. Then
$$ \mathcal{L}\{t\sin t\} = -\frac{d}{ds}\frac{1}{s^2 + 1} = \frac{2s}{(s^2 + 1)^2}, \qquad \mathcal{L}\{t\cos t\} = -\frac{d}{ds}\frac{s}{s^2 + 1} = \frac{s^2 - 1}{(s^2 + 1)^2} . $$
:::

::: solution exr:lsys-undetermined-solve
For $y'' + 2y' + y = e^{-t}$, the number $-1$ is a double root of $(x + 1)^2$. Try $y = at^2e^{-t}$: $p(x - 1) = x^2$, and $D^2(at^2) = 2a = 1$. The general solution is $y = \big(\frac12 t^2 + c_1 + c_2 t\big)e^{-t}$.

For $y'' + y = t^2$, the number $0$ is not a root. Try $y = at^2 + bt + c$: $2a + at^2 + bt + c = t^2$ gives $a = 1$, $b = 0$, $c = -2$. The general solution is $y = t^2 - 2 + c_1 \cos t + c_2 \sin t$.
:::

::: solution exr:lsys-laplace-resonance
The transform gives $(s^2 + 1)Y = \frac{1}{s^2 + 1}$, so $Y = \frac{1}{(s^2 + 1)^2}$. By @exr:lsys-laplace-tsin and the table,
$$ \mathcal{L}\{\sin t\} - \mathcal{L}\{t\cos t\} = \frac{s^2 + 1}{(s^2 + 1)^2} - \frac{s^2 - 1}{(s^2 + 1)^2} = \frac{2}{(s^2 + 1)^2} . $$
So $y = \frac12(\sin t - t\cos t)$. Check: $y' = \frac12 t\sin t$, $y'' = \frac12(\sin t + t\cos t)$, and $y'' + y = \sin t$, with $y(0) = y'(0) = 0$. The term $-\frac12 t\cos t$ grows: the force acts at the natural frequency.
:::

::: solution exr:lsys-picard-series
By induction on $k$: if $\mathbf{x}_k(t) = \sum_{j=0}^{k}\frac{t^jA^j}{j!}\mathbf{x}_0$, then
$$ \mathbf{x}_{k+1}(t) = \mathbf{x}_0 + \int_0^t \sum_{j=0}^{k}\frac{s^jA^{j+1}}{j!}\mathbf{x}_0 \, ds = \mathbf{x}_0 + \sum_{j=0}^{k}\frac{t^{j+1}A^{j+1}}{(j+1)!}\mathbf{x}_0 , $$
which is the next partial sum. For $|t| \le T$ the terms are bounded by $\frac{(T\lVert A \rVert)^j}{j!}\lVert \mathbf{x}_0 \rVert$, whose sum converges, so by the Weierstrass test the partial sums converge uniformly on $[-T, T]$, to $e^{tA}\mathbf{x}_0$. A uniform limit can be taken inside the integral, so the limit $\mathbf{x}$ satisfies $\mathbf{x}(t) = \mathbf{x}_0 + \int_0^t A\mathbf{x}(s) \, ds$. The integrand is continuous, so by the fundamental theorem of calculus $\mathbf{x}' = A\mathbf{x}$, with $\mathbf{x}(0) = \mathbf{x}_0$. This proves existence without @prop:lsys-exp-derivative.
:::

::: solution exr:lsys-node-proof
In the coordinates $\mathbf{x} = y_1\mathbf{v}_1 + y_2\mathbf{v}_2$ the solution is $c_1e^{\lambda_1 t}\mathbf{v}_1 + c_2e^{\lambda_2 t}\mathbf{v}_2$. If $c_2 = 0$, the orbit is a half of the line of $\mathbf{v}_1$ or the point $\mathbf{0}$. Let $c_2 \ne 0$. As $t \to \infty$, $e^{-\lambda_2 t}\mathbf{x}(t) = c_1e^{(\lambda_1 - \lambda_2)t}\mathbf{v}_1 + c_2\mathbf{v}_2 \to c_2\mathbf{v}_2$, since $\lambda_1 - \lambda_2 < 0$. So $\mathbf{x}(t) \to \mathbf{0}$, and the unit vector $\mathbf{x}(t)/\lVert \mathbf{x}(t) \rVert$ tends to $c_2\mathbf{v}_2/\lVert c_2\mathbf{v}_2 \rVert$: the orbit enters tangent to the line of $\mathbf{v}_2$. As $t \to -\infty$ with $c_1 \ne 0$, $e^{-\lambda_1 t}\mathbf{x}(t) = c_1\mathbf{v}_1 + c_2e^{(\lambda_2 - \lambda_1)t}\mathbf{v}_2 \to c_1\mathbf{v}_1$, since now $(\lambda_2 - \lambda_1)t \to -\infty$. So $\lVert \mathbf{x}(t) \rVert \to \infty$ and the direction tends to that of $c_1\mathbf{v}_1$. If $c_1 = 0$, the orbit is a half of the line of $\mathbf{v}_2$, which is parallel to $\mathbf{v}_2$ at all times. The same computation for $\mathbf{x}'(t) = c_1\lambda_1e^{\lambda_1 t}\mathbf{v}_1 + c_2\lambda_2e^{\lambda_2 t}\mathbf{v}_2$ shows that the tangent of the orbit also tends to the direction of $\mathbf{v}_2$ as $t \to \infty$ and of $\mathbf{v}_1$ as $t \to -\infty$.
:::

::: solution exr:lsys-companion
By induction on $n$. For $n = 1$, $C = [-a_0]$ and $\det(x + a_0) = x + a_0$. For $n > 1$, expand $\det(xI - C)$ along the first column, which has $x$ at the top, $a_0$ at the bottom and zeros between. The minor of $x$ is $xI - C'$ for the companion matrix $C'$ of $x^{n-1} + a_{n-1}x^{n-2} + \dots + a_1$, so it contributes $x(x^{n-1} + \dots + a_1)$. The minor of $a_0$ is lower triangular with $-1$ on the diagonal, with the determinant $(-1)^{n-1}$, and its sign in the expansion is $(-1)^{n+1}$. So it contributes $a_0$, and the sum is $p(x)$.

If $C\mathbf{v} = \lambda\mathbf{v}$, the first $n - 1$ rows say $v_{k+1} = \lambda v_k$, so $\mathbf{v} = v_1(1, \lambda, \dots, \lambda^{n-1})$. Each eigenspace has dimension $1$. A matrix is diagonalizable exactly when the dimensions of its eigenspaces add up to $n$, which here means $n$ distinct eigenvalues, that is $n$ distinct roots of $p$.
:::

::: solution exr:lsys-bounded
Let $A = PJP^{-1}$ with the complex Jordan form $J$. The real solutions are bounded on $[0, \infty)$ exactly when $e^{tA}$ is, since its columns are solutions and every solution is $e^{tA}\mathbf{x}_0$. The matrices $P$ and $P^{-1}$ are fixed, so this holds exactly when $e^{tJ}$ is bounded, that is when the exponential of each block is. For a block of size $m$ with eigenvalue $\lambda$, @eq:lsys-jordan-exp has the entries $e^{\lambda t}t^k/k!$ for $0 \le k < m$, with absolute values $e^{t\operatorname{Re}\lambda}t^k/k!$. If $\operatorname{Re}\lambda < 0$ they tend to $0$. If $\operatorname{Re}\lambda > 0$ they are unbounded. If $\operatorname{Re}\lambda = 0$ they are $t^k/k!$, bounded exactly when $m = 1$.
:::

::: solution exr:lsys-putzer-general
Let $g_k$ be the sum on the right. Then $g_1 = e^{\lambda_1 t}$. For $k \ge 2$, $g_k(0) = \sum_j 1/\prod_{i \ne j}(\lambda_j - \lambda_i) = 0$: this sum is the leading coefficient of the polynomial of degree less than $k$ that interpolates the constant $1$ at $\lambda_1, \dots, \lambda_k$ in Lagrange's form, and that polynomial is the constant $1$. Next,
$$ g_k' - \lambda_k g_k = \sum_{j=1}^{k}\frac{(\lambda_j - \lambda_k)e^{\lambda_j t}}{\prod_{i \le k, i \ne j}(\lambda_j - \lambda_i)} = \sum_{j=1}^{k-1}\frac{e^{\lambda_j t}}{\prod_{i \le k-1, i \ne j}(\lambda_j - \lambda_i)} = g_{k-1} , $$
since the term $j = k$ is zero and the factor $\lambda_j - \lambda_k$ cancels. So $g_k$ solves the same linear equation of first order as $r_k$, with the same initial value, and $g_k = r_k$ by uniqueness. When points coincide, the divided difference becomes the confluent one, with derivatives in place of differences: for example $r_2 = te^{\lambda_1 t} = \frac{\partial}{\partial\lambda}e^{\lambda t}$ at $\lambda = \lambda_1 = \lambda_2$. The functions $r_k$ depend continuously on the $\lambda_j$, as the explicit solutions of @eq:lsys-putzer-system show, so the confluent case is the limit of the distinct one.
:::

::: solution exr:lsys-dubious
$T = -18$ and $D = -1519 + 1536 = 17$, so the eigenvalues are $-1$ and $-17$, with the eigenvectors $(1, 2)$ and $(3, 4)$. With $P = \begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix}$ and $P^{-1} = \begin{bmatrix} -2 & 3/2 \\ 1 & -1/2 \end{bmatrix}$,
$$ e^A = \begin{bmatrix} -2e^{-1} + 3e^{-17} & \frac32(e^{-1} - e^{-17}) \\ -4e^{-1} + 4e^{-17} & 3e^{-1} - 2e^{-17} \end{bmatrix} \approx \begin{bmatrix} -0.7358 & 0.5518 \\ -1.4715 & 1.1036 \end{bmatrix} . $$
The terms are $A^k/k! = P\operatorname{diag}((-1)^k, (-17)^k)P^{-1}/k!$, and the part with $17^k/k!$ is largest near $k = 16$, where $17^{16}/16! \approx 2.3 \cdot 10^6$; multiplied by the entries of $(3, 4)^T(1, -\frac12)$ this gives terms of size about $9 \cdot 10^6$. The terms alternate in sign and cancel down to entries of size about $1$. Each term carries a rounding error of about $10^{-16}$ times its size, so the sum has an error of about $10^{-9}$, and only about $9$ of the $16$ digits are correct. A program confirms a relative error of $2.7 \cdot 10^{-9}$. Scaling and squaring divides $A$ by $2^8$ to get the norm below $\frac12$. Then the terms of the series decrease from the start and no cancellation occurs, and the eight squarings lose only a few digits: the same program gives a relative error of $1.8 \cdot 10^{-13}$.
:::

::: solution exr:lsys-atlas
A program draws the four entries, computes $T$ and $D$, and calls `Classify` with a small tolerance such as $10^{-12}$. In runs with many matrices, about half are saddles, about $32$ percent are foci and about $18$ percent are nodes. The half for saddles follows from symmetry: exchanging the two rows of a matrix keeps the distribution and changes the sign of $D$. Centers, star and degenerate nodes and matrices with $D = 0$ never appear, because they lie on the axis $T = 0$, on the parabola $D = T^2/4$ or on the line $D = 0$. These are sets of probability zero, and a random matrix misses them. This is the counting side of the remark after @thm:lsys-classification: the borderline types are fragile under small changes.
:::

::: solution exr:lsys-lean
`NormedSpace.exp_zero` says that the exponential of $0$ is $1$, and `Matrix.exp_diagonal` that the exponential of a diagonal matrix is the diagonal of the exponentials. For the last statement, `Pi.exp_def` computes the exponential of a vector entry by entry, `Real.exp_eq_exp_ℝ` identifies `Real.exp` with `NormedSpace.exp`, and `fin_cases` checks the two entries.

```lean
open NormedSpace

example : NormedSpace.exp (0 : Matrix (Fin 2) (Fin 2) ℝ) = 1 :=
  NormedSpace.exp_zero

example (v : Fin 2 → ℝ) :
    NormedSpace.exp (Matrix.diagonal v) = Matrix.diagonal (NormedSpace.exp v) :=
  Matrix.exp_diagonal v

example (a b : ℝ) :
    NormedSpace.exp (Matrix.diagonal ![a, b]) =
      Matrix.diagonal ![Real.exp a, Real.exp b] := by
  rw [Matrix.exp_diagonal, Pi.exp_def, Real.exp_eq_exp_ℝ]
  congr 1
  funext i
  fin_cases i <;> rfl
```
:::
