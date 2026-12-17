---
title: Attracting equilibria
---

For a linear system $\mathbf{y}' = A\mathbf{y}$ all solutions tend to $\mathbf{0}$ exactly when every eigenvalue of $A$ has negative real part. @prop:stability proves this for a matrix that can be diagonalized, and the proof below gives it in general. This section proves that the same condition on $A = D\mathbf{f}(\mathbf{p})$ makes an equilibrium of a nonlinear system attract all solutions that start close enough, at an exponential rate. The proof measures the distance to $\mathbf{p}$ in a norm for which the linear flow shrinks at every moment.

## The Euclidean norm can grow

The obvious approach is to show that $|\mathbf{y}(t)|^2$ decreases. Along a solution of $\mathbf{y}' = A\mathbf{y}$,
$$ \frac{d}{dt} |\mathbf{y}|^2 = 2 \, \mathbf{y} \cdot A \mathbf{y} , $$
and this need not be negative, even when all eigenvalues are negative. For
$$ A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix} $$
with the double eigenvalue $-1$, the quadratic form $\mathbf{y} \cdot A\mathbf{y} = -y_1^2 + 4 y_1 y_2 - y_2^2$ is positive near the diagonal, for instance $2$ at $(1, 1)$. The solution from $(0, 0.4)$ is $\big( 1.6 \, t e^{-t}, 0.4 \, e^{-t} \big)$. It tends to $\mathbf{0}$, but at $t = 1$ its length is $0.607$, half as much again as at the start. The left panel of @fig:lzn-adapted-norm shows how it crosses circles outward. The remedy is a different inner product, in which the vector field points inward everywhere.

::: lemma lem:lzn-adapted (An adapted inner product)
Let $A$ be a real $n \times n$ matrix, let $\alpha$ be the largest real part of an eigenvalue of $A$, and let $\varepsilon > 0$. There is an inner product $(\cdot, \cdot)_*$ on $\mathbb{R}^n$, with the norm $|\mathbf{y}|_* = (\mathbf{y}, \mathbf{y})_*^{1/2}$, such that
$$ (A\mathbf{y}, \mathbf{y})_* \le (\alpha + \varepsilon) \, |\mathbf{y}|_*^2 \quad \text{for all } \mathbf{y} \in \mathbb{R}^n . $$ {#eq:lzn-adapted}
:::

::: proof
The argument is the one of @lem:man-norm-near-rho. By @thm:spec-schur, $A = U T U^*$ with a unitary complex matrix $U$ and an upper triangular $T$, whose diagonal entries $t_{ii}$ are the eigenvalues of $A$. For $0 < s \le 1$ let $D = \operatorname{diag}(1, s, \dots, s^{n-1})$. Then $B = D^{-1} T D = \Lambda + N$, where $\Lambda = \operatorname{diag}(t_{11}, \dots, t_{nn})$ and $N$ has the entries $s^{j-i} t_{ij}$ for $j > i$ and $0$ elsewhere. Since $s^{j-i} \le s$ for $j > i$, the Cauchy-Schwarz inequality gives $|N\mathbf{u}| \le s \, \|T\|_F \, |\mathbf{u}|$ for $\mathbf{u} \in \mathbb{C}^n$, where $\|T\|_F$ is the square root of the sum of the $|t_{ij}|^2$. Choose $s$ with $s \|T\|_F \le \varepsilon$.

Let $S = U D$, so that $A = S B S^{-1}$, and define
$$ (\mathbf{y}, \mathbf{z})_* = \operatorname{Re} \big( (S^{-1}\mathbf{z})^* (S^{-1}\mathbf{y}) \big) \qquad (\mathbf{y}, \mathbf{z} \in \mathbb{R}^n) . $$
This is bilinear over $\mathbb{R}$ and symmetric, and $(\mathbf{y}, \mathbf{y})_* = |S^{-1}\mathbf{y}|^2 > 0$ for $\mathbf{y} \ne \mathbf{0}$, so it is an inner product. For $\mathbf{y} \in \mathbb{R}^n$ let $\mathbf{u} = S^{-1}\mathbf{y}$. Then $S^{-1} A \mathbf{y} = B\mathbf{u}$, and
$$ (A\mathbf{y}, \mathbf{y})_* = \operatorname{Re} (\mathbf{u}^* \Lambda \mathbf{u}) + \operatorname{Re} (\mathbf{u}^* N \mathbf{u}) \le \sum_i \operatorname{Re}(t_{ii}) \, |u_i|^2 + |\mathbf{u}| \, |N\mathbf{u}| \le (\alpha + \varepsilon) |\mathbf{u}|^2 . $$
Since $|\mathbf{u}|^2 = |\mathbf{y}|_*^2$, this is @eq:lzn-adapted.
:::

For the matrix above, $A$ is already upper triangular, and $D = \operatorname{diag}(1, \frac14)$ gives $D^{-1} A D = \begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix}$. The adapted norm is $|\mathbf{y}|_*^2 = y_1^2 + 16 y_2^2$, and $(A\mathbf{y}, \mathbf{y})_* = -u_1^2 + u_1 u_2 - u_2^2 \le -\frac12 |\mathbf{u}|^2$ with $\mathbf{u} = (y_1, 4y_2)$. Its level sets are the flat ellipses on the right of @fig:lzn-adapted-norm, and every solution crosses them inward.

::: figure fig:lzn-adapted-norm {fig=n4-lzn-adapted-norm width=1.0}
The system $\mathbf{y}' = A\mathbf{y}$ with $A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix}$ and the solutions from $(0, \pm 0.4)$. Left: circles about $\mathbf{0}$. On the accent arcs the field points outward, and the solutions leave the circle of radius $0.45$ before they return. Right: the ellipses $y_1^2 + 16 y_2^2 = c^2$ of the adapted norm, which the solutions cross only inward.
:::

## The theorem

::: theorem thm:lzn-attracting (Attracting equilibria)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, and suppose that every eigenvalue of $A = D\mathbf{f}(\mathbf{p})$ has negative real part. Let $\alpha < 0$ be the largest of these real parts and $0 < \mu < -\alpha$. Then there are $\delta > 0$ and $C \ge 1$ such that for every $\boldsymbol{\xi}$ with $|\boldsymbol{\xi} - \mathbf{p}| < \delta$ the solution $\varphi_t(\boldsymbol{\xi})$ exists for all $t \ge 0$ and
$$ |\varphi_t(\boldsymbol{\xi}) - \mathbf{p}| \le C e^{-\mu t} |\boldsymbol{\xi} - \mathbf{p}| \qquad (t \ge 0) . $$ {#eq:lzn-exp-decay}
:::

::: proof
Let $\varepsilon = \frac12(-\alpha - \mu) > 0$, and take the inner product of @lem:lzn-adapted for this $\varepsilon$, so that $(A\mathbf{y}, \mathbf{y})_* \le (-\mu - \varepsilon) |\mathbf{y}|_*^2$. All norms on $\mathbb{R}^n$ are equivalent, so there are $c_1, c_2 > 0$ with $c_1 |\mathbf{y}| \le |\mathbf{y}|_* \le c_2 |\mathbf{y}|$. By @eq:lzn-remainder there is $\rho > 0$ such that the set $K = \{ \mathbf{p} + \mathbf{y} : |\mathbf{y}|_* \le \rho \}$ lies in $W$ and $|\mathbf{r}(\mathbf{y})|_* \le \varepsilon |\mathbf{y}|_*$ for $|\mathbf{y}|_* \le \rho$. The set $K$ is closed and bounded, so it is compact.

Let $|\boldsymbol{\xi} - \mathbf{p}|_* < \rho$, and let $\mathbf{y}(t) = \varphi_t(\boldsymbol{\xi}) - \mathbf{p}$ on the maximal interval $[0, \omega_+)$. At each time $t$ with $|\mathbf{y}(t)|_* \le \rho$ the Cauchy-Schwarz inequality for $(\cdot, \cdot)_*$ gives
$$ \frac{d}{dt} |\mathbf{y}|_*^2 = 2 (A\mathbf{y}, \mathbf{y})_* + 2 (\mathbf{r}(\mathbf{y}), \mathbf{y})_* \le 2(-\mu - \varepsilon) |\mathbf{y}|_*^2 + 2 \varepsilon |\mathbf{y}|_*^2 = -2\mu |\mathbf{y}|_*^2 . $$
So $e^{2\mu t} |\mathbf{y}(t)|_*^2$ does not increase on each interval $[0, t_1]$ on which $|\mathbf{y}|_* \le \rho$, and there $|\mathbf{y}(t)|_* \le e^{-\mu t} |\mathbf{y}(0)|_*$.

The solution never reaches the boundary of $K$. If $t_1$ were the first time with $|\mathbf{y}(t_1)|_* = \rho$, the bound on $[0, t_1]$ would give $|\mathbf{y}(t_1)|_* \le |\mathbf{y}(0)|_* < \rho$. So $\varphi_t(\boldsymbol{\xi}) \in K$ for all $t \in [0, \omega_+)$. If $\omega_+$ were finite, the points $(t, \varphi_t(\boldsymbol{\xi}))$ would stay in the compact set $[0, \omega_+] \times K$, which @thm:exu-blowup excludes. So $\omega_+ = \infty$, and $|\mathbf{y}(t)|_* \le e^{-\mu t} |\mathbf{y}(0)|_*$ for all $t \ge 0$. With the equivalence of the norms, $|\mathbf{y}(t)| \le c_1^{-1} |\mathbf{y}(t)|_* \le (c_2/c_1) e^{-\mu t} |\mathbf{y}(0)|$. So the theorem holds with $C = c_2 / c_1$ and $\delta = \rho / c_2$, since $|\boldsymbol{\xi} - \mathbf{p}| < \delta$ implies $|\boldsymbol{\xi} - \mathbf{p}|_* < \rho$.
:::

The rate is any $\mu$ below $-\alpha$, the rate of the linear flow. In general it cannot be $-\alpha$ itself: for $\mathbf{y}' = A\mathbf{y}$ with $A$ as above, the solutions behave like $t e^{-t}$ and not like $e^{-t}$. If $A$ can be diagonalized over $\mathbb{C}$, then $N = 0$ in the proof of the lemma, and $\varepsilon$ can be taken $0$ there. A different proof uses a quadratic form $\mathbf{y}^\mathsf{T} P \mathbf{y}$ in place of $|\mathbf{y}|_*^2$, with a matrix $P$ that solves $A^\mathsf{T} P + P A = -I$. @exr:lzn-quadratic-form carries this out, and Chapter 10 develops it into the method of Lyapunov functions.

In the examples, the equilibria $(3, 0)$ and $(0, 2)$ of the competing species attract their neighbours with every rate $\mu < 1$, and the bottom equilibrium $(0, 0)$ of the pendulum with $c = \frac12$ attracts with every rate $\mu < \frac14$. The equilibrium $(0, 0)$ of the competing species has the eigenvalues $3$ and $2$, and reversing time gives the opposite statement.

::: proposition prop:lzn-repelling (Repelling equilibria)
Let $\mathbf{p}$ be an equilibrium of $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, and suppose that every eigenvalue of $A = D\mathbf{f}(\mathbf{p})$ has positive real part. Let $0 < \mu$ be smaller than all of these real parts. Then there are $\delta > 0$ and $C \ge 1$ such that for $|\boldsymbol{\xi} - \mathbf{p}| < \delta$ the solution $\varphi_t(\boldsymbol{\xi})$ exists for all $t \le 0$, with $|\varphi_t(\boldsymbol{\xi}) - \mathbf{p}| \le C e^{\mu t} |\boldsymbol{\xi} - \mathbf{p}|$ for $t \le 0$. Every solution with $\boldsymbol{\xi} \ne \mathbf{p}$ leaves the ball of radius $\delta$ about $\mathbf{p}$ at some time $t > 0$.
:::

::: proof
If $\mathbf{x}(t)$ solves $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, then $\mathbf{x}(-t)$ solves $\mathbf{x}' = -\mathbf{f}(\mathbf{x})$. So the flow of $-\mathbf{f}$ is $\psi_t = \varphi_{-t}$. The point $\mathbf{p}$ is an equilibrium of $-\mathbf{f}$ with the Jacobian matrix $-A$, whose eigenvalues are the numbers $-\lambda$, with real parts below $-\mu$. @thm:lzn-attracting for $-\mathbf{f}$ gives the first statement. For the second, suppose that $|\varphi_t(\boldsymbol{\xi}) - \mathbf{p}| < \delta$ for all $t \ge 0$ in the interval of existence. Then this interval contains $[0, \infty)$ by @thm:exu-blowup. For each $t \ge 0$ the point $\boldsymbol{\eta} = \varphi_t(\boldsymbol{\xi})$ lies in the ball, and $\boldsymbol{\xi} = \varphi_{-t}(\boldsymbol{\eta})$. The first statement gives $|\boldsymbol{\xi} - \mathbf{p}| \le C e^{-\mu t} |\boldsymbol{\eta} - \mathbf{p}| \le C \delta e^{-\mu t}$. As $t \to \infty$ this forces $\boldsymbol{\xi} = \mathbf{p}$.
:::

If one eigenvalue has positive real part and another negative real part, as at a saddle, neither result applies. Some solutions near $\mathbf{p}$ tend to it and others leave. @sec:lzn-hartman-grobman and @sec:lzn-stable-manifold describe both kinds. @exr:lzn-unstable-not-stable shows that one eigenvalue with positive real part already makes some solutions leave.

::: check chk:lzn-attracting
1. Does @thm:lzn-attracting apply to the origin of $x' = -x + y^2$, $y' = -2y + x^2$? With which rates?
2. For $A = \begin{pmatrix} -1 & 4 \\ 0 & -1 \end{pmatrix}$, find the largest value of $|e^{tA} (0, 1)|$ for $t \ge 0$.
3. Why does @thm:lzn-attracting say nothing about the equilibrium $(1, 1)$ of the predator-prey system of @ex:lzn-predator-prey?
:::
