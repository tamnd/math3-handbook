---
title: Closures in the Stone-Čech compactification
---

With $\beta X = \beta_z X$ we can compute closures in $\beta X$. Then we show that $\beta \mathbb{N}$ has no convergent sequences except the trivial ones.

From now on we identify $X$ with $\iota(X) \subseteq \beta X$ and write $\overline{A}$ for the closure of $A \subseteq X$ in $\beta X$.

## Disjoint closures

::: theorem thm:stch-c-star (Closures in $\beta X$) {lean="none: Mathlib has stoneCechExtend; these statements on closures are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a Tychonoff space.

1. $X$ is C*-embedded in $\beta X$.
2. For zero sets $Z_1, Z_2$ of $X$, $\overline{Z_1 \cap Z_2} = \overline{Z_1} \cap \overline{Z_2}$. So $\overline{Z_1}$ and $\overline{Z_2}$ are disjoint exactly when $Z_1$ and $Z_2$ are disjoint.
3. Two sets $A, B \subseteq X$ have disjoint closures in $\beta X$ exactly when they are completely separated in $X$.
4. If $X$ is normal and $A, B$ are closed in $X$, then $\overline{A \cap B} = \overline{A} \cap \overline{B}$.
:::

::: proof
1. This is @prop:stch-c-star-criterion.

2. In $\beta_z X$ the closure of $Z$ is $\hat{Z}$, and $\hat{Z}_1 \cap \hat{Z}_2 = (Z_1 \cap Z_2)^{\wedge}$ (@thm:stch-z-construction, Step 1).

3. If $h$ separates $A$ and $B$, its extension $\bar{h}$ is $0$ on $\overline{A}$ and $1$ on $\overline{B}$. Conversely, if $\overline{A} \cap \overline{B} = \varnothing$, then @thm:ury-urysohn on the normal space $\beta X$ (@thm:sax-compact-normal) gives a function that separates $\overline{A}$ and $\overline{B}$, and we restrict it to $X$.

4. Section 3.7 proves this with @thm:stch-wallman.
:::

So a point $p$ of $\beta X$ is the family of the zero sets $Z$ with $p \in \overline{Z}$. @fig:stch-z-sets shows part 2 for $X = (0, 1]$.

::: figure fig:stch-z-sets {fig=g27-stch-z-sets width=0.9}
The zero sets $A = \{ t : \sin(1/t) = 1 \}$ (filled dots) and $B = \{ t : \sin(1/t) = -1 \}$ (hollow dots) of $(0, 1]$. In $[0, 1]$ both closures contain $0$. In $\beta (0, 1]$ the closures are disjoint, and they meet the remainder in two disjoint closed sets, drawn at the left: the extension of $\sin(1/t)$ is $1$ on the first and $-1$ on the second.
:::

::: corollary cor:stch-closure-beta (The closure of a C*-embedded set) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $A$ be a C*-embedded subset of a Tychonoff space $X$. Then $\overline{A}$, with the inclusion of $A$, is a Stone-Čech compactification of $A$. This holds for each closed set $A$ of a normal space $X$.
:::

::: proof
A bounded continuous function on $A$ extends to a bounded one on $X$ and then to $\beta X$ by part 1. So $A$ is C*-embedded in the compact Hausdorff space $\overline{A}$, and @prop:stch-c-star-criterion applies. For a closed set of a normal space, use @thm:ury-tietze.
:::

::: example ex:stch-two-ends (The two ends of $\mathbb{R}$)
Let $\mathbb{R}^* = \beta \mathbb{R} \setminus \mathbb{R}$, $A = [1, \infty)$ and $B = (-\infty, -1]$. By part 2, $\overline{A} \cap \overline{B} = \varnothing$, and $\beta \mathbb{R} = \overline{A} \cup [-1, 1] \cup \overline{B}$. As $\mathbb{R}$ is open in $\beta \mathbb{R}$ (@prop:stch-order, part 3) and $\overline{A} \cap \mathbb{R} = A$, the set $\mathbb{R}^*$ is the union of the disjoint compact sets $\overline{A} \setminus A$ and $\overline{B} \setminus B$. By @cor:stch-closure-beta, $\overline{A} \setminus A$ is the remainder of a copy of $[0, \infty)$, which Section 3.6 shows to be connected (@exr:stch-two-components).
:::

## Extremally disconnected spaces

::: definition def:stch-extremally-disconnected (Extremally disconnected space) {lean="none: Mathlib has the class ExtremallyDisconnected; the tie waits for Math3/G27/Ch03StoneCech.lean"}
A space is extremally disconnected when the closure of each open set is open.
:::

In such a space, disjoint open sets $U, V$ have disjoint closures: $\overline{U}$ is open and misses $V$, so it misses $\overline{V}$.

::: proposition prop:stch-beta-n-ed (The space $\beta \mathbb{N}$ is extremally disconnected) {lean="none: Mathlib has StoneCech.projective for discrete spaces, from which this follows by Gleason's theorem; the tie waits for Math3/G27/Ch03StoneCech.lean"}
For each open set $U$ of $\beta \mathbb{N}$, the closure of $U$ is the open set $\hat{A}$ with $A = U \cap \mathbb{N}$.
:::

::: proof
In the model of @thm:tych-beta-n the sets $\hat{A}$ are a base of open sets, and $\beta \mathbb{N} \setminus \hat{A} = (\mathbb{N} \setminus A)^{\wedge}$. So $\hat{A}$ is closed, and it contains $A$. If $p \in \hat{A}$ and $p \in \hat{B}$, then $A \cap B \in p$ is not empty, so $\hat{B}$ meets $A$. So $\overline{A} = \hat{A}$. As $\mathbb{N}$ is dense and $U$ is open, $\overline{U} = \overline{U \cap \mathbb{N}} = \hat{A}$.
:::

::: proposition prop:stch-no-sequences (No convergent sequences) {lean="none: Mathlib has the class ExtremallyDisconnected; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
In an extremally disconnected Hausdorff space, each convergent sequence is eventually constant. In particular, a sequence in $\beta \mathbb{N}$ converges only when it is eventually constant.
:::

::: proof
Let $x_n \to x$ with $x_n \ne x$ for infinitely many $n$. A value $y \ne x$ occurs only finitely often, by @prop:tcpt-unique-limits. So there is a subsequence $(y_k)$ of distinct points, all different from $x$, with $y_k \to x$. For each $k$ choose disjoint open sets $G_k \ni y_k$ and $H_k \ni x$.

Put $k_1 = 1$. When $k_1 < \dots < k_j$ are chosen, $H_{k_1} \cap \dots \cap H_{k_j}$ contains $y_k$ for all large $k$, and we choose such a $k_{j+1} > k_j$. The open set $U_j = G_{k_j} \cap H_{k_1} \cap \dots \cap H_{k_{j-1}}$ contains $y_{k_j}$. For $i < j$ we have $U_j \subseteq H_{k_i}$ and $U_i \subseteq G_{k_i}$, so $U_i \cap U_j = \varnothing$. The union $U$ of the $U_j$ with $j$ odd and the union $V$ of those with $j$ even are disjoint open sets. The points $y_{k_j}$ converge to $x$, and they lie in $U$ for odd $j$ and in $V$ for even $j$, so $x \in \overline{U} \cap \overline{V}$. This is false in an extremally disconnected space. The second claim follows by @prop:stch-beta-n-ed.
:::

::: example ex:stch-no-limit (A sequence in $\beta \mathbb{N}$ without a limit)
The sequence $0, 1, 2, \dots$ has no limit in $\beta \mathbb{N}$. A limit $p$ is not an isolated point $n$, so $p \in \mathbb{N}^*$. If the even numbers $E$ are in $p$, then $\hat{E}$ is a neighbourhood of $p$ that the odd terms never enter; the other case is the same. By @prop:stch-no-sequences no subsequence converges, so $\beta \mathbb{N}$ is compact but not sequentially compact.
:::

A compact Hausdorff space $P$ is projective when for all compact Hausdorff spaces $X$ and $Y$, each continuous map $g$ of $X$ onto $Y$ and each continuous $f \colon P \to Y$, there is a continuous $h \colon P \to X$ with $f = g \circ h$. Gleason proved, and we do not prove, that the projective compact Hausdorff spaces are the extremally disconnected ones [@gleason1958, Theorem 2.5]. The proof of @prop:stch-beta-n-ed works for each discrete space $D$, so $\beta D$ is projective.

::: check chk:stch-c-star
1. The sets $\mathbb{N}$ and $\{ n + \frac{1}{n+2} : n \in \mathbb{N} \}$ are disjoint closed sets of $\mathbb{R}$. Do their closures in $\beta \mathbb{R}$ meet? Do their closures in $[-\infty, \infty]$ meet?
2. Show that a discrete space is extremally disconnected, and that $\mathbb{R}$ is not.
3. Does the sequence $0, 2, 4, \dots$ converge in $\beta \mathbb{N}$?
:::
