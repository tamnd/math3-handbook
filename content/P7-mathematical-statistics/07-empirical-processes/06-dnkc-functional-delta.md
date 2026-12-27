---
title: Functions of a whole distribution function
---

A median, a trimmed mean and the whole quantile function are maps of a distribution function. In this section $F$ is a distribution function, not an envelope, and $\varphi$ is a map. If $\varphi$ has a derivative at $F$ in the right sense, then the limit law of $\varphi(F_n)$ follows from that of $F_n$.

## Maps that change with $n$

::: lemma lem:dnkc-extended-mapping (Extended mapping theorem) {lean="none: Mathlib has the mapping theorem for one map and Borel laws"}
Let $\mathbb{D}$ and $\mathbb{E}$ be metric spaces, and let $g_n : \mathbb{D}_n \to \mathbb{E}$ and $g : \mathbb{D}_0 \to \mathbb{E}$ be maps on subsets of $\mathbb{D}$. Suppose that $g_{n_j}(z_j) \to g(z)$ whenever $n_1 < n_2 < \cdots$, $z_j \in \mathbb{D}_{n_j}$ and $z_j \to z \in \mathbb{D}_0$. Let $X_n$ have its values in $\mathbb{D}_n$, let $X_n \Rightarrow X$ with all values of $X$ in $\mathbb{D}_0$, and let $g(X)$ be a random element. Then $g_n(X_n) \Rightarrow g(X)$.
:::

::: proof
Let $C \subseteq \mathbb{E}$ be closed, and let $B_k$ be the closure of $\bigcup_{m \ge k} g_m^{-1}(C)$. Let $z \in \mathbb{D}_0$ lie in all $B_k$. Then we find $n_1 < n_2 < \cdots$ and $z_j \in g_{n_j}^{-1}(C)$ with a distance below $\frac1j$ from $z$. So $g(z) = \lim_j g_{n_j}(z_j) \in C$. For $n \ge k$ the event $g_n(X_n) \in C$ gives $X_n \in B_k$. By @lem:dnkc-portmanteau $\limsup_n P^*(g_n(X_n) \in C) \le P(X \in B_k)$ for each $k$. For $k \to \infty$ the right side goes to $P(X \in \bigcap_k B_k) \le P(g(X) \in C)$. The lemma gives $g_n(X_n) \Rightarrow g(X)$.
:::

::: definition def:dnkc-hadamard (Hadamard derivative) {lean="none: Mathlib has Frechet and Gateaux derivatives only"}
Let $\mathbb{D}$ and $\mathbb{E}$ be normed spaces, let $\varphi : \mathbb{D}_\varphi \to \mathbb{E}$ be a map on a subset of $\mathbb{D}$, let $\theta \in \mathbb{D}_\varphi$, and let $\mathbb{D}_0$ be a linear subspace of $\mathbb{D}$. A continuous linear map $\varphi_\theta' : \mathbb{D} \to \mathbb{E}$ is a **Hadamard derivative** of $\varphi$ at $\theta$ *tangentially to* $\mathbb{D}_0$ if
$$ \frac{\varphi(\theta + t_j h_j) - \varphi(\theta)}{t_j} \to \varphi_\theta'(h) $$ {#eq:dnkc-hadamard}
for all $t_j > 0$ with $t_j \to 0$ and all $h_j \to h \in \mathbb{D}_0$ with $\theta + t_j h_j \in \mathbb{D}_\varphi$.
:::

The directions $h_j$ may change with $j$, and only their limit must lie in $\mathbb{D}_0$. This fits the empirical process: its paths have jumps, but its limit is continuous.

::: theorem thm:dnkc-functional-delta (Functional delta method) {lean="none: it rests on weak convergence in spaces of bounded functions"}
Let $\varphi$ have the Hadamard derivative $\varphi_\theta'$ at $\theta$ tangentially to $\mathbb{D}_0$. Let $T_n$ have its values in $\mathbb{D}_\varphi$, let $r_n \to \infty$ and $r_n (T_n - \theta) \Rightarrow X$, with all values of $X$ in $\mathbb{D}_0$. Then
$$ r_n \big( \varphi(T_n) - \varphi(\theta) \big) \Rightarrow \varphi_\theta'(X) , $$
and $r_n ( \varphi(T_n) - \varphi(\theta) ) - \varphi_\theta' ( r_n(T_n - \theta) ) \to 0$ in outer probability.
:::

::: proof
Let $\mathbb{D}_n = \{ h : \theta + h/r_n \in \mathbb{D}_\varphi \}$ and $g_n(h) = r_n ( \varphi(\theta + h/r_n) - \varphi(\theta) )$ on $\mathbb{D}_n$. By @eq:dnkc-hadamard with $t_j = 1/r_{n_j}$ we have $g_{n_j}(h_j) \to \varphi_\theta'(h)$ for $h_j \to h \in \mathbb{D}_0$. The map $\varphi_\theta'$ is continuous, so $\varphi_\theta'(X)$ is a random element. @lem:dnkc-extended-mapping for $X_n = r_n (T_n - \theta)$ gives the first claim. The maps $g_n - \varphi_\theta'$ satisfy its hypothesis with the limit $g = 0$. So their values at $X_n$ converge weakly to $0$, and by @lem:dnkc-portmanteau in outer probability.
:::

This step from $T_n$ to $\varphi(T_n)$ is the **functional delta method**.

## Quantiles

Let $G^{-1}(u) = \inf \{ y : G(y) \ge u \}$ for a distribution function $G$ and $0 < u < 1$. Then $G^{-1}(u) \le y$ holds exactly if $G(y) \ge u$.

::: lemma lem:dnkc-quantile (The derivative of the quantile map) {lean="none: Mathlib has no quantile map with a derivative"}
Let $0 < a < b < 1$. Let $F$ be a distribution function with a continuous and positive derivative $f$ on an open interval $I$ that contains $[F^{-1}(a), F^{-1}(b)]$. Let $\mathbb{D}_\varphi \subset \ell^\infty(\mathbb{R})$ be the set of all distribution functions, and let $\varphi(G) \in \ell^\infty([a, b])$ be the function $u \mapsto G^{-1}(u)$. Let $\mathbb{D}_0$ hold the functions in $\ell^\infty(\mathbb{R})$ that are continuous at each point of $[F^{-1}(a), F^{-1}(b)]$. Then $\varphi$ has at $F$ tangentially to $\mathbb{D}_0$ the Hadamard derivative
$$ \varphi_F'(h)(u) = - \frac{h(F^{-1}(u))}{f(F^{-1}(u))} . $$ {#eq:dnkc-quantile-derivative}
:::

::: proof
Let $G_j = F + t_j h_j$ be distribution functions with $t_j \to 0$, $t_j > 0$ and $h_j \to h \in \mathbb{D}_0$. Let $q = F^{-1}$ and $q_j = G_j^{-1}$ on $[a, b]$, and let $M > 0$ be a bound for all $\lVert h_j \rVert$. Choose $\eta > 0$ with $L = [q(a) - \eta, q(b) + \eta] \subset I$, and let $c > 0$ be the least value of $f$ on $L$. Then $F(q(u)) = u$.

*The error has the order $t_j$.* Let $s = 2 M t_j / c$, and let $j$ be so large that $s \le \eta$. Then
$$ G_j(q(u) - s) \le u - c s + M t_j < u , \qquad G_j(q(u) + s) \ge u + c s - M t_j \ge u . $$
So $\lvert q_j(u) - q(u) \rvert \le 2 M t_j / c$ for all $u \in [a, b]$.

*The derivative.* By the definition of $q_j$
$$ G_j \big( q_j(u) - t_j^2 \big) < u \le G_j \big( q_j(u) \big) . $$ {#eq:dnkc-squeeze}
Let $y$ be $q_j(u)$ or $q_j(u) - t_j^2$. Then $y - q(u) = O(t_j)$ uniformly in $u$. Since $f$ is uniformly continuous on $L$, we get $F(y) = u + f(q(u)) (y - q(u)) + o(t_j)$. Since $h$ is continuous at each point of the compact set $[q(a), q(b)]$ and $h_j \to h$ uniformly, $h_j(y) = h(q(u)) + o(1)$. Both errors are uniform in $u$. So
$$ G_j(y) = u + f(q(u)) \, (q_j(u) - q(u)) + t_j h(q(u)) + o(t_j) $$
for both choices of $y$. By @eq:dnkc-squeeze this is at least $u$ for one choice and less than $u$ for the other one. Hence $f(q(u)) (q_j(u) - q(u)) / t_j + h(q(u)) \to 0$ uniformly in $u$. Divide by $f(q(u)) \ge c$.
:::

::: theorem thm:dnkc-quantile-process (The quantile process) {lean="none: it rests on thm:dnkc-functional-delta"}
Let $F$, $a$ and $b$ be as in @lem:dnkc-quantile, and let $F_n$ be the empirical distribution function of independent data with the distribution function $F$. Then in $\ell^\infty([a, b])$
$$ \sqrt n \, \big( F_n^{-1}(u) - F^{-1}(u) \big) \Rightarrow - \frac{B(u)}{f(F^{-1}(u))} , $$ {#eq:dnkc-quantile-process}
where $B$ is a Brownian bridge. The limit is Gaussian with the mean $0$ and the covariance $\frac{\min(s, t) - s t}{f(F^{-1}(s)) \, f(F^{-1}(t))}$.
:::

::: proof
By @eq:dnkc-donsker-line $\sqrt n \, (F_n - F) \Rightarrow B \circ F$. The function $F$ is continuous on $I$, so all paths of $B \circ F$ lie in $\mathbb{D}_0$. @thm:dnkc-functional-delta and @lem:dnkc-quantile give the limit $\varphi_F'(B \circ F)(u) = - B(F(F^{-1}(u))) / f(F^{-1}(u))$, and $F(F^{-1}(u)) = u$. The covariance of $B$ is $\min(s, t) - st$.
:::

The process on the left of @eq:dnkc-quantile-process is the **quantile process** (@fig:dnkc-quantile-process). Near $u = 0$ and $u = 1$ the density $f$ may go to $0$, so we stay on $[a, b]$.

::: figure fig:dnkc-quantile-process {fig=p7-dnkc-quantile-process width=0.85}
The quantile process of $200$ simulated values from $N(0, 1)$ on $[0.1, 0.9]$ (steps), and the linear term $-\sqrt n \, (F_n - F)(F^{-1}(u)) / f(F^{-1}(u))$ for the same data (thin curve). The dashed curves are at $\pm 1.96$ times the standard deviation of the limit.
:::

::: example ex:dnkc-median (The median as a map)
Let $m = F^{-1}(\frac12)$. The derivative of the median is $h \mapsto -h(m)/f(m)$, the value of @eq:dnkc-quantile-derivative at $u = \frac12$. Let $F = \Phi$, and move the share $t$ of the mass to the point $5$. Then $h = \mathbf{1}_{[5, \infty)} - \Phi$ and $h(0) = -\frac12$, so the median moves by about $t \sqrt{\pi/2}$. For $t = 0.1$ this is $0.1253$, and the exact move is $\Phi^{-1}(0.5/0.9) = 0.1397$. For data from $N(0, 1)$ the limit law of $\sqrt n$ times the median is that of $-B(\frac12) \sqrt{2\pi}$, with the variance $\frac\pi2$.
:::

A trimmed mean is an integral of $F^{-1}$ over $[\alpha, 1 - \alpha]$, a continuous linear map of the quantile function. So its limit law follows too (@exr:dnkc-trimmed-mean).

::: example ex:dnkc-roc (The area under a ROC curve)
Let the scores $X_1, \ldots, X_n$ of one group and $Y_1, \ldots, Y_m$ of another be independent, with continuous distribution functions $F$ and $G$. The area under the ROC curve is $\theta = P(X < Y) = \int F \, dG$, and its estimate $\hat\theta = \int F_n \, dG_m$ is the share of the pairs with $X_i \le Y_j$. Since $\int F \, d(G_m - G) = - \int (G_m - G) \, dF$, we have
$$ \hat\theta - \theta = \int (F_n - F) \, dG - \int (G_m - G) \, dF + R , \quad R = \int (F_n - F) \, d(G_m - G) . $$
Here $R$ is the mean of the $nm$ variables $\mathbf{1}\{X_i \le Y_j\} - F(Y_j) + G(X_i) - 1 + \theta$. Each has the mean $0$ given $X_i$ and also given $Y_j$, so they are uncorrelated. Their absolute values are at most $2$, so $E R^2 \le \frac{4}{nm}$. Let $n, m \to \infty$ with $\frac{n}{n+m} \to \lambda$. The other two terms are continuous linear maps of the two independent processes, so by @cor:dnkc-slutsky and @prop:dnkc-mapping
$$ \sqrt{\tfrac{nm}{n+m}} \, ( \hat\theta - \theta ) \Rightarrow \sqrt{1 - \lambda} \int B(F) \, dG - \sqrt\lambda \int B'(G) \, dF $$
with independent bridges $B$ and $B'$. Since $\int F_n \, dG$ is the mean of the $1 - G(X_i)$ and $\int G_m \, dF$ that of the $1 - F(Y_j)$, the limit has the variance $(1 - \lambda) \operatorname{Var} G(X) + \lambda \operatorname{Var} F(Y)$, as in Section 6.5.
:::

## The bootstrap

Let $P_n^*$ be the empirical law of $n$ independent draws from $P_n$, and let $G_n^* f = \sqrt n \, (P_n^* f - P_n f)$.

::: theorem thm:dnkc-bootstrap (Bootstrap of a Donsker class, stated) {lean="none: Mathlib has no bootstrap"}
1. Let $\mathcal{F}$ be a Donsker class for $P$, as in @def:dnkc-donsker. Then for almost every sequence of data $X_1, X_2, \ldots$, held fixed, $G_n^* \Rightarrow G_P$ in $\ell^\infty(\mathcal{F})$.
2. Let $\varphi$ be as in @thm:dnkc-functional-delta, with $r_n = \sqrt n$, and let $T_n^*$ be the copy of $T_n$ from the draws. If given the data $\sqrt n \, (T_n^* - T_n)$ has the same limit law as $\sqrt n \, (T_n - \theta)$, in probability, then so do $\sqrt n \, (\varphi(T_n^*) - \varphi(T_n))$ and $\sqrt n \, (\varphi(T_n) - \varphi(\theta))$.
:::

Part 1 is a theorem of Giné and Zinn, who also show a converse [@ginezinn1990]. For part 2 see [@gill1989; @beutnerzahle2016]. We do not prove them. Together with @lem:dnkc-quantile they say that the bootstrap gives the right limit law for quantiles and trimmed means.

::: check chk:dnkc-functional-delta
1. In @eq:dnkc-hadamard, why is it not enough to take $h_j = h$ for all $j$?
2. Where does the proof of @lem:dnkc-quantile use that $h$ is continuous on $[q(a), q(b)]$?
3. Find the variance of the limit of $\sqrt n \, (F_n^{-1}(\frac12) - \frac12)$ for uniform data on $[0, 1]$.
:::
