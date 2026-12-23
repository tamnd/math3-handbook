---
title: Fields and other processes
---

The time can be replaced by a point of a square or a cube. A family $(X_t)$ indexed by $t \in [0, 1]^d$ is often called a random field. One path is then a random surface over $[0, 1]^d$. The chaining is the same, but a grid of the mesh $2^{-n}$ now has about $2^{nd}$ steps, and the moment condition must pay for all of them.

::: theorem thm:bmc-chentsov-fields (Kolmogorov-Chentsov theorem on the cube) {lean="none: the Kolmogorov-Chentsov theorem on the cube is not in Mathlib"}
Let $(X_t)_{t \in [0, 1]^d}$ be a family of real random variables, and suppose that there are $\alpha, \beta, C > 0$ with
$$ \mathbb{E} \lvert X_t - X_s \rvert^\alpha \le C \lvert t - s \rvert^{d + \beta} \qquad \text{for all } s, t \in [0, 1]^d . $$ {#eq:bmc-field-moment}
Then $X$ has a modification $\tilde X$ such that every path $t \mapsto \tilde X_t$ is Hölder continuous on $[0, 1]^d$ of each order $\gamma \in (0, \beta/\alpha)$.
:::

::: proof
Let $D_n$ be the set of the points of $[0, 1]^d$ whose coordinates are multiples of $2^{-n}$, and $D = \bigcup_n D_n$. Call two points of $D_n$ neighbours if they differ in one coordinate only, by $2^{-n}$. There are at most $d (2^n + 1)^d \le d \, 2^{d(n+1)}$ pairs of neighbours. Let $M_n$ be the largest $\lvert X_u - X_v \rvert$ over these pairs. As in @eq:bmc-max-step,
$$ \mathbb{E}[M_n^\alpha] \le d \, 2^{d(n+1)} \cdot C \, 2^{-n(d + \beta)} = d \, 2^d C \, 2^{-n \beta} . $$
So for $0 < \gamma < \beta/\alpha$ the number $K = \sup_n 2^{n \gamma} M_n$ is finite almost surely, as in @eq:bmc-steps.

*Chaining.* Let $K < \infty$, let $s \ne t$ be points of $D$, and let $r = \max_i \lvert t_i - s_i \rvert$. If $r < 1$, choose $m \ge 0$ with $2^{-(m+1)} \le r < 2^{-m}$. For $n \ge m$ let $s_n \in D_n$ be the point whose coordinates are those of $s$ rounded down to multiples of $2^{-n}$, and let $t_n$ be the same for $t$. Each coordinate of $s_{n+1}$ is that of $s_n$ or larger by $2^{-(n+1)}$. Change the coordinates one at a time. This is a chain of at most $d$ steps between neighbours of $D_{n+1}$, and it stays in $[0, 1]^d$, so $\lvert X_{s_{n+1}} - X_{s_n} \rvert \le d M_{n+1}$. The coordinates of $s_m$ and $t_m$ differ by at most $2^{-m}$, since $r < 2^{-m}$. So $\lvert X_{t_m} - X_{s_m} \rvert \le d M_m$. Since $s_n = s$ and $t_n = t$ for large $n$,
$$ \lvert X_t - X_s \rvert \le d M_m + 2d \sum_{n > m} M_n \le \frac{2d K}{1 - 2^{-\gamma}} \, 2^{-m \gamma} \le \frac{2^{1 + \gamma} d K}{1 - 2^{-\gamma}} \, \lvert t - s \rvert^\gamma , $$
because $2^{-m} \le 2r \le 2 \lvert t - s \rvert$. If $r = 1$, go through the midpoint of $s$ and $t$, which lies in $D$.

*Modification.* Steps 3 and 4 of the proof of @thm:bmc-kolmogorov-chentsov need no change. The set $D$ is countable and dense, the path on $D$ extends to $[0, 1]^d$, and with $\tau_n(t)$ the point $t$ rounded down on $D_n$ we have $X_{\tau_n(t)} \to X_t$ in probability.
:::

The space of parameters enters through the number $d$ only. A large $d$ asks for high moments. Gaussian processes have all moments, and for them a bound on the variance of the increments is enough.

::: corollary cor:bmc-continuous-examples (Continuous Gaussian processes) {lean="none: the proof rests on the Kolmogorov-Chentsov theorem on the cube, which is not in Lean yet"}
1. Let $(X_t)_{t \in [0, 1]^d}$ be a Gaussian process with the mean $0$, and suppose that $\mathbb{E}(X_t - X_s)^2 \le c \, \lvert t - s \rvert^{2H}$ for all $s, t$, with constants $c > 0$ and $H \in (0, 1]$. Then $X$ has a modification whose paths are Hölder continuous of each order below $H$.
2. The Brownian sheet, the Gaussian process on $[0, 1]^d$ with the mean $0$ and the covariance $\prod_i \min(s_i, t_i)$, has a modification with Hölder continuous paths of each order below $\frac12$.
3. The stationary Ornstein-Uhlenbeck process, the Gaussian process on $[0, \infty)$ with the mean $0$ and the covariance $e^{-\lambda \lvert t - s \rvert}$, $\lambda > 0$, has a modification with Hölder continuous paths on each $[0, T]$ of each order below $\frac12$.
4. Fractional Brownian motion of the index $H \in (0, 1)$, the Gaussian process on $[0, \infty)$ with the mean $0$ and the covariance $\frac12 (s^{2H} + t^{2H} - \lvert t - s \rvert^{2H})$, has a modification with Hölder continuous paths on each $[0, T]$ of each order below $H$.
:::

::: proof
1. The increment $X_t - X_s$ is normal with the mean $0$. So by @eq:bmc-double-factorial, for each whole $m \ge 1$,
$$ \mathbb{E} \lvert X_t - X_s \rvert^{2m} = (2m - 1)!! \, \big(\mathbb{E} (X_t - X_s)^2\big)^m \le (2m - 1)!! \, c^m \, \lvert t - s \rvert^{2mH} . $$ {#eq:bmc-gauss-moment}
For $2mH > d$ this is @eq:bmc-field-moment with $\alpha = 2m$ and $\beta = 2mH - d$. The theorem gives the orders below $\beta/\alpha = H - \frac{d}{2m}$, and this tends to $H$ as $m \to \infty$. The modifications for different $m$ are continuous, so they are indistinguishable. Outside one null set all of them agree, and there we have all orders below $H$. On the null set put the path equal to $0$.

2. Let $R_t = [0, t_1] \times \cdots \times [0, t_d]$, and let $\lvert A \rvert$ be the volume of $A$. The covariance is $\lvert R_s \cap R_t \rvert = \int \mathbf{1}_{R_s} \mathbf{1}_{R_t}$, so it is positive semidefinite as in @eq:brown-min-psd, and the process exists by @cor:kext-existence. Its increments have
$$ \mathbb{E} (X_t - X_s)^2 = \lvert R_t \rvert + \lvert R_s \rvert - 2 \lvert R_s \cap R_t \rvert = \lvert R_s \setminus R_t \rvert + \lvert R_t \setminus R_s \rvert \le \sum_{i=1}^d \lvert t_i - s_i \rvert \le \sqrt d \, \lvert t - s \rvert . $$ {#eq:bmc-sheet-increment}
Indeed, a point $u$ in one of the two boxes and not in the other has some $u_i$ between $s_i$ and $t_i$, and the slab of these points in $[0, 1]^d$ has the volume $\lvert t_i - s_i \rvert$. So part 1 applies with $H = \frac12$.

3. The variance of an increment is $2 (1 - e^{-\lambda \lvert t - s \rvert}) \le 2 \lambda \lvert t - s \rvert$. So as in part 1 the moment condition @eq:bmc-moment holds with $\alpha = 2m$ and $\beta = m - 1$, on the whole of $[0, \infty)$. Now @thm:bmc-kolmogorov-chentsov applies for each $m \ge 2$, and we combine the $m$ as in part 1.

4. The variance of an increment is $s^{2H} + t^{2H} - (s^{2H} + t^{2H} - \lvert t - s \rvert^{2H}) = \lvert t - s \rvert^{2H}$. So @eq:bmc-moment holds with $\alpha = 2m$ and $\beta = 2mH - 1$ for each $m > \frac{1}{2H}$, and $\beta/\alpha = H - \frac{1}{2m} \to H$.
:::

Chapter 9 of this volume defines the processes of parts 3 and 4 and shows that their covariances are positive semidefinite. For a small index $H$ a low moment does not help. With $H = 0.1$ the variance bound has the exponent $0.2$, and only from $m = 6$ on does @eq:bmc-gauss-moment give an exponent above $1$.

For $d = 2$ the Brownian sheet is a random surface, as in @fig:bmc-sheet.

::: figure fig:bmc-sheet {fig=p4-bmc-sheet width=1.0}
A simulated Brownian sheet $X_{(x, y)}$ on $[0, 1]^2$ as a surface, from numpy seed $5$, on a grid of $32 \times 32$ cells. Each cell of area $a$ adds an independent $N(0, a)$ variable to all points above and to the right of it. The surface is $0$ along the two edges $x = 0$ and $y = 0$.
:::

::: example ex:bmc-sheet-sections (Sections of the sheet)
Let $d = 2$, and fix $x > 0$. The process $y \mapsto X_{(x, y)}$ is Gaussian with the covariance $x \min(y, y')$, so $x^{-1/2} X_{(x, y)}$ is a Brownian motion in $y$. Each section of the surface parallel to an axis is a scaled Brownian path. By @prop:bmc-not-holder the order $\frac12$ in part 2 cannot be improved.
:::

::: check chk:bmc-fields
1. A Gaussian field on $[0, 1]^3$ has $\mathbb{E}(X_t - X_s)^2 \le \lvert t - s \rvert$. From which even moment on does @thm:bmc-chentsov-fields apply?
2. Find $\operatorname{Var} X_{(1/2, 1/2)}$ and $\operatorname{Cov}(X_{(1/2, 1)}, X_{(1, 1/2)})$ for the Brownian sheet on $[0, 1]^2$.
3. In the chaining, why do $s_m$ and $t_m$ differ by at most one step in each coordinate?
:::
