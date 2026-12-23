---
title: A random matrix on a set
---

How well does a random matrix keep the lengths of all vectors of a set $T$ at the same time? If the rows of an $m \times n$ matrix $A$ are isotropic, then $\mathbb{E} \lvert Ax \rvert^2 = m \lvert x \rvert^2$. So we study the process
$$ R_x = \lvert Ax \rvert - \sqrt m \, \lvert x \rvert \qquad (x \in \mathbb{R}^n) . $$ {#eq:gnc-deviation-process}
It is not Gaussian, not linear in $x$ and not centred. But its increments are sub-Gaussian, and this is all that generic chaining needs. The theorem is due to Liaw, Mehrabian, Plan and Vershynin [@liaw2017].

::: example ex:gnc-deviation (Two sets of $\mathbb{R}^{100}$)
Let $m = 400$ and $n = 100$, and let $A$ have independent standard Gaussian entries. On the unit sphere $\sup_x \lvert R_x \rvert$ is the larger of $s_1(A) - \sqrt m$ and $\sqrt m - s_n(A)$, and a sample gives the mean $9.9$. The Gaussian vector gives $\mathbb{E} \sup_{\lvert x \rvert = 1} \lvert \langle g, x \rangle \rvert = \mathbb{E} \lvert g \rvert = 9.97$. On the set $\{e_1, \ldots, e_n\}$ the two means are $1.9$ and $\mathbb{E} \max_i \lvert g_i \rvert = 2.7$. For the entries $\pm 1$ the mean on the sphere is $9.8$. On the coordinate vectors it is $0$, because each column has the length $\sqrt m$.
:::

The number of rows does not appear in these means: only the size of the set counts. @fig:gnc-deviation shows the process on a curve.

::: figure fig:gnc-deviation {fig=p8-gnc-deviation width=1.0 panels=2}
The process $R_x$ on the circle $x = \cos(\theta) \, e_1 + \sin(\theta) \, e_2$ for four random matrices with entries $\pm 1$, against the angle $\theta$. (a) $m = 20$ rows. (b) $m = 2{,}000$ rows. The curves have the same size in both panels. They are $0$ at the multiples of $\pi/2$, because there $x$ is a coordinate vector up to the sign.
:::

::: lemma lem:gnc-increments (Increments of the deviation) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $A$ be an $m \times n$ matrix with independent isotropic rows $A_1, \ldots, A_m$ and with $\lVert \langle A_i, x \rangle \rVert_{\psi_2} \le K \lvert x \rvert$ for all $i$ and $x$. Then
$$ \lVert R_x - R_y \rVert_{\psi_2} \le 50 \, K^2 \, \lvert x - y \rvert \qquad (x, y \in \mathbb{R}^n) . $$ {#eq:gnc-increments}
:::

The idea: for two unit vectors the difference of the squares $\lvert Ax \rvert^2 - \lvert Ay \rvert^2$ is a sum of independent variables of mean $0$, and we divide it by $\lvert Ax \rvert + \lvert Ay \rvert$, which has the size $\sqrt m$. Bernstein's inequality is good for deviations up to about $\sqrt m$. For larger ones the triangle inequality is enough.

::: proof
Since $\mathbb{E} \langle A_i, x \rangle^2 = 1$ for a unit vector $x$, @prop:sgv-norm gives $K \ge 1$. By @thm:rvd-norm for the independent variables $\langle A_i, x \rangle$ and by @thm:sgv-equivalence,
$$ \mathbb{P}( \lvert R_x \rvert \ge t ) \le 2 \exp\Big( - \frac{t^2}{25 K^4} \Big) , \qquad \lVert R_x \rVert_{\psi_2} \le 5 \sqrt3 \, K^2 \qquad (\lvert x \rvert = 1) . $$ {#eq:gnc-one-vector}

*Two unit vectors.* Let $\lvert x \rvert = \lvert y \rvert = 1$, $\delta = \lvert x - y \rvert > 0$, $z = (x - y)/\delta$ and $v = x + y$. We show for each $s \ge 0$
$$ \mathbb{P}( \lvert R_x - R_y \rvert \ge s \delta ) \le 4 \exp\Big( - \frac{s^2}{400 K^4} \Big) . $$ {#eq:gnc-unit-tail}
First let $s \ge 2 \sqrt m$. By the triangle inequality $\lvert R_x - R_y \rvert = \big\lvert \lvert Ax \rvert - \lvert Ay \rvert \big\rvert \le \delta \lvert Az \rvert$. If $\lvert Az \rvert \ge s$, then $\lvert Az \rvert - \sqrt m \ge s/2$. By @eq:gnc-one-vector this has a probability of at most $2 \exp(-s^2/(100 K^4))$.

Now let $s < 2 \sqrt m$. By @eq:gnc-one-vector
$$ \mathbb{P}\big( \lvert Ax \rvert < \tfrac12 \sqrt m \big) \le 2 \exp\Big( - \frac{m}{100 K^4} \Big) \le 2 \exp\Big( - \frac{s^2}{400 K^4} \Big) . $$
If $\lvert Ax \rvert \ge \frac12 \sqrt m$, then
$$ \lvert R_x - R_y \rvert = \frac{\big\lvert \lvert Ax \rvert^2 - \lvert Ay \rvert^2 \big\rvert}{\lvert Ax \rvert + \lvert Ay \rvert} \le \frac{2 \delta}{\sqrt m} \Big\lvert \sum_{i=1}^m \xi_i \Big\rvert , \qquad \xi_i = \langle A_i, z \rangle \langle A_i, v \rangle . $$
The $\xi_i$ are independent, and $\mathbb{E} \xi_i = \langle z, v \rangle = ( \lvert x \rvert^2 - \lvert y \rvert^2 )/\delta = 0$. Since $\lvert v \rvert \le 2$, @lem:sgv-product gives $\lVert \xi_i \rVert_{\psi_1} \le 2K^2$. If $\lvert R_x - R_y \rvert \ge s\delta$, then $\lvert \sum_i \xi_i \rvert \ge \frac12 s \sqrt m$. By @eq:sgv-bernstein-weights with the norms $2K^2$ and the weights $1$ this has a probability of at most
$$ 2 \exp\Big( - \min\Big( \frac{s^2 m / 4}{16 K^4 m} , \, \frac{s \sqrt m / 2}{4 K^2} \Big) \Big) \le 2 \exp\Big( - \frac{s^2}{64 K^4} \Big) , $$
because $\sqrt m > s/2$ and $K \ge 1$. The two probabilities add up to at most the right side of @eq:gnc-unit-tail.

For $q \ge 0$ we have $\min(1, 4e^{-q}) \le 2 e^{-q/2}$: the number $4e^{-q}$ is the square of $2e^{-q/2}$. So @eq:gnc-unit-tail gives the tail $2 \exp(-s^2/(800 K^4))$, and by @thm:sgv-equivalence
$$ \lVert R_x - R_y \rVert_{\psi_2} \le \sqrt{2400} \, K^2 \delta \le 49 \, K^2 \lvert x - y \rvert . $$ {#eq:gnc-unit-vectors}

*Different lengths.* If $y = 0$, then $R_y = 0$ and @eq:gnc-one-vector gives the claim, because $R_{\lambda x} = \lambda R_x$ for $\lambda \ge 0$. For the same reason we may now assume that $1 = \lvert x \rvert \le \lvert y \rvert$. Let $\hat y = y / \lvert y \rvert$ and $\lambda = \lvert y \rvert - 1 \ge 0$. Then $R_x - R_y = (R_x - R_{\hat y}) - \lambda R_{\hat y}$. Expand the squares to see that
$$ \lvert x - y \rvert^2 = \lambda^2 + \lvert y \rvert \, \lvert x - \hat y \rvert^2 \ge \lambda^2 + \lvert x - \hat y \rvert^2 . $$
By @eq:gnc-unit-vectors, @eq:gnc-one-vector and the inequality of Cauchy and Schwarz
$$ \lVert R_x - R_y \rVert_{\psi_2} \le 49 K^2 \lvert x - \hat y \rvert + 5 \sqrt3 \, K^2 \lambda \le \sqrt{49^2 + 75} \, K^2 \lvert x - y \rvert \le 50 K^2 \lvert x - y \rvert . $$
:::

::: theorem thm:gnc-deviation (Matrix deviation inequality) {lean="none: it rests on thm:gnc-majorizing"}
Let $A$ be a matrix as in @lem:gnc-increments, let $T \subseteq \mathbb{R}^n$ be bounded and nonempty, and let $g$ be a standard Gaussian vector in $\mathbb{R}^n$. Then
$$ \mathbb{E} \sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \, \lvert x \rvert \big\rvert \le C K^2 \, \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert . $$ {#eq:gnc-deviation}
Let $W$ be the mean on the right side. For each $u \ge 0$, with an exception of probability at most $2e^{-u^2}$,
$$ \sup_{x \in T} \big\lvert \lvert Ax \rvert - \sqrt m \, \lvert x \rvert \big\rvert \le C K^2 \big( W + u \, r(T) \big) . $$ {#eq:gnc-deviation-tail}
Moreover $\mathbb{E} \sup_{x \in T} \lvert R_x \rvert^2 \le C K^4 W^2$.
:::

::: proof
Let $T_* = T \cup \{0\}$, with the distance $d(x, y) = \lvert x - y \rvert$. The paths of $R$ are continuous, so the supremum over $T_*$ is the supremum over a countable dense subset, and the process is separable. By @lem:gnc-increments it has sub-Gaussian increments with the constant $50 K^2$. As $R_0 = 0$,
$$ \sup_{x \in T} \lvert R_x \rvert \le \sup_{x, y \in T_*} \lvert R_x - R_y \rvert . $$
The numbers $\langle g, x \rangle$ form a Gaussian process with the canonical metric $\lvert x - y \rvert$. By @thm:gnc-majorizing
$$ c \, \gamma_2(T_*, d) \le \mathbb{E} \sup_{x \in T_*} \langle g, x \rangle \le \mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert = W . $$
So @eq:gnc-upper-pairs gives the first claim with $C = 350/c$. The diameter of $T_*$ is at most $2 r(T)$. Therefore @cor:gnc-tail gives the other two claims.
:::

The right side has the absolute value inside. It is necessary: a set with one point $x$ has $w(T) = 0$, but $R_x$ is not $0$. In general $\mathbb{E} \sup_{x \in T} \lvert \langle g, x \rangle \rvert \le 2 w(T) + \lvert x_0 \rvert$ for each $x_0 \in T$, because $\sup_x \lvert \langle g, x - x_0 \rangle \rvert \le \sup_{x, y} \langle g, x - y \rangle$.

This inequality contains several results of the volume, up to the constant.

- *Singular values.* For $T = S^{n-1}$ all singular values of $A$ lie between $\sqrt m - CK^2(\sqrt n + u)$ and $\sqrt m + CK^2(\sqrt n + u)$, with an exception of probability at most $2e^{-u^2}$.
- *Finite sets.* For $T = \{ (p - q)/\lvert p - q \rvert \}$ with $N$ points $p \ne q$ we have $W \le C\sqrt{\log N}$. So $\frac{1}{\sqrt m} A$ keeps all distances up to the factor $1 \pm \varepsilon$ for $m \ge C K^4 \varepsilon^{-2} \log N$. This is @cor:cms-few-dimensions for sub-Gaussian matrices.
- *Escape.* If $T \subseteq S^{n-1}$ and $\sqrt m > CK^2(W + u)$, then no $x \in T$ has $Ax = 0$, with the same exception. This is the theorem of Gordon with other constants (@exr:gnc-escape).

## The covariance and the effective rank

Section 11.4 states a bound for the sample covariance in which the dimension is replaced by the effective rank $r(\Sigma) = \operatorname{tr} \Sigma / \lVert \Sigma \rVert$. Now we can prove it. The set $T$ is an ellipsoid.

::: theorem thm:gnc-effective-rank (Covariance with the effective rank) {lean="none: it rests on thm:gnc-deviation"}
Let $X$ be a random vector in $\mathbb{R}^n$ with $\Sigma = \mathbb{E} XX^{\mathsf T} \ne 0$ and
$$ \lVert \langle X, x \rangle \rVert_{\psi_2} \le K \, \langle \Sigma x, x \rangle^{1/2} \qquad (x \in \mathbb{R}^n) , $$ {#eq:gnc-relative}
let $X_1, \ldots, X_N$ be independent copies of $X$ and $\Sigma_N = \frac1N \sum_{i \le N} X_i X_i^{\mathsf T}$. Then with $r = r(\Sigma)$
$$ \mathbb{E} \lVert \Sigma_N - \Sigma \rVert \le C K^4 \Big( \sqrt{\frac rN} + \frac rN \Big) \lVert \Sigma \rVert . $$ {#eq:gnc-effective-rank}
:::

::: proof
*Isotropic rows.* Let $p$ be the rank of $\Sigma$. Write $\Sigma = U \Lambda U^{\mathsf T}$, where $\Lambda$ is a diagonal $p \times p$ matrix with positive entries and $U$ is an $n \times p$ matrix with $U^{\mathsf T} U = I$. For $x \perp U\mathbb{R}^p$ we have $\mathbb{E} \langle X, x \rangle^2 = 0$. So $X \in U \mathbb{R}^p$ almost surely, and $X_i = U \Lambda^{1/2} Z_i$ with $Z_i = \Lambda^{-1/2} U^{\mathsf T} X_i \in \mathbb{R}^p$. Here $\mathbb{E} Z_i Z_i^{\mathsf T} = I$. For $z \in \mathbb{R}^p$ put $x = U \Lambda^{-1/2} z$. Then $\langle Z_i, z \rangle = \langle X_i, x \rangle$ and $\langle \Sigma x, x \rangle = \lvert z \rvert^2$. So @eq:gnc-relative is the hypothesis of @lem:gnc-increments for the $N \times p$ matrix $A$ with the rows $Z_i$.

*The set.* For a unit vector $x \in \mathbb{R}^n$ let $z = \Lambda^{1/2} U^{\mathsf T} x$. Then
$$ \langle \Sigma_N x, x \rangle = \frac1N \sum_{i \le N} \langle X_i, x \rangle^2 = \frac1N \lvert Az \rvert^2 , \qquad \langle \Sigma x, x \rangle = \lvert z \rvert^2 \le \lVert \Sigma \rVert . $$
Let $T$ be the set of these $z$, and let $D = \sup_{z \in T} \big\lvert \lvert Az \rvert - \sqrt N \lvert z \rvert \big\rvert$. From $\alpha^2 - \beta^2 = (\alpha - \beta)(\alpha - \beta + 2 \beta)$ with $\alpha = \lvert Az \rvert$ and $\beta = \sqrt N \lvert z \rvert$ we get
$$ \lVert \Sigma_N - \Sigma \rVert = \sup_{\lvert x \rvert = 1} \big\lvert \langle (\Sigma_N - \Sigma) x, x \rangle \big\rvert \le \frac1N \big( D^2 + 2 \sqrt N \, \lVert \Sigma \rVert^{1/2} D \big) . $$

*The width.* Let $g$ be a standard Gaussian vector in $\mathbb{R}^p$. Then
$$ W = \mathbb{E} \sup_{\lvert x \rvert = 1} \lvert \langle U \Lambda^{1/2} g, x \rangle \rvert = \mathbb{E} \lvert U \Lambda^{1/2} g \rvert \le ( \operatorname{tr} \Sigma )^{1/2} = \big( r \, \lVert \Sigma \rVert \big)^{1/2} . $$
By @thm:gnc-deviation $\mathbb{E} D^2 \le CK^4 r \lVert \Sigma \rVert$ and $\mathbb{E} D \le C K^2 (r \lVert \Sigma \rVert)^{1/2}$. Put this into the bound for the norm. The two terms are at most $CK^4 \frac rN \lVert \Sigma \rVert$ and $CK^2 \sqrt{\frac rN} \, \lVert \Sigma \rVert$, and $K \ge 1$.
:::

A net of the sphere cannot give this bound, because its size depends on $n$. The set $T$ is thin in most directions, and $\gamma_2$ sees this. The entropy integral is too large for the same set (@prop:gnc-ellipsoid).

::: check chk:gnc-deviation
1. Where does the proof of @lem:gnc-increments use that $x$ and $y$ have the same length?
2. Which step of the proof of @thm:gnc-deviation fails with @thm:chn-dudley in place of @thm:gnc-upper?
3. Let $\Sigma = I$ in @thm:gnc-effective-rank. What is $r$, and how many samples give an error of at most $\frac{1}{10}$?
:::
