---
title: The space H(U)
---

Montel's theorem is a statement about compact sets of holomorphic functions, so we first need a metric on the functions of an open set. Chapter 4 used locally uniform convergence: uniform convergence on each compact subset (@def:cif-locally-uniform). This section finds a metric whose convergent sequences are exactly the locally uniformly convergent ones. Throughout, $U \subseteq \mathbb{C}$ is open, $C(U)$ is the set of continuous functions $U \to \mathbb{C}$, and $H(U) \subseteq C(U)$ is the set of holomorphic functions on $U$. For a compact set $K$ and a function $f$ on $K$ we write $\lVert f \rVert_K = \max_{z \in K} |f(z)|$.

## Exhaustions

::: definition def:rmt-exhaustion (Exhaustion by compact sets)
An *exhaustion* of the open set $U$ is a sequence of compact sets $K_1, K_2, \dots$ with union $U$ such that each $K_n$ lies in the interior of $K_{n+1}$.
:::

::: lean def:rmt-exhaustion
:::

Every open set $U \ne \mathbb{C}$ has an exhaustion. Put
$$ K_n = \{ z \in \mathbb{C} : |z| \le n , \ \operatorname{dist}(z, \mathbb{C} \setminus U) \ge 1/n \} . $$ {#eq:rmt-exhaustion}
The distance to the closed set $\mathbb{C} \setminus U$ is a continuous function of $z$, so $K_n$ is closed. It is bounded, so it is compact (@thm:cpt-heine-borel), and it lies in $U$. The set $\{ |z| < n + 1 , \ \operatorname{dist}(z, \mathbb{C} \setminus U) > 1/(n + 1) \}$ is open, contains $K_n$ and lies in $K_{n+1}$. Each $z \in U$ has a positive distance to $\mathbb{C} \setminus U$, so $z \in K_n$ for large $n$. For $U = \mathbb{C}$ take $K_n = \bar D(0, n)$. @fig:rmt-exhaustion shows the sets for the slit plane.

::: figure fig:rmt-exhaustion {fig=n5-rmt-exhaustion width=0.5}
The sets $K_2$, $K_3$ and $K_5$ of @eq:rmt-exhaustion for the slit plane $U = \mathbb{C} \setminus (-\infty, 0]$. Each one is a closed disc with a channel along the ray and a small disc about $0$ removed.
:::

An exhaustion catches every compact set. If $K \subseteq U$ is compact, then the interiors of the sets $K_n$ form an open cover of $K$, which has a finite subcover. The interiors increase, so $K$ lies in the interior of one $K_n$.

## The metric

::: proposition prop:rmt-metric (The metric of locally uniform convergence) {lean="none: needs the comparison of the metric of an exhaustion with locally uniform convergence; the proof is long"}
Let $(K_n)$ be an exhaustion of $U$. For $f, g \in C(U)$ put
$$ \rho(f, g) = \sum_{n = 1}^{\infty} 2^{-n} \min \big( 1, \lVert f - g \rVert_{K_n} \big) . $$ {#eq:rmt-metric}
Then $\rho$ is a metric on $C(U)$, and $\rho(f_k, f) \to 0$ exactly when $f_k \to f$ locally uniformly on $U$.
:::

::: proof
The series converges, since its terms are at most $2^{-n}$. If $\rho(f, g) = 0$, then $f = g$ on each $K_n$, so on $U$. Symmetry is clear. For the triangle inequality, note that $\min(1, s + t) \le \min(1, s) + \min(1, t)$ for $s, t \ge 0$, and apply it to each term.

Suppose that $f_k \to f$ locally uniformly. Let $\varepsilon > 0$ and choose $N$ with $2^{-N} < \varepsilon/2$. The terms with $n > N$ add up to less than $\varepsilon/2$. Each of the first $N$ terms tends to $0$, since $K_n$ is compact. So $\rho(f_k, f) < \varepsilon$ for large $k$.

Conversely, suppose $\rho(f_k, f) \to 0$, and let $K \subseteq U$ be compact. Then $K \subseteq K_n$ for some $n$, and $2^{-n} \min(1, \lVert f_k - f \rVert_{K_n}) \le \rho(f_k, f)$. So $\lVert f_k - f \rVert_K \le \lVert f_k - f \rVert_{K_n} \to 0$.
:::

The metric depends on the exhaustion, but by @prop:rmt-metric its convergent sequences do not. So all these metrics have the same closed sets and the same compact sets. From now on $C(U)$ and $H(U)$ carry such a metric.

::: theorem thm:rmt-complete (Completeness)
The metric space $C(U)$ is complete, and $H(U)$ is a closed subset. So $H(U)$ is complete as well.
:::

::: proof
Let $(f_k)$ be a Cauchy sequence for $\rho$. For each $n$ and each $\varepsilon \in (0, 1)$ there is $N$ with $\rho(f_k, f_l) < 2^{-n} \varepsilon$ for $k, l \ge N$, and then $\lVert f_k - f_l \rVert_{K_n} < \varepsilon$. So the restrictions to $K_n$ form a Cauchy sequence for the max norm. For each $z \in U$ the numbers $f_k(z)$ form a Cauchy sequence, with a limit $f(z)$. Letting $l \to \infty$ in $\lVert f_k - f_l \rVert_{K_n} < \varepsilon$ gives $\lVert f_k - f \rVert_{K_n} \le \varepsilon$ for $k \ge N$. So $f_k \to f$ uniformly on each $K_n$. Each point of $U$ lies in the interior of some $K_n$, where $f$ is a uniform limit of continuous functions, so $f$ is continuous. Every compact set lies in some $K_n$, so $f_k \to f$ locally uniformly, and $\rho(f_k, f) \to 0$ by @prop:rmt-metric. So $C(U)$ is complete (@def:cmpl-complete).

If $f_k \in H(U)$ and $f_k \to f$ in $C(U)$, then $f$ is holomorphic by Weierstrass's theorem (@thm:cif-weierstrass). So $H(U)$ is closed, and a closed subset of a complete space is complete.
:::

::: lean thm:rmt-complete
:::

By the same theorem of Weierstrass, the map $f \mapsto f'$ is continuous from $H(U)$ to $H(U)$: if $f_k \to f$ locally uniformly, then $f_k' \to f'$ locally uniformly. In particular $f \mapsto f'(a)$ is a continuous function on $H(U)$ for each $a \in U$. The proof of the mapping theorem will maximize $|f'(a)|$ over a set of functions, and this continuity is the first half of what it needs. The second half is compactness, the subject of the next section.

::: check chk:rmt-space
Let $U = \mathbb{D}$ and $K_n = \bar D(0, 1 - 1/(n + 1))$. Compute $\rho(z^m, 0)$ to within $2^{-10}$ for $m = 1$ and decide whether $\rho(z^m, 0) \to 0$ as $m \to \infty$.
:::

