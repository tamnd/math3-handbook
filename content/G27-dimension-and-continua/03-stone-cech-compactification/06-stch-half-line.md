---
title: The remainder of the half-line
---

The remainder of $\beta \mathbb{N}$ falls apart into clopen pieces. The remainder of the half-line $[0, \infty)$ is the opposite: it is connected, and it is a large compact connected space that no metric describes.

In this section $H = [0, \infty)$ and $H^* = \beta H \setminus H$. A Hausdorff continuum is a nonempty compact connected Hausdorff space. A later chapter of this volume studies continua in depth.

The connectedness of the remainder comes from a lemma on nested continua.

::: lemma lem:stch-nested (Nested continua) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $C_1 \supseteq C_2 \supseteq \dots$ be compact connected nonempty subsets of a Hausdorff space. Then $K = \bigcap_n C_n$ is compact, connected and not empty.
:::

::: proof
$K$ is closed in the compact space $C_1$, so it is compact, and it is not empty by @thm:tcpt-fip. Suppose $K = A \cup B$ with $A, B$ disjoint, closed in $K$ and not empty. They are closed in the compact Hausdorff space $C_1$, which is normal (@thm:sax-compact-normal). So there are disjoint open sets $U \supseteq A$ and $V \supseteq B$ of $C_1$. The compact sets $C_n \setminus (U \cup V)$ decrease, and their intersection $K \setminus (U \cup V)$ is empty. By @thm:tcpt-fip one of them is empty, say $C_m \subseteq U \cup V$. Then $C_m \cap U$ and $C_m \cap V$ are disjoint open sets of $C_m$ with union $C_m$, and neither is empty, since $A \subseteq C_m \cap U$ and $B \subseteq C_m \cap V$. This is false, as $C_m$ is connected.
:::

::: proposition prop:stch-half-line (The remainder of the half-line) {lean="none: Mathlib has StoneCech and IsConnected; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. $H^*$ is a Hausdorff continuum, and $H^* = \bigcap_{n \ge 1} \overline{[n, \infty)}$.
2. $H^*$ contains a closed subspace homeomorphic to $\mathbb{N}^*$.
3. $\lvert H^* \rvert = 2^{\mathfrak{c}}$, and $H^*$ is not metrizable.
:::

::: proof
1. The space $H$ is locally compact, so it is open in $\beta H$ (proof of @prop:stch-order, part 4), and $H^*$ is compact. It is not empty, since $H$ is not compact. For each $n$, $\beta H = [0, n] \cup \overline{[n, \infty)}$, and $[0, n] \subseteq H$, so $H^* \subseteq \overline{[n, \infty)}$. A point $t \in H$ lies in the open set $[0, n)$ of $\beta H$ for $n > t$, and this set misses $[n, \infty)$. So $t \notin \overline{[n, \infty)}$, and $H^* = \bigcap_n \overline{[n, \infty)}$. Each $\overline{[n, \infty)}$ is compact, and it is connected as the closure of a connected set (@thm:tcon-closure). @lem:stch-nested finishes the proof.

2. The set $\mathbb{N}$ is closed in the normal space $H$. By @cor:stch-closure-beta, $\overline{\mathbb{N}}$ is a Stone-Čech compactification of $\mathbb{N}$. As $\overline{\mathbb{N}} \cap H = \mathbb{N}$, the set $\overline{\mathbb{N}} \cap H^*$ is the remainder of this compactification, and it is closed in $H^*$. The homeomorphism $h$ of @thm:tych-stone-cech onto the model of @thm:tych-beta-n fixes the points of $\mathbb{N}$, so it maps this remainder onto $\mathbb{N}^*$.

3. By part 2 and @thm:stch-beta-n-size, $\lvert H^* \rvert \ge 2^{\mathfrak{c}}$. Conversely, by @thm:stch-z-construction a point of $\beta H$ is a family of closed sets of $H$. An open set of $H$ is a union of intervals with rational ends, so $H$ has at most $\mathfrak{c}$ closed sets, and $\lvert \beta H \rvert \le 2^{\mathfrak{c}}$. Suppose that $H^*$ is metrizable. Then so is its subspace $\mathbb{N}^*$, with a metric $d$. Let $p \in \mathbb{N}^*$. It is not isolated (@thm:stch-beta-n-size), so there are points $x_k \in \mathbb{N}^*$ with $x_k \ne p$ and $d(x_k, p) < 1/k$. Then $x_k \to p$ in $\beta \mathbb{N}$, and the sequence is not eventually constant, since a constant tail would converge to $p$ and so equal $p$. This is false by @prop:stch-no-sequences.
:::

@fig:stch-half-line shows the sets $\overline{[n, \infty)}$. They shrink to $H^*$, but they all keep their connected tails.

::: figure fig:stch-half-line {fig=g27-stch-half-line width=0.9}
The half-line $H$ and, at its right end, the remainder $H^*$. The nested frames are the closures of $[1, \infty)$, $[2, \infty)$ and $[3, \infty)$ in $\beta H$. Each is connected, and their intersection is $H^*$.
:::

::: example ex:stch-half-line-sine (The sine on the remainder)
Let $f(t) = \sin t$ on $H$, with its extension $\bar{f} \colon \beta H \to [-1, 1]$. The image $\bar{f}(H^*)$ is compact and connected, so it is a closed interval. The set $D = \{ \frac{\pi}{2} + 2 \pi k : k \in \mathbb{N} \}$ is closed in $H$ and infinite. By @cor:stch-closure-beta its closure is a Stone-Čech compactification of $D$, so it contains points of $H^*$, and $\bar{f} = 1$ on it. In the same way $\bar{f}$ takes the value $-1$ on $H^*$. So $\bar{f}(H^*) = [-1, 1]$.
:::

Bellamy proved more [@bellamy1971]. A continuum is indecomposable when it is not the union of two proper subcontinua. Bellamy showed that $H^*$ is indecomposable. We do not prove this here. The chapter on indecomposable continua later in this volume gives metric examples, such as the buckethandle.

::: check chk:stch-half-line
1. Show that $\mathbb{N}^*$ is not connected. Use the sets $\hat{A}$ for the even and the odd numbers.
2. In the proof of part 1, why is $[0, n)$ open in $\beta H$?
3. Show that the remainder of the Stone-Čech compactification of $[0, 1)$ is a Hausdorff continuum.
:::
