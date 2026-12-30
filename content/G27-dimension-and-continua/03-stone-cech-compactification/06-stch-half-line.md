---
title: The remainder of the half-line
---

The remainder of $\beta \mathbb{N}$ falls apart into clopen pieces. The remainder of the half-line $[0, \infty)$ is connected, and it is a large compact connected space that no metric describes.

In this section $H = [0, \infty)$ and $H^* = \beta H \setminus H$. A Hausdorff continuum is a nonempty compact connected Hausdorff space.

::: lemma lem:stch-nested (Nested continua) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $C_1 \supseteq C_2 \supseteq \dots$ be compact connected nonempty subsets of a Hausdorff space. Then $K = \bigcap_n C_n$ is compact, connected and not empty.
:::

::: proof
$K$ is closed in the compact space $C_1$, so it is compact, and it is not empty by @thm:tcpt-fip. Suppose $K = A \cup B$ with $A, B$ disjoint, closed and not empty. The space $C_1$ is normal (@thm:sax-compact-normal), so there are disjoint open sets $U \supseteq A$ and $V \supseteq B$ of $C_1$. The compact sets $C_n \setminus (U \cup V)$ decrease and have an empty intersection, so by @thm:tcpt-fip some $C_m$ lies in $U \cup V$. Then $C_m \cap U$ and $C_m \cap V$ are disjoint open sets of $C_m$ that cover it, and they contain $A$ and $B$. This is false, as $C_m$ is connected.
:::

::: proposition prop:stch-half-line (The remainder of the half-line) {lean="none: Mathlib has StoneCech and IsConnected; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. $H^*$ is a Hausdorff continuum, and $H^* = \bigcap_{n \ge 1} \overline{[n, \infty)}$.
2. $H^*$ contains a closed subspace homeomorphic to $\mathbb{N}^*$.
3. $\lvert H^* \rvert = 2^{\mathfrak{c}}$, and $H^*$ is not metrizable.
:::

::: proof
1. By @prop:stch-order, part 3, $H$ is open in $\beta H$, so $H^*$ is compact. It is not empty, since $H$ is not compact. As $\beta H = [0, n] \cup \overline{[n, \infty)}$, we have $H^* \subseteq \overline{[n, \infty)}$. A point $t \in H$ lies in the open set $[0, n)$ of $\beta H$ for $n > t$, and this set misses $[n, \infty)$. So $H^* = \bigcap_n \overline{[n, \infty)}$. Each $\overline{[n, \infty)}$ is compact, and connected by @thm:tcon-closure, so @lem:stch-nested applies (@fig:stch-half-line).

2. The set $\mathbb{N}$ is closed in the normal space $H$. By @cor:stch-closure-beta, $\overline{\mathbb{N}}$ is a Stone-Čech compactification of $\mathbb{N}$. As $\overline{\mathbb{N}} \cap H = \mathbb{N}$, its remainder is $\overline{\mathbb{N}} \cap H^*$, a closed set of $H^*$. The homeomorphism of @thm:tych-stone-cech onto the model of @thm:tych-beta-n fixes $\mathbb{N}$, so it maps this remainder onto $\mathbb{N}^*$.

3. By part 2 and @thm:stch-beta-n-size, $\lvert H^* \rvert \ge 2^{\mathfrak{c}}$. By @thm:stch-z-construction a point of $\beta H$ is a family of closed sets of $H$, and $H$ has $\mathfrak{c}$ closed sets, since each open set is a union of intervals with rational ends. So $\lvert \beta H \rvert \le 2^{\mathfrak{c}}$. Suppose that $H^*$, and so $\mathbb{N}^*$, has a metric $d$. Let $p \in \mathbb{N}^*$. It is not isolated (@thm:stch-beta-n-size), so there are $x_k \in \mathbb{N}^* \setminus \{ p \}$ with $d(x_k, p) < 1/k$. Then $x_k \to p$ with no constant tail, against @prop:stch-no-sequences.
:::

::: figure fig:stch-half-line {fig=g27-stch-half-line width=0.9}
The sets of @prop:stch-half-line, part 1: the half-line $H$ and, at its right end, the remainder $H^*$. The nested frames are the closures of $[1, \infty)$, $[2, \infty)$ and $[3, \infty)$ in $\beta H$. Each is connected, and their intersection is $H^*$.
:::

A continuum is indecomposable when it is not the union of two proper subcontinua. Bellamy proved that $H^*$ is indecomposable [@bellamy1971], and we do not prove this. The chapter on indecomposable continua later in this volume gives metric examples, such as the buckethandle.

::: check chk:stch-half-line
1. Show that $\mathbb{N}^*$ is not connected. Use the sets $\hat{A}$ for the even and the odd numbers.
2. In the proof of part 1, why is $[0, n)$ open in $\beta H$?
3. Show that the remainder of the Stone-Čech compactification of $[0, 1)$ is a Hausdorff continuum.
:::
