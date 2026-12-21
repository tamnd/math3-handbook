---
title: Other forms of compactness
---

For metric spaces N3 proved that compactness by covers and compactness by sequences agree (@thm:cpt-sequential-equivalence). In a topological space they differ, and two more forms lie between them.

::: definition def:tcpt-limit-point-compact (Limit point compact space)
A topological space $X$ is **limit point compact** when each infinite subset of $X$ has a limit point in $X$.
:::

::: lean def:tcpt-limit-point-compact
:::

::: definition def:tcpt-countably-compact (Countably compact space)
A topological space $X$ is **countably compact** when each countable open cover of $X$ has a finite subcover.
:::

::: lean def:tcpt-countably-compact
:::

A space is sequentially compact when each sequence in it has a convergent subsequence, as in @def:cpt-sequentially-compact, with convergence in the sense of @def:tsp-convergence.

::: theorem thm:tcpt-variants (The forms of compactness)
Let $X$ be a topological space.

1. If $X$ is compact or sequentially compact, then $X$ is countably compact.
2. If $X$ is countably compact, then $X$ is limit point compact.
3. If $X$ is a Hausdorff space and limit point compact, then $X$ is countably compact.
4. If $X$ is a metric space, then the four forms agree.
:::

::: proof
1. A compact space is countably compact by the definitions. Let $X$ be sequentially compact, and let $U_1, U_2, \dots$ be an open cover with no finite subcover. Choose $x_n \notin U_1 \cup \dots \cup U_n$. A subsequence $(x_{n_k})$ converges to a point $x$, and $x \in U_N$ for some $N$. Then $x_{n_k} \in U_N$ for large $k$. But for $n_k \ge N$ the point $x_{n_k}$ is not in $U_N$.
2. Let $A$ be an infinite set with no limit point. Take distinct points $b_1, b_2, \dots$ of $A$, and let $B$ be the set of them. Then $B$ has no limit point either, so it is closed, and each $b_n$ has an open set $V_n$ with $V_n \cap B = \{ b_n \}$. The sets $X \setminus B$ and $V_1, V_2, \dots$ form a countable open cover, and no finite part of it covers $B$.
3. Let $U_1, U_2, \dots$ be an open cover with no finite subcover, and choose $x_n \notin U_1 \cup \dots \cup U_n$ as before. Each point lies in some $U_N$, and then it differs from $x_n$ for all $n \ge N$. So no point is equal to infinitely many terms, and the set $A$ of the points $x_n$ is infinite. Let $x$ be a limit point of $A$, and take $N$ with $x \in U_N$. The finite set $F = \{ x_1, \dots, x_{N - 1} \} \setminus \{ x \}$ is closed, since points are closed in a Hausdorff space. So $U_N \setminus F$ is an open set about $x$, and it holds no point of $A$ other than $x$. This is not possible for a limit point of $A$.
4. By @thm:cpt-sequential-equivalence and parts 1 and 2, it is enough to show that a limit point compact metric space is sequentially compact. If a sequence takes some value infinitely often, then it has a constant subsequence. If not, then its set of values is infinite and has a limit point $x$. Each ball $B(x, 1/k)$ holds infinitely many terms, so we can choose $n_1 < n_2 < \cdots$ with $d(x_{n_k}, x) < 1/k$.
:::

::: lean thm:tcpt-variants
:::

@fig:tcpt-variants shows the four forms with the arrows of the theorem, and an example on each arrow that fails. Let $Y = \{ a, b \}$ have the indiscrete topology, and let $X = \mathbb{N} \times Y$. Each nonempty subset of $X$ has a limit point: the point $(n, b)$ is a limit point of each set that contains $(n, a)$, and $(n, a)$ is a limit point of each set that contains $(n, b)$. But the sets $\{ n \} \times Y$ form a countable open cover with no finite subcover. So $X$ is limit point compact and not countably compact. Part 3 shows that such an example cannot be a Hausdorff space.

::: figure fig:tcpt-variants {fig=g1-tcpt-variants width=0.9}
The four forms of compactness. A solid arrow is an implication of @thm:tcpt-variants. A crossed arrow fails, and its label names a space for which it fails. In a metric space all four forms agree.
:::

The space of the countable ordinals gives the other differences. Give $[0, \omega_1)$ its order topology, as in @ex:tsp-omega-one.

::: proposition prop:tcpt-omega-one (The countable ordinals)
The space $[0, \omega_1)$ is sequentially compact and not compact.
:::

::: proof
The open sets $[0, \alpha)$ with $\alpha < \omega_1$ cover $[0, \omega_1)$. A finite part of them has a largest $\alpha$, and it misses $\alpha$. So the space is not compact.

Let $(\alpha_n)$ be a sequence of countable ordinals. Call an index $n$ a peak when $\alpha_m < \alpha_n$ for all $m > n$. If there were infinitely many peaks $n_1 < n_2 < \cdots$, then $\alpha_{n_1} > \alpha_{n_2} > \cdots$ would be an infinite decreasing sequence of ordinals, which does not exist. So after the last peak each index $n$ has a later index $m$ with $\alpha_m \ge \alpha_n$, and this gives a subsequence $\gamma_1 \le \gamma_2 \le \cdots$. Its supremum $\gamma$ is a countable ordinal, since $\omega_1$ is regular (@thm:cof-successor-regular), so that a countable set of countable ordinals is bounded below $\omega_1$ (@lem:cof-bounded). If the sequence is constant from some index on, it converges. If not, then each open set about $\gamma$ contains an interval $(\delta, \gamma]$ with $\delta < \gamma$. Some $\gamma_k$ is larger than $\delta$, and then all later terms lie in $(\delta, \gamma]$. So $\gamma_k \to \gamma$.
:::

The first part of the proof uses that $\omega_1$ is a limit ordinal; the second uses that $\omega_1$ has uncountable cofinality. @fig:tcpt-omega-one shows the second part. By part 1 of @thm:tcpt-variants the space is countably compact. So countable compactness does not give compactness, and by part 4 the space $[0, \omega_1)$ is not metrizable. The other failure needs a larger space. Chapter 9 proves that each product of compact spaces is compact, and @exr:tcpt-not-sequential uses this to find a compact space with a sequence that has no convergent subsequence.

::: figure fig:tcpt-omega-one {fig=g1-tcpt-omega-one width=0.95}
The ordinals below $\omega_1$ drawn on a line. The marks show a sequence of countable ordinals, and $\gamma$ is their supremum. It is still a countable ordinal, far below $\omega_1$, and a subsequence converges to it.
:::

::: check chk:tcpt-variants
1. Show that a closed subset of a countably compact space is countably compact.
2. Is $\mathbb{N}$ with the discrete topology limit point compact? With the cofinite topology?
3. Give $[0, \omega_1]$ its order topology. Show that $\omega_1$ is a limit point of $[0, \omega_1)$, and that no sequence of countable ordinals converges to $\omega_1$.
:::
