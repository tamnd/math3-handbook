---
title: Closures in the Stone-Čech compactification
---

With $\beta X = \beta_z X$ we can compute closures in $\beta X$. This section does so, and then shows that $\beta \mathbb{N}$ has no convergent sequences except the trivial ones.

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

2. By @thm:stch-z-construction we may compute in $\beta_z X$. There the closure of $Z$ is $\hat{Z}$, and $\hat{Z}_1 \cap \hat{Z}_2 = (Z_1 \cap Z_2)^{\wedge}$ by Step 1 of the proof.

3. Let $h \colon X \to [0, 1]$ be continuous with $h = 0$ on $A$ and $h = 1$ on $B$. Its extension $\bar{h}$ to $\beta X$ is continuous, so $\bar{h} = 0$ on $\overline{A}$ and $\bar{h} = 1$ on $\overline{B}$. So the closures are disjoint. Conversely, let $\overline{A} \cap \overline{B} = \varnothing$. The space $\beta X$ is normal by @thm:sax-compact-normal, so @thm:ury-urysohn gives a continuous $g \colon \beta X \to [0, 1]$ with $g = 0$ on $\overline{A}$ and $g = 1$ on $\overline{B}$. Its restriction to $X$ separates $A$ and $B$.

4. The inclusion $\subseteq$ is clear. Let $p \in \overline{A} \cap \overline{B}$ and suppose that $p \notin \overline{A \cap B}$. By @thm:ury-urysohn on $\beta X$ there is a continuous $g \colon \beta X \to [0, 1]$ with $g(p) = 0$ and $g = 1$ on $\overline{A \cap B}$. Put $C = \{ x \in X : g(x) \le \tfrac12 \}$. The sets $A \cap C$ and $B \cap C$ are closed and disjoint, since $g = 1$ on $A \cap B$. As $X$ is normal, they are completely separated (@thm:ury-urysohn), so their closures are disjoint by part 3. But $p$ lies in both closures. Indeed, let $U$ be an open neighbourhood of $p$. Then $U \cap \{ g < \tfrac12 \}$ is also one, so it meets $A$, and each common point is in $A \cap C$. In the same way $p \in \overline{B \cap C}$. This is a contradiction.
:::

Part 2 says that each point $p$ of $\beta X$ is the family of the zero sets $Z$ with $p \in \overline{Z}$. @fig:stch-z-sets shows part 2 for $X = (0, 1]$. Two disjoint closed sets of $X$ can have closures that meet in $[0, 1]$, but their closures in $\beta X$ are disjoint.

::: figure fig:stch-z-sets {fig=g27-stch-z-sets width=0.9}
The zero sets $A = \{ t : \sin(1/t) = 1 \}$ (filled dots) and $B = \{ t : \sin(1/t) = -1 \}$ (hollow dots) of $(0, 1]$. In $[0, 1]$ both closures contain $0$. In $\beta (0, 1]$ the closures are disjoint, and they meet the remainder in two disjoint closed sets, drawn at the left: the extension of $\sin(1/t)$ is $1$ on the first and $-1$ on the second.
:::

::: corollary cor:stch-closure-beta (The closure of a C*-embedded set) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $A$ be a C*-embedded subset of a Tychonoff space $X$. Then $\overline{A}$, with the inclusion of $A$, is a Stone-Čech compactification of $A$. This holds for each closed set $A$ of a normal space $X$.
:::

::: proof
The space $\overline{A}$ is compact and a Hausdorff space, and $A$ is dense in it. A bounded continuous function on $A$ extends to a bounded one on $X$, then to $\beta X$ by part 1, and its restriction to $\overline{A}$ extends the first function. So $A$ is C*-embedded in $\overline{A}$, and @prop:stch-c-star-criterion applies. For a closed set of a normal space, use @thm:ury-tietze.
:::

::: example ex:stch-two-ends (The two ends of $\mathbb{R}$)
Let $\mathbb{R}^* = \beta \mathbb{R} \setminus \mathbb{R}$. The zero sets $A = [1, \infty)$ and $B = (-\infty, -1]$ are disjoint, so $\overline{A} \cap \overline{B} = \varnothing$ by part 2. Since $\mathbb{R} = A \cup [-1, 1] \cup B$ and $[-1, 1]$ is compact,
$$ \beta \mathbb{R} = \overline{A} \cup [-1, 1] \cup \overline{B} . $$
The space $\mathbb{R}$ is locally compact, so it is open in $\beta \mathbb{R}$ by the proof of @prop:stch-order, part 4, and $\mathbb{R}^*$ is compact. Also $\overline{A} \cap \mathbb{R} = A$, since $A$ is closed in $\mathbb{R}$. So $\mathbb{R}^*$ is the union of the two disjoint compact sets $\overline{A} \setminus A$ and $\overline{B} \setminus B$, and it is not connected. By @cor:stch-closure-beta, $\overline{A} \setminus A$ is the remainder of the Stone-Čech compactification of $A$, a copy of $[0, \infty)$. Section 3.6 shows that it is connected. So $\mathbb{R}^*$ has exactly two components (@exr:stch-two-components).
:::

## Extremally disconnected spaces

::: definition def:stch-extremally-disconnected (Extremally disconnected space) {lean="none: Mathlib has the class ExtremallyDisconnected; the tie waits for Math3/G27/Ch03StoneCech.lean"}
A space is extremally disconnected when the closure of each open set is open.
:::

In such a space, two disjoint open sets $U, V$ have disjoint closures. Indeed $\overline{U}$ is open and does not meet $V$, so it does not meet $\overline{V}$.

::: proposition prop:stch-beta-n-ed (The space $\beta \mathbb{N}$ is extremally disconnected) {lean="none: Mathlib has StoneCech.projective for discrete spaces, from which this follows by Gleason's theorem; the tie waits for Math3/G27/Ch03StoneCech.lean"}
For each open set $U$ of $\beta \mathbb{N}$, the closure of $U$ is the open set $\hat{A}$ with $A = \{ n : n \in U \}$.
:::

::: proof
We use the model of @thm:tych-beta-n, in which the sets $\hat{A}$ are a base of open sets. The complement of $\hat{A}$ is the open set $(\mathbb{N} \setminus A)^{\wedge}$, since an ultrafilter contains exactly one of $A$ and $\mathbb{N} \setminus A$. So $\hat{A}$ is closed, and it contains $A$. If $p \in \hat{A}$ and $\hat{B}$ is a basic neighbourhood of $p$, then $A \cap B \in p$, so $A \cap B \ne \varnothing$ and $\hat{B}$ meets $A$. So $\overline{A} = \hat{A}$. Since $\mathbb{N}$ is dense and $U$ is open, $\overline{U} = \overline{U \cap \mathbb{N}} = \overline{A} = \hat{A}$.
:::

::: proposition prop:stch-no-sequences (No convergent sequences) {lean="none: Mathlib has the class ExtremallyDisconnected; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
In an extremally disconnected Hausdorff space, each convergent sequence is eventually constant. In particular, a sequence in $\beta \mathbb{N}$ converges only when it is eventually constant.
:::

::: proof
Let $x_n \to x$, and suppose that $x_n \ne x$ for infinitely many $n$. A value $y \ne x$ occurs only finitely often, since otherwise a constant subsequence would converge to $y$ and to $x$, against @prop:tcpt-unique-limits. So there is a subsequence $(y_k)$ of distinct points, all different from $x$, with $y_k \to x$. For each $k$ choose disjoint open sets $G_k \ni y_k$ and $H_k \ni x$.

Choose $k_1 = 1$. When $k_1 < \dots < k_j$ are chosen, the open set $H_{k_1} \cap \dots \cap H_{k_j}$ contains $x$, so it contains $y_k$ for all large $k$. Choose such a $k_{j+1} > k_j$. Put
$$ U_j = G_{k_j} \cap H_{k_1} \cap \dots \cap H_{k_{j-1}} , $$
an open set that contains $y_{k_j}$. For $i < j$ we have $U_j \subseteq H_{k_i}$ and $U_i \subseteq G_{k_i}$, so $U_i \cap U_j = \varnothing$. Let $U$ be the union of the $U_j$ with $j$ odd and $V$ the union of those with $j$ even. These are disjoint open sets. The points $y_{k_j}$ with $j$ odd lie in $U$ and converge to $x$, so $x \in \overline{U}$. In the same way $x \in \overline{V}$. This is false in an extremally disconnected space. The second claim follows by @prop:stch-beta-n-ed.
:::

::: example ex:stch-no-limit (A sequence in $\beta \mathbb{N}$ without a limit)
We show directly that the sequence $0, 1, 2, \dots$ does not converge in $\beta \mathbb{N}$. Each point $n$ is isolated, so a limit $p$ would be in $\mathbb{N}^*$. The ultrafilter $p$ contains the even numbers $E$ or the odd numbers. If $E \in p$, then $\hat{E}$ is a neighbourhood of $p$ that holds no odd number, so the sequence does not lie in it from some term on. The other case is the same. By @prop:stch-no-sequences, no subsequence converges either, so the compact space $\beta \mathbb{N}$ is not sequentially compact.
:::

A compact Hausdorff space $P$ is projective when for each continuous map $f \colon P \to Y$ and each continuous map $g$ of a compact Hausdorff space $K$ onto $Y$, there is a continuous $h \colon P \to K$ with $g \circ h = f$. Gleason proved that the projective compact Hausdorff spaces are exactly the extremally disconnected ones [@gleason1958, Theorem 2.5]. We do not prove this. For example $\beta D$ is projective for each discrete space $D$.

::: check chk:stch-c-star
1. The sets $\mathbb{N}$ and $\{ n + \frac{1}{n+2} : n \in \mathbb{N} \}$ are disjoint closed sets of $\mathbb{R}$. Do their closures in $\beta \mathbb{R}$ meet? Do their closures in $[-\infty, \infty]$ meet?
2. Show that a discrete space is extremally disconnected, and that $\mathbb{R}$ is not.
3. Does the sequence $0, 2, 4, \dots$ converge in $\beta \mathbb{N}$?
:::
