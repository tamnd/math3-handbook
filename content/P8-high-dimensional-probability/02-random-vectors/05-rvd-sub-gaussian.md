---
title: Sub-Gaussian vectors
---

Isotropy says that all projections of a vector have the same second moment. The next step asks for the same control of their tails.

::: definition def:rvd-sub-gaussian (Sub-Gaussian vector) {lean="none: the sub-Gaussian norm is not in Mathlib"}
The sub-Gaussian norm of a random vector $X$ in $\mathbb{R}^n$ is
$$ \lVert X \rVert_{\psi_2} = \sup_{\lvert x \rvert = 1} \big\lVert \langle X, x \rangle \big\rVert_{\psi_2} . $$ {#eq:rvd-psi2}
The vector $X$ is a **sub-Gaussian vector** if this norm is finite.
:::

By homogeneity $\lVert \langle X, x \rangle \rVert_{\psi_2} \le \lVert X \rVert_{\psi_2} \lvert x \rvert$ for every $x$. Whether the norm is finite is not the interesting question. If each coordinate is sub-Gaussian with a norm of at most $K$, then the triangle inequality (@prop:sgv-norm) and the inequality of Cauchy and Schwarz give
$$ \big\lVert \langle X, x \rangle \big\rVert_{\psi_2} \le \sum_{i=1}^n \lvert x_i \rvert \, \lVert X_i \rVert_{\psi_2} \le K \sqrt n \qquad (\lvert x \rvert = 1) , $$ {#eq:rvd-crude}
so every bounded vector is sub-Gaussian. The question is how the norm grows with $n$. For the Gaussian vector it does not grow: $\langle g, x \rangle$ has the law $N(0, 1)$ for each unit vector $x$, so $\lVert g \rVert_{\psi_2} = \sqrt{8/3}$ in every dimension. Independence removes the factor $\sqrt n$ in general.

::: proposition prop:rvd-product (Independent coordinates) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $X_1, \ldots, X_n$ be independent and sub-Gaussian with the mean $0$. Then
$$ \max_i \lVert X_i \rVert_{\psi_2} \le \lVert (X_1, \ldots, X_n) \rVert_{\psi_2} \le C \max_i \lVert X_i \rVert_{\psi_2} . $$
:::

::: proof
The lower bound uses the unit vectors $x = e_i$. For the upper bound let $K$ be the maximum and $\lvert x \rvert = 1$. The variables $x_i X_i$ are independent with the mean $0$, so @prop:sgv-sum gives $\lVert \sum x_i X_i \rVert_{\psi_2}^2 \le \frac{16}{3} \sum x_i^2 \lVert X_i \rVert_{\psi_2}^2 \le \frac{16}{3} K^2$. So $C = 4/\sqrt3$ is enough.
:::

For the cube of signs $\lVert \varepsilon_i \rVert_{\psi_2} = 1/\sqrt{\log 2}$, so its norm is at most $2.78$. The coordinates of a point of the sphere are not independent, because their squares have the sum $1$. There the Gaussian law helps. If $\lvert g \rvert$ were equal to $\sqrt n$, then $\sqrt n \, g/\lvert g \rvert$ would be $g$. By @thm:rvd-norm the two are close, and one can prove the next theorem in this way, with one bound for the event that $\lvert g \rvert$ is small and one for the rest. The independence of @lem:rvd-direction gives a shorter proof with a better constant: a mean over the length can only increase an exponential moment.

::: theorem thm:rvd-sphere (The sphere is sub-Gaussian) {lean="none: the sub-Gaussian norm is not in Mathlib"}
Let $\theta$ be uniform on $S^{n-1}$. Then $\lVert \sqrt n \, \theta \rVert_{\psi_2} \le C$. The constant $C = \sqrt{8/3}$, the norm of a standard Gaussian vector, is enough for every $n$. So for every unit vector $x$ and every $t \ge 0$,
$$ \mathbb{P}\big( \lvert \langle \theta, x \rangle \rvert \ge t \big) \le 2 e^{-3 n t^2 / 8} . $$ {#eq:rvd-sphere-tail}
:::

::: proof
Let $x$ be a unit vector. Let $r = \lvert g \rvert$ and $\theta = g / \lvert g \rvert$. By @lem:rvd-direction, $\theta$ is uniform on the sphere and independent of $r$. Put $s^2 = 8/3$. The variable $\langle g, x \rangle = r \langle \theta, x \rangle$ has the law $N(0, 1)$ and the norm $s$, so by @eq:sgv-attained and Tonelli's theorem
$$ 2 \ge \mathbb{E} \exp\Big( \frac{r^2 \langle \theta, x \rangle^2}{s^2} \Big) = \int_{S^{n-1}} \mathbb{E} \exp\Big( \frac{r^2 \langle \xi, x \rangle^2}{s^2} \Big) \, d\sigma_{n-1}(\xi) . $$
For a fixed $\xi$ the function $u \mapsto \exp(u \langle \xi, x \rangle^2 / s^2)$ is convex. Jensen's inequality (@prop:lsp-jensen) with $u = r^2$ and $\mathbb{E}[r^2] = n$ bounds the inner mean from below by $\exp(n \langle \xi, x \rangle^2 / s^2)$. So
$$ 2 \ge \int_{S^{n-1}} \exp\Big( \frac{n \langle \xi, x \rangle^2}{s^2} \Big) \, d\sigma_{n-1}(\xi) = \mathbb{E} \exp\Big( \frac{\langle \sqrt n \, \theta, x \rangle^2}{s^2} \Big) , $$
which says $\lVert \langle \sqrt n \, \theta, x \rangle \rVert_{\psi_2} \le s$. Markov's inequality gives @eq:rvd-sphere-tail.
:::

The constant cannot be smaller for all $n$ at once. The next section shows that $\langle \sqrt n \, \theta, x \rangle$ converges in law to $N(0, 1)$, and the norm of the limit is $\sqrt{8/3}$.

The fourth law of the gallery behaves in another way.

::: example ex:rvd-basis (A random vector of the basis)
Let $X = \sqrt n \, e_J$. For $x = e_1$ the variable $\langle X, x \rangle$ is $\sqrt n$ with the probability $\frac1n$ and $0$ otherwise. The mean of $\exp(\langle X, x \rangle^2 / s^2)$ is $1 + \frac1n (e^{n/s^2} - 1)$, and it is $2$ for $e^{n/s^2} = n + 1$. So
$$ \lVert X \rVert_{\psi_2} \ge \sqrt{\frac{n}{\log(n + 1)}} , $$ {#eq:rvd-basis-norm}
and @exr:rvd-basis-norm shows that this is an equality. For $n = 10{,}000$ the norm is $33.0$. The crude bound @eq:rvd-crude is almost reached.
:::

The reason is that the basis has few points. Let $X$ be isotropic and uniform on $N$ points of $\mathbb{R}^n$, and let $K = \lVert X \rVert_{\psi_2}$. Since $\mathbb{E} \lvert X \rvert^2 = n$, one of the points, $a$, has $\lvert a \rvert \ge \sqrt n$. The projection on the direction of $a$ gives $2 \ge \frac1N e^{\lvert a \rvert^2/K^2} \ge \frac1N e^{n/K^2}$, so
$$ N \ge \tfrac12 \, e^{n/K^2} . $$ {#eq:rvd-few-points}
A bounded norm needs exponentially many points. The cube has $2^n$ points, and the basis has $n$.

::: check chk:rvd-sub-gaussian
1. Let $X = (X_1, X_1, \ldots, X_1)$ with a random sign $X_1$. What is $\lVert X \rVert_{\psi_2}$?
2. For which $t$ does @eq:rvd-sphere-tail give a probability of at most $10^{-6}$ in dimension $1{,}000$?
3. Is the vector $\xi g$ of @ex:rvd-mixture sub-Gaussian with a norm that does not depend on $n$?
:::
