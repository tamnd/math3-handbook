---
title: "Link: the Kolmogorov-Smirnov test"
---

This section explains a limit law that P2 uses. The rest of the chapter does not depend on it.

## The largest gap of an empirical distribution function {#sec:dnsk-largest-gap link=P2}

Let $U_1, \ldots, U_n$ be independent and uniform on $[0, 1]$, with the empirical distribution function $F_n(t) = \frac1n \#\{i : U_i \le t\}$. For fixed $t$ the number $n F_n(t)$ is binomial. So $\sqrt n (F_n(t) - t)$ tends in law to $N(0, t (1 - t))$, which is the law of a [[brownian-bridge|Brownian bridge]] at the time $t$. At several times the limit is the vector of the bridge, by the central limit theorem for the vectors of the indicators $\mathbf{1}\{U_i \le t_j\}$, whose covariances are $\min(s, t) - st$. As in @thm:dnsk-donsker the whole path converges (@fig:dnsk-bridge).

The function $F_n$ has jumps, so it is not in $C[0, 1]$. Let $U_{(1)} \le \cdots \le U_{(n)}$ be the points in order, and let $G_n$ be the polygon through $(0, 0)$, the points $(U_{(i)}, \frac{i}{n+1})$ and $(1, 1)$. Almost surely the $U_{(i)}$ are different, and then $\lvert F_n - G_n \rvert \le \frac1n$. So $G_n$ has the same limits.

::: proposition prop:dnsk-empirical (The uniform empirical process) {lean="none: the proof rests on the Donsker invariance principle, which is not in Lean yet"}
Let $X$ be a Brownian bridge. Then $\sqrt n (G_n(t) - t)_{0 \le t \le 1} \Rightarrow X$ on $C[0, 1]$. Hence for the Kolmogorov-Smirnov statistic $D_n = \sup_t \lvert F_n(t) - t \rvert$ we have $\sqrt n \, D_n \Rightarrow \max_t \lvert X_t \rvert$.
:::

We state the first part without proof [@billingsley1999]. The usual proof works in the space $D[0, 1]$ of the paths with jumps. The second part follows by the mapping theorem, since $\lvert \sqrt n D_n - \max_t \sqrt n \lvert G_n(t) - t \rvert \rvert \le \frac{1}{\sqrt n}$. It also has a proof from @thm:dnsk-donsker for exponential steps (@exr:dnsk-exponential-ks).

P2 states that $\mathbb{P}(\sqrt n \, D_n \le a)$ tends to Kolmogorov's function $K(a)$ (@eq:perm-kolmogorov). So we can now say what $K$ is: the distribution function of the largest absolute value of a Brownian bridge,
$$ \mathbb{P}\big(\max_{t \le 1} \lvert X_t \rvert \le a\big) = K(a) = 1 - 2 \sum_{k \ge 1} (-1)^{k-1} e^{-2 k^2 a^2} , \qquad a > 0 . $$ {#eq:dnsk-kolmogorov}
The gap on one side is simpler. By @ex:ctm-bridge the limit of $\mathbb{P}(\sqrt n \sup_t (F_n(t) - t) \ge a)$ is $e^{-2 a^2}$. For large $a$ the first term $2 e^{-2 a^2}$ is nearly all of $1 - K(a)$, one $e^{-2 a^2}$ for each side.

::: figure fig:dnsk-bridge {fig=p4-dnsk-bridge width=1.0 panels=2}
(a) The process $\sqrt n (F_n(t) - t)$ for $n = 1000$ simulated uniform points. (b) A simulated Brownian bridge on a grid with $1000$ steps. The numpy seed is $17$. The dotted lines are at $\pm 1.358$, and a path of the bridge leaves the strip between them with the probability $0.05$.
:::

::: example ex:dnsk-quakes (The times of large earthquakes)
The catalogue of @ex:ppp-quiet-months has $457$ earthquakes in the $30$ years from $1990$ to $2019$. If they form a homogeneous Poisson process, then given their number the times are independent and uniform on the $30$ years (@prop:ppp-conditional). Rescale the $30$ years to $[0, 1]$. The largest gap between $F_n$ and the diagonal is $D_n = 0.03028$. So $\sqrt n \, D_n = 0.647$, and $1 - K(0.647) = 0.80$. The test does not reject the constant rate. It looks at the long run of the record. It does not see that some earthquakes come in pairs within a day, as Chapter 5 found.
:::

## Parameters from the same data {#sec:dnsk-fitted link=P2}

The limit holds for a law that is fixed before the data are seen. If we fit the parameters to the data, the path $F_n$ is compared with a curve that follows it. The process then has another limit, which is not the bridge, and the limit law of the largest gap is not $K$. This is @pit:perm-ks-estimated in the language of paths.

The Go test draws $20000$ samples of $100$ standard normal numbers with seed $5$. With the true mean and variance, $\sqrt n \, D_n$ is above $1.358$ in a fraction $0.0428$ of the samples. With the mean and the variance of the sample the fraction is $0.00015$, and $95$ percent of the values are below $0.894$. So a test with the table of $K$ almost never rejects here.
