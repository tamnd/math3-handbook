---
title: The Arzelà-Ascoli theorem
---

This section finds the compact sets of $C(K)$. A compact set is closed, so many natural sets of functions miss compactness only because they are not closed. The following word covers them.

::: definition def:asc-relatively-compact (Relatively compact set)
A subset $A$ of a metric space $X$ is **relatively compact** in $X$ when its closure $\overline{A}$ is compact.
:::

::: lean def:asc-relatively-compact
:::

::: proposition prop:asc-relatively-compact (Tests for relative compactness)
Let $A$ be a subset of a metric space $X$.

1. The set $A$ is relatively compact exactly when each sequence in $A$ has a subsequence that converges in $X$.
2. If $X$ is complete, then $A$ is relatively compact exactly when it is totally bounded.
:::

::: proof
1. If $\overline{A}$ is compact, it is sequentially compact (@thm:cpt-sequential-equivalence), and a sequence in $A$ is a sequence in $\overline{A}$. Conversely, let $(y_n)$ be a sequence in $\overline{A}$. Choose $a_n \in A$ with $d(a_n, y_n) < \tfrac1n$. A subsequence $a_{n_k}$ converges to some $x \in X$, and then $y_{n_k} \to x$ as well. Since $\overline{A}$ is closed, $x \in \overline{A}$. So $\overline{A}$ is sequentially compact, and it is compact.
2. A subset of a totally bounded set is totally bounded, so a relatively compact set is totally bounded. Conversely, let $A$ be totally bounded. A finite $\varepsilon$-net of $A$ is a finite $2\varepsilon$-net of $\overline{A}$, so $\overline{A}$ is totally bounded. It is closed in the complete space $X$, so it is complete (@thm:cmpl-closed-subspace), and it is compact by @cor:cpt-closed-totally-bounded.
:::

::: lean prop:asc-relatively-compact
:::

## The diagonal argument

The proof of the main theorem first makes a subsequence converge at countably many points. The tool is the diagonal argument, which @thm:cpt-countable-product used for countable products.

::: proposition prop:asc-diagonal (Diagonal argument)
Let $D = \{ d_1, d_2, d_3, \dots \}$ be a countable set, and let $(f_n)$ be a sequence of real functions on $D$ with $\sup_n |f_n(d)| < \infty$ for each $d \in D$. Then some subsequence $(f_{n_k})$ converges at each point of $D$.
:::

::: proof
We choose infinite sets of indices $S_1 \supseteq S_2 \supseteq S_3 \supseteq \cdots$. The sequence $(f_n(d_1))$ is bounded, so by @thm:bolzano-weierstrass it converges along some infinite set $S_1$ of indices. Let $j \ge 2$, and let $S_{j-1}$ be chosen. The bounded sequence $(f_n(d_j))_{n \in S_{j-1}}$ converges along some infinite set $S_j \subseteq S_{j-1}$. Then $(f_n(d_i))_{n \in S_j}$ converges for each $i \le j$, since $S_j \subseteq S_i$.

Let $n_k$ be the $k$-th element of $S_k$. Since $S_{k+1} \subseteq S_k$, the $k$-th element of $S_k$ is at most the $k$-th element of $S_{k+1}$, which is less than its $(k+1)$-th element. So $n_k < n_{k+1}$. Fix $j$. For $k \ge j$ we have $n_k \in S_k \subseteq S_j$. So $(n_k)_{k \ge j}$ is an increasing sequence in $S_j$, and $(f_{n_k}(d_j))_{k \ge j}$ is a subsequence of a convergent sequence. It converges.
:::

@fig:asc-diagonal shows the choice. Row $k$ lists $S_k$, each row is part of the one above, and the subsequence runs down the diagonal.

::: figure fig:asc-diagonal {fig=n3-asc-diagonal width=0.75}
The diagonal argument with the sets $S_k = \{ 2^k j - 1 : j \ge 1 \}$. Along row $k$ the values converge at $d_1, \dots, d_k$. The circled $k$-th entry of row $k$ gives the indices $1, 7, 23, 63, 159, \dots$ of the diagonal subsequence. From place $k$ on, these indices lie in row $k$, so the values converge at each $d_k$.
:::

## From a dense set to all of K

Convergence at the points of a dense set says little about a general sequence. For an equicontinuous sequence it gives uniform convergence.

::: lemma lem:asc-dense-convergence (Convergence on a dense set)
Let $(f_n)$ be an equicontinuous sequence in $C(K)$ that converges at each point of a dense set $D \subseteq K$. Then $(f_n)$ converges uniformly on $K$ to a function of $C(K)$.
:::

::: proof
Let $\varepsilon > 0$. By @thm:asc-uniform-equicontinuity the sequence is uniformly equicontinuous, so there is a $\delta > 0$ with $|f_n(x) - f_n(x')| < \varepsilon/3$ for all $n$ whenever $d(x, x') < \delta$. Since $D$ is dense, the open balls $B(d, \delta)$ with $d \in D$ cover $K$, and by compactness finitely many of them do, with centres $d_1, \dots, d_m$. Choose $N$ with $|f_n(d_i) - f_k(d_i)| < \varepsilon/3$ for all $n, k \ge N$ and all $i \le m$. Let $x \in K$, and take $i$ with $d(x, d_i) < \delta$. For $n, k \ge N$,
$$ |f_n(x) - f_k(x)| \le |f_n(x) - f_n(d_i)| + |f_n(d_i) - f_k(d_i)| + |f_k(d_i) - f_k(x)| < \varepsilon . $$ {#eq:asc-three-steps}
So $(f_n)$ is a Cauchy sequence in $C(K)$. This space is complete (@thm:nsp-ck-banach), so the sequence converges in it.
:::

@fig:asc-grid-proof shows the three steps of @eq:asc-three-steps. The first and the last steps are short by equicontinuity, and the middle one is short at the finitely many points $d_i$.

::: figure fig:asc-grid-proof {fig=n3-asc-grid-proof width=0.65}
The proof of @lem:asc-dense-convergence. The intervals of radius $\delta$ about the points $d_1, \dots, d_5$ cover $[0, 1]$, as the bars below the axis show. The functions $f_n$ and $f_m$ are close at each $d_i$. At a point $x$ near $d_5$, the dashed lines join $f_n(x)$ to $f_n(d_5)$, then to $f_m(d_5)$, then to $f_m(x)$. Each step is shorter than $\varepsilon/3$.
:::

## The theorem

::: theorem thm:asc-arzela-ascoli (Arzelà-Ascoli theorem)
Let $K$ be a compact metric space and $\mathcal{F} \subseteq C(K)$. The following are equivalent.

1. $\mathcal{F}$ is relatively compact in $C(K)$.
2. $\mathcal{F}$ is bounded and equicontinuous.
3. $\mathcal{F}$ is pointwise bounded and equicontinuous.

In particular, a set of $C(K)$ is compact exactly when it is closed, bounded and equicontinuous.
:::

::: proof
Suppose 1. The compact set $\overline{\mathcal{F}}$ is bounded (@prop:cpt-closed-bounded), so $\mathcal{F}$ is bounded. Let $\varepsilon > 0$. The set $\mathcal{F}$ is totally bounded, so it has a finite $\varepsilon/3$-net $g_1, \dots, g_m$ in $C(K)$. Each $g_i$ is uniformly continuous by @thm:mcont-heine-cantor, so some $\delta > 0$ gives $|g_i(x) - g_i(x')| < \varepsilon/3$ for all $i$ whenever $d(x, x') < \delta$. For $f \in \mathcal{F}$ choose $i$ with $\lVert f - g_i \rVert_\infty < \varepsilon/3$. If $d(x, x') < \delta$, then
$$ |f(x) - f(x')| \le |f(x) - g_i(x)| + |g_i(x) - g_i(x')| + |g_i(x') - f(x')| < \varepsilon . $$
So $\mathcal{F}$ is uniformly equicontinuous, which gives 2.

A bounded set of $C(K)$ is pointwise bounded, so 2 implies 3.

Suppose 3, and let $(f_n)$ be a sequence in $\mathcal{F}$. The compact space $K$ has a countable dense set $D$ (@prop:cpt-separable). By @prop:asc-diagonal, applied to the restrictions to $D$, a subsequence converges at each point of $D$. This subsequence is equicontinuous, so it converges in $C(K)$ by @lem:asc-dense-convergence. By part 1 of @prop:asc-relatively-compact, $\mathcal{F}$ is relatively compact.

For the last claim, a compact set is closed and relatively compact. A closed set that satisfies 2 is relatively compact and equal to its closure, so it is compact.
:::

::: lean thm:asc-arzela-ascoli
:::

The proof of 1 implies 2 shows that a relatively compact set of $C(K)$ is even uniformly equicontinuous. With @prop:asc-uniform-bound, the conditions 2 and 3 are equivalent directly. The theorem and its proof hold for maps $K \to \mathbb{R}^m$, with the norm $\lVert f \rVert_\infty = \max_{x \in K} |f(x)|$ for a norm $|\cdot|$ on $\mathbb{R}^m$. The only change is that @prop:asc-diagonal uses @prop:cpt-rm-sequential in place of @thm:bolzano-weierstrass.

::: example ex:asc-compact-sets (Compact sets of functions)
1. Let $L, R \ge 0$. The set of the $f \in C[a, b]$ with $|f(a)| \le R$ and $|f(x) - f(x')| \le L|x - x'|$ for all $x, x'$ is compact. It is equicontinuous by @prop:asc-lipschitz-family, and bounded since $|f(x)| \le R + L(b - a)$. It is closed, since uniform limits keep both inequalities.
2. The set of the $f \in C^1[0, 1]$ with $|f| \le 1$ and $|f'| \le 1$ is relatively compact, by part 1 with $L = R = 1$. It is not closed. The functions $f_n(x) = \sqrt{(x - \frac12)^2 + n^{-2}}$ lie in it for $n \ge 2$, and they converge uniformly to $|x - \tfrac12|$, which has no derivative at $\tfrac12$.
3. The closed unit ball of $C[0, 1]$ is closed and bounded but not equicontinuous, since it contains the functions $x^n$ (@ex:asc-equicontinuous). So it is not compact, as @cor:nsp-compact-ball says.
:::

@fig:asc-opening in the chapter introduction shows both cases. The functions $\sin(nx)$ have no common $\delta$, and no subsequence converges uniformly. The functions $\sin(x + n)$ have slopes at most $1$, so a subsequence converges, as the theorem says.

::: pitfall
The theorem needs a compact space $K$. On $\mathbb{R}$, let $f$ be a continuous function that vanishes outside $[0, 1]$ and has $f(\tfrac12) = 1$, with slopes at most $2$. Its translates $f_n(x) = f(x - 2n)$ form a bounded and uniformly equicontinuous family in the space $C_b(\mathbb{R})$ of @thm:nsp-ck-banach. But $\lVert f_n - f_m \rVert_\infty = 1$ for $n \ne m$, so no subsequence converges uniformly. The bumps escape to infinity, and no finite set of points controls them.
:::

::: check chk:asc-theorem
1. Is the set $\{ \sin(x + c) : c \in \mathbb{R} \}$ compact in $C[0, 2\pi]$?
2. Is the set $\{ \sin(cx) : c \in \mathbb{R} \}$ relatively compact in $C[0, 1]$?
3. In the proof of @lem:asc-dense-convergence, where does it matter that the set $\{ d_1, \dots, d_m \}$ is finite?
:::
