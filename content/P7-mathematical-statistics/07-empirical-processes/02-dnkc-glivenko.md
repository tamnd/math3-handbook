---
title: Uniform laws of large numbers
---

By the strong law $P_n f \to P f$ almost surely for each single $f$ with $P \lvert f \rvert < \infty$. When does this hold uniformly over a class of functions?

## The classes

Let $\mathcal{F}$ be a nonempty class of measurable functions on the sample space $S$. An **envelope of a class** $\mathcal{F}$ is a measurable $F : S \to [0, \infty)$ with $\lvert f \rvert \le F$ for all $f \in \mathcal{F}$. For a function $z$ on $\mathcal{F}$ we write $\lVert z \rVert_{\mathcal{F}} = \sup_{f \in \mathcal{F}} \lvert z(f) \rvert$, so $\lVert P_n - P \rVert_{\mathcal{F}} = \sup_f \lvert P_n f - P f \rvert$.

A supremum of uncountably many variables need not be measurable. As in Section 9.1 of P8 we use the *rule for suprema*: there is a countable $\mathcal{F}_0 \subseteq \mathcal{F}$ such that each $f \in \mathcal{F}$ is the limit at every point of a sequence from $\mathcal{F}_0$, and there is an envelope $F$ with $P F < \infty$. Then every supremum over $\mathcal{F}$ is one over $\mathcal{F}_0$. The proofs make new classes from $\mathcal{F}$, and they follow the rule too:

- The functions $f \mathbf{1}\{F \le M\}$, the differences $f - g$, and, if $P F^2 < \infty$, the squares $(f - g)^2$ with the envelope $4F^2$: take $f$ and $g$ from $\mathcal{F}_0$.
- The differences with $P (f - g)^2 < \delta^2$, if $P F^2 < \infty$: let $f_k \to f$ and $g_k \to g$ with $f_k, g_k \in \mathcal{F}_0$. By dominated convergence $P (f_k - g_k)^2 \to P (f - g)^2$, so the strict inequality holds for all large $k$.
- The functions $m_\theta - m_{\theta_0}$ for all $\theta$ in a ball or in a shell of $\mathbb{R}^k$, if $\theta \mapsto m_\theta(x)$ is continuous for every $x$: take rational $\theta$.

::: definition def:dnkc-gc (Glivenko-Cantelli class) {lean="none: Mathlib has the strong law for one function, not for a class"}
Let $\mathcal{F}$ follow the rule for suprema under $P$. It is a **Glivenko-Cantelli class** for $P$ if $\lVert P_n - P \rVert_{\mathcal{F}} \to 0$ almost surely.
:::

## Finitely many brackets

For $l \le u$ in $L_1(P)$ the *bracket* $[l, u]$ is the set of all functions $f$ with $l \le f \le u$. The **bracketing number** $N_{[\,]}(\mathcal{F}, L_1(P), \varepsilon)$ is the least number of brackets with $P (u - l) < \varepsilon$ whose union contains $\mathcal{F}$. The ends $l$ and $u$ need not lie in $\mathcal{F}$. With $(P (u - l)^2)^{1/2} < \varepsilon$ and ends in $L_2(P)$ we get $N_{[\,]}(\mathcal{F}, L_2(P), \varepsilon)$.

::: theorem thm:dnkc-gc-bracketing (Finitely many brackets) {lean="none: Mathlib has the strong law for one function, not for a class"}
Let $\mathcal{F}$ follow the rule for suprema. If $N_{[\,]}(\mathcal{F}, L_1(P), \varepsilon) < \infty$ for every $\varepsilon > 0$, then $\mathcal{F}$ is a Glivenko-Cantelli class for $P$.
:::

::: proof
Let $\varepsilon > 0$, and let $[l_1, u_1], \ldots, [l_J, u_J]$ be brackets as in the definition. For $f \in [l_j, u_j]$ we have
$$ P_n f - P f \le P_n u_j - P l_j \le (P_n - P) u_j + \varepsilon , \qquad P_n f - P f \ge (P_n - P) l_j - \varepsilon . $$
So $\lVert P_n - P \rVert_{\mathcal{F}}$ is at most $\varepsilon$ plus the largest of the $2J$ numbers $\lvert (P_n - P) u_j \rvert$ and $\lvert (P_n - P) l_j \rvert$. By the strong law (@thm:slaw-kolmogorov) these go to $0$ almost surely, and so $\limsup_n \lVert P_n - P \rVert_{\mathcal{F}} \le \varepsilon$. Take $\varepsilon = \frac1m$ for all $m \ge 1$.
:::

::: example ex:dnkc-half-line-brackets (Brackets for half-lines)
Let $F$ be the distribution function of any law $P$ on $\mathbb{R}$, and let $\mathcal{F}$ hold the functions $\mathbf{1}_{(-\infty, t]}$. For a whole $m > 1/\varepsilon$ let $q_0 = -\infty$, $q_m = \infty$ and $q_i = F^{-1}(i/m)$ between them (@fig:dnkc-brackets). For $q_{i-1} \le t < q_i$
$$ \mathbf{1}_{(-\infty, q_{i-1}]} \le \mathbf{1}_{(-\infty, t]} \le \mathbf{1}_{(-\infty, q_i)} , \qquad P(X < q_i) - P(X \le q_{i-1}) \le \tfrac im - \tfrac{i-1}m = \tfrac1m . $$
So $m$ brackets are enough, and the [[glivenko-cantelli-theorem|theorem of Glivenko and Cantelli]] (@thm:desc-glivenko-cantelli) follows for every law. The open half-lines at the upper ends are needed if $P$ has atoms.
:::

::: figure fig:dnkc-brackets {fig=p7-dnkc-brackets width=1.0 panels=2}
Brackets for two classes. (a) Half-lines under $N(0, 1)$, with $m = 4$: the thin curve is the density, the marks are the quantiles, and the thick interval is the part between the two ends of the bracket for one $t$ (dashed line). It has the mass $\frac14$. (b) The curves $x \mapsto \cos(x - \theta)$: the shaded region lies between the least and the largest value over $\lvert \theta - 0.5 \rvert \le 0.3$, and the solid curves have $\theta = 0.2$, $0.5$ and $0.8$.
:::

::: example ex:dnkc-criteria (Criteria with a parameter)
Let $\Theta \subset \mathbb{R}^k$ be compact, let $\theta \mapsto m_\theta(x)$ be continuous for every $x$, and let $\sup_\theta \lvert m_\theta \rvert$ have a finite mean. For $\theta \in \Theta$ and $r > 0$ let $l$ and $u$ be the infimum and the supremum of $m_{\theta'}$ over $\lvert \theta' - \theta \rvert < r$. For $r \to 0$ we have $u - l \to 0$ at each point, so $P(u - l) < \varepsilon$ for some $r = r(\theta)$ by dominated convergence. Finitely many of these balls cover $\Theta$, and each one gives a bracket. So $\{m_\theta : \theta \in \Theta\}$ is a Glivenko-Cantelli class. Section 5.3 showed what this gives: the M-estimator is consistent if the maximum of $\theta \mapsto P m_\theta$ is separated.
:::

## Covering numbers that do not depend on the law

Brackets use the law $P$. The second condition does not. Let $\lVert f \rVert_{Q,2} = (Q f^2)^{1/2}$, and let $N(\mathcal{F}, L_2(Q), \varepsilon)$ be the [[covering-number|covering number]] of $\mathcal{F}$ for the distance $\lVert f - g \rVert_{Q,2}$ (@def:rmn-covering).

::: theorem thm:dnkc-gc-vc (Uniform covering numbers) {lean="none: Mathlib has no symmetrization for a class of functions"}
Let $\mathcal{F}$ follow the rule for suprema with the envelope $F$, $P F < \infty$. For every $\varepsilon > 0$ let
$$ N_\varepsilon = \sup_Q N \big( \mathcal{F}, L_2(Q), \varepsilon \lVert F \rVert_{Q,2} \big) < \infty , $$ {#eq:dnkc-uniform-covering}
where $Q$ goes through all laws with finite support and $\lVert F \rVert_{Q,2} > 0$. Then $\mathcal{F}$ is a Glivenko-Cantelli class for $P$.
:::

If $\lVert F \rVert_{Q,2} = 0$, then all $f \in \mathcal{F}$ are $0$ on the support of $Q$, and one ball of any radius covers them.

::: proof
*The cut.* For $M > 0$ let $\mathcal{F}_M$ hold the functions $f_M = f \mathbf{1}\{F \le M\}$ with $f \in \mathcal{F}$. Then
$$ \lVert P_n - P \rVert_{\mathcal{F}} \le \lVert P_n - P \rVert_{\mathcal{F}_M} + P_n F \mathbf{1}\{F > M\} + P F \mathbf{1}\{F > M\} . $$
By the strong law the last two terms together go to $2 P F \mathbf{1}\{F > M\}$ almost surely, and this goes to $0$ for $M \to \infty$. So it is enough to treat $\mathcal{F}_M$ for each whole number $M \ge 1$.

*The mean goes to $0$.* Let $\varepsilon_1, \varepsilon_2, \ldots$ be independent random signs that do not depend on the data. By symmetrization (@thm:vcu-symmetrization)
$$ E \lVert P_n - P \rVert_{\mathcal{F}_M} \le 2 \, E \sup_{f \in \mathcal{F}} \Big\lvert \frac1n \sum_{i=1}^n \varepsilon_i f_M(X_i) \Big\rvert . $$
Hold the sample fixed. If all $F(X_i)$ with $F(X_i) \le M$ are $0$, or if there are none, then the supremum is $0$. Otherwise let $Q$ be the uniform law on the sample points with $F(X_i) \le M$. Then $0 < \lVert F \rVert_{Q,2} \le M$, and
$$ \frac1n \sum_{i=1}^n h_M(X_i)^2 \le Q h^2 \qquad \text{for every } h . $$
By @eq:dnkc-uniform-covering there are $f_1, \ldots, f_J \in \mathcal{F}$ with $J \le N_\varepsilon$ such that each $f \in \mathcal{F}$ has a distance below $\varepsilon M$ in $L_2(Q)$ from one $f_j$. By the Cauchy-Schwarz inequality the signed means of $f_M$ and of $f_{j,M}$ then differ by at most $\varepsilon M$. For fixed $f_j$ the signed mean has the mean square $\frac1{n^2} \sum_i f_{j,M}(X_i)^2 \le M^2/n$. So the mean of the largest of the $J$ absolute values is at most $(J M^2/n)^{1/2}$, and
$$ E \lVert P_n - P \rVert_{\mathcal{F}_M} \le 2 M \big( \varepsilon + \sqrt{N_\varepsilon / n} \big) . $$
Let $n \to \infty$ and then $\varepsilon \to 0$.

*Almost sure convergence.* The functions $(f_M + M)/(2M)$ have values in $[0, 1]$, and for them the supremum is $Z_n = \lVert P_n - P \rVert_{\mathcal{F}_M} / (2M)$. By @prop:vcu-tail we have $P(Z_n \ge E Z_n + t) \le e^{-n t^2/2}$ for each $t > 0$. The sum over $n$ is finite. By the first lemma of Borel and Cantelli, almost surely $Z_n < E Z_n + t$ for all large $n$. Since $E Z_n \to 0$, we get $\limsup_n Z_n \le t$. Take $t = \frac1m$ for all $m \ge 1$.
:::

## Subgraphs

The *subgraph* of a function $f$ on $S$ is the set $C_f = \{ (x, t) \in S \times \mathbb{R} : t < f(x) \}$ (@fig:dnkc-subgraph). A class of functions has a finite dimension if its subgraphs form a class of sets with a finite [[vc-dimension|VC dimension]].

::: proposition prop:dnkc-vc-subgraph (Covering numbers from subgraphs) {lean="none: Mathlib has no VC dimension of an infinite class"}
Let $\mathcal{F}$ have the envelope $F$, and let the subgraphs of its members have the VC dimension $d$ with $1 \le d < \infty$. Then for every law $Q$ with $0 < \lVert F \rVert_{Q,2} < \infty$ and $0 < \varepsilon < 1$
$$ N \big( \mathcal{F}, L_2(Q), \varepsilon \lVert F \rVert_{Q,2} \big) \le \Big( \frac4\varepsilon \Big)^{7d} . $$ {#eq:dnkc-subgraph-bound}
:::

::: proof
The product of $Q$ with Lebesgue measure is not a law, so we cut it at $\lvert t \rvert \le F(x)$ and give it a density. Let $\Pi$ be the measure on $S \times \mathbb{R}$ with
$$ \Pi(dx, dt) = \frac{F(x) \, \mathbf{1}\{ \lvert t \rvert \le F(x) \}}{2 \lVert F \rVert_{Q,2}^2} \, Q(dx) \, dt . $$
Its total mass is $\int F \cdot 2F \, dQ / (2 \lVert F \rVert_{Q,2}^2) = 1$. For $f, g \in \mathcal{F}$ both values $f(x)$ and $g(x)$ lie in $[-F(x), F(x)]$. For fixed $x$ the set of all $t$ in this interval with $(x, t) \in C_f \mathbin{\triangle} C_g$ has the length $\lvert f(x) - g(x) \rvert$. So
$$ \Pi( C_f \mathbin{\triangle} C_g ) = \frac{Q F \lvert f - g \rvert}{2 \lVert F \rVert_{Q,2}^2} . $$
Since $\lvert f - g \rvert \le 2F$, we have $\lvert f - g \rvert^2 \le 2 F \lvert f - g \rvert$. Hence $\lVert f - g \rVert_{Q,2}^2 \le 4 \lVert F \rVert_{Q,2}^2 \, \Pi(C_f \mathbin{\triangle} C_g)$, and with the root distance $d_\Pi$ of @thm:vcu-covering
$$ \lVert f - g \rVert_{Q,2} \le 2 \lVert F \rVert_{Q,2} \, d_\Pi(C_f, C_g) . $$ {#eq:dnkc-subgraph-distance}
So a net of subgraphs with the radius $\frac\varepsilon2$ gives a net of functions with the radius $\varepsilon \lVert F \rVert_{Q,2}$. By @thm:vcu-covering there is one with at most $(2/\frac\varepsilon2)^{7d}$ members.
:::

The dimension $0$ belongs only to a class with one member. For $f = F$ and $g = -F$ there is equality in @eq:dnkc-subgraph-distance, so the factor $2$ is needed.

::: figure fig:dnkc-subgraph {fig=p7-dnkc-subgraph width=0.8}
The subgraph of a function (shaded) lies below its graph (solid curve). It separates four points of the plane: the two filled ones lie in it, the two open ones do not. Other functions of a class give other patterns, and the VC dimension bounds how many patterns occur.
:::

::: example ex:dnkc-vc-classes (Classes of a finite dimension)
1. *Sets.* Let $f = \mathbf{1}_A$ with $A \in \mathcal{A}$. A point $(x, t)$ with $t < 0$ is in every subgraph and one with $t \ge 1$ is in none. For $0 \le t < 1$ it is in $C_f$ if and only if $x \in A$. So the subgraphs have the VC dimension of $\mathcal{A}$.
2. *Linear spaces.* Let $\mathcal{F}$ be part of a linear space of dimension $k$. The set $C_f$ is where the function $f(x) - t$ is positive. These functions lie in a linear space of dimension $k + 1$, so the VC dimension is at most $k + 1$ (@prop:vcu-linear).
3. *Shifts of a monotone function.* Let $f_\theta(x) = h(x - \theta)$ with a monotone $h$ and $\theta \in \mathbb{R}$. Of two subgraphs one contains the other, so the dimension is at most $1$.
:::

By @thm:dnkc-gc-vc each class of a finite dimension that follows the rule for suprema is a Glivenko-Cantelli class.

::: example ex:dnkc-intervals (All intervals under the uniform law)
Let $P$ be uniform on $[0, 1]$, let $\mathcal{F}$ hold the indicators of the intervals $[a, b] \subseteq [0, 1]$, and let $F = 1$. The square of the distance of two members is the length of the set where they differ. Take a whole $k > 1/\varepsilon^2$, cut $[0, 1]$ into $k$ cells of equal length, and move $a$ and $b$ to the midpoints of their cells. This changes the interval on a set of length at most $2 \cdot \frac1{2k} < \varepsilon^2$. If $a$ and $b$ are in one cell, the new interval is one point. So $\binom k2 + 1$ members are enough: $11$, $326$ and $5051$ for $\varepsilon = 0.5$, $0.2$ and $0.1$. Intervals have the VC dimension $2$, and @eq:dnkc-subgraph-bound gives only $(4/\varepsilon)^{14}$, which is $4.4 \cdot 10^{12}$ for $\varepsilon = 0.5$. But this bound holds for all laws $Q$ at once, and the power of $1/\varepsilon$ is all that the next sections need.
:::

::: check chk:dnkc-glivenko
1. In the proof of @thm:dnkc-gc-bracketing, where do we need that there are only finitely many brackets?
2. Which law $Q$ covers the cut class $\mathcal{F}_M$, and why is it not $P_n$?
3. Is the class of all functions $x \mapsto \cos(x - \theta)$, $\theta \in [0, 2\pi]$, a Glivenko-Cantelli class for every $P$ on $\mathbb{R}$?
:::
