---
title: Compactifications
---

This section orders the compactifications of a space and finds $\beta X$ at the top. It ends with zero sets, the closed sets that Section 3.3 uses to build $\beta X$.

## Compactifications and their order

::: definition def:stch-compactification (Compactification) {lean="none: Mathlib has StoneCech and OnePoint; general compactifications are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
A **compactification** of a space $X$ is a pair $(K, e)$ of a compact Hausdorff space $K$ and an embedding $e \colon X \to K$ with dense image. The set $K \setminus e(X)$ is its remainder.
:::

We often identify $X$ with $e(X)$. A compact Hausdorff space is normal (@thm:sax-compact-normal), so it is completely regular, and so are its subspaces (@prop:ury-hierarchy). So a space with a compactification is completely regular. Conversely, G1 gave each completely regular space its Stone-Čech compactification (@thm:tych-stone-cech). So the spaces with a compactification are exactly the completely regular spaces, which we also call Tychonoff spaces. They are $T_1$ by @def:ury-completely-regular.

For the Stone-Čech compactification we write $X^* = \beta X \setminus X$. This is the **remainder of the Stone-Čech compactification**. For the discrete space $\mathbb{N}$ it is $\mathbb{N}^*$, the set of free ultrafilters (@thm:tych-beta-n).

::: definition def:stch-order (The order of compactifications) {lean="none: Mathlib has StoneCech and OnePoint; the order is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $(K_1, e_1)$ and $(K_2, e_2)$ be compactifications of $X$. We write $(K_1, e_1) \ge (K_2, e_2)$ when there is a continuous map $g \colon K_1 \to K_2$ with $g \circ e_1 = e_2$. The two are equivalent when there is such a $g$ that is a homeomorphism.
:::

::: proposition prop:stch-order (Properties of the order) {lean="none: Mathlib has StoneCech and OnePoint; the order is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a Tychonoff space.

1. A map $g$ as in @def:stch-order is unique, and it maps $K_1$ onto $K_2$.
2. If $(K_1, e_1) \ge (K_2, e_2)$ and $(K_2, e_2) \ge (K_1, e_1)$, then the two are equivalent.
3. The Stone-Čech compactification is larger than or equal to each compactification of $X$.
4. If $X$ is locally compact and not compact, then each compactification of $X$ is larger than or equal to the one-point compactification.
:::

::: proof
1. Two such maps agree on the dense set $e_1(X)$, and $K_2$ is a Hausdorff space, so they are equal. The image $g(K_1)$ is compact, so closed in $K_2$, and it contains the dense set $e_2(X)$. So $g(K_1) = K_2$.

2. Let $g \colon K_1 \to K_2$ and $g' \colon K_2 \to K_1$ be the maps. Then $g' \circ g \circ e_1 = e_1$, so $g' \circ g$ and the identity of $K_1$ agree on $e_1(X)$. By part 1 for the pair $(K_1, e_1), (K_1, e_1)$, they are equal. In the same way $g \circ g' = \mathrm{id}$, so $g$ is a homeomorphism.

3. Let $(K, e)$ be a compactification. By @def:tych-stone-cech the map $e \colon X \to K$ extends to a continuous $\bar{e} \colon \beta X \to K$ with $\bar{e} \circ \iota = e$.

4. Let $(K, e)$ be a compactification. First, $e(X)$ is open in $K$. Let $x \in X$, and let $U$ be an open neighbourhood of $x$ with compact closure $C$ in $X$. Write $e(U) = V \cap e(X)$ with $V$ open in $K$. Since $e(X)$ is dense, $V \subseteq \overline{V \cap e(X)} = \overline{e(U)} \subseteq e(C)$, as $e(C)$ is compact and so closed. So $V \subseteq e(X)$. Now let $g$ be $e^{-1}$ on $e(X)$ and $\infty$ on $K \setminus e(X)$. It is continuous at the points of the open set $e(X)$. A neighbourhood of $\infty$ contains a set $(X \setminus C) \cup \{ \infty \}$ with $C \subseteq X$ compact (@def:tcpt-one-point), and its preimage under $g$ is the open set $K \setminus e(C)$. So $g$ is continuous, and $g \circ e$ is the inclusion of $X$.
:::

For $X = (0, 1)$ the four compactifications of Section 3.1 form a chain (@fig:stch-order). The circle is at the bottom by part 4, and $\beta (0, 1)$ is at the top by part 3. No two of them are equivalent, since each map in the chain is not injective.

::: figure fig:stch-order {fig=g27-stch-order width=0.9}
The order of four compactifications of $(0, 1)$. Each arrow is a continuous map onto the next space that is the identity on $(0, 1)$. The map from $S$ to $[0, 1]$ is the first coordinate, and the map from $[0, 1]$ to $S^1$ glues the two ends.
:::

## C*-embedded subsets

::: definition def:stch-c-embedded (C*-embedded and C-embedded sets) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $A$ be a subspace of a space $X$. The set $A$ is **C*-embedded** in $X$ when each bounded continuous $f \colon A \to \mathbb{R}$ is the restriction of a continuous $g \colon X \to \mathbb{R}$. It is C-embedded when this holds for all continuous $f \colon A \to \mathbb{R}$.
:::

If $f$ is bounded by $M$ and $g$ extends it, then $\max(-M, \min(g, M))$ is a bounded extension. A closed subset of a normal space is C-embedded and C*-embedded, by the Tietze extension theorem (@thm:ury-tietze, @thm:ury-tietze-unbounded). The interval $(0, 1)$ is not C*-embedded in $[0, 1]$, since $\sin(1/t)$ does not extend.

The next result is the form of the definition of $\beta X$ that this chapter uses most.

::: proposition prop:stch-c-star-criterion (Stone-Čech compactifications by C*-embedding) {lean="none: Mathlib defines StoneCech by ultrafilters; this criterion is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $(K, e)$ be a compactification of a Tychonoff space $X$. Then $(K, e)$ is a Stone-Čech compactification of $X$ in the sense of @def:tych-stone-cech exactly when $e(X)$ is C*-embedded in $K$.
:::

::: proof
Suppose that $(K, e)$ is a Stone-Čech compactification, and let $f \colon e(X) \to \mathbb{R}$ be continuous with values in $[-M, M]$. Then $f \circ e$ maps $X$ into the compact space $[-M, M]$, so it extends to a continuous $\bar{f}$ on $K$ with $\bar{f} \circ e = f \circ e$. So $\bar{f}$ extends $f$.

Conversely, suppose that $e(X)$ is C*-embedded, and let $f \colon X \to L$ be continuous, with $L$ compact and Hausdorff. By @thm:ury-cube-embedding there is an embedding $j \colon L \to [0, 1]^S$ for a set $S$. For $s \in S$ the coordinate $j_s \circ f \circ e^{-1}$ is a bounded continuous function on $e(X)$. It extends to a continuous function on $K$, and we cut it to $[0, 1]$ as above. Together these extensions form a continuous $F \colon K \to [0, 1]^S$ with $F \circ e = j \circ f$. The set $j(L)$ is compact, so closed in the cube. Hence
$$ F(K) = F\bigl(\overline{e(X)}\bigr) \subseteq \overline{F(e(X))} \subseteq j(L) . $$
So $\bar{f} = j^{-1} \circ F$ is a continuous map $K \to L$ with $\bar{f} \circ e = f$. It is unique, since two such maps agree on the dense set $e(X)$.
:::

## Zero sets

::: definition def:stch-zero-set (Zero set) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a space and $f \colon X \to \mathbb{R}$ continuous. The **zero set** of $f$ is $Z(f) = \{ x \in X : f(x) = 0 \}$. Its complement is a cozero set. Two sets $A, B \subseteq X$ are completely separated when there is a continuous $h \colon X \to [0, 1]$ with $h = 0$ on $A$ and $h = 1$ on $B$.
:::

::: lemma lem:stch-zero-sets (The algebra of zero sets) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a space and $f, g, f_1, f_2, \dots$ continuous real functions on $X$.

1. $Z(f) = Z(\min(\lvert f \rvert, 1))$, so each zero set is the zero set of a function with values in $[0, 1]$.
2. $Z(f) \cup Z(g) = Z(f g)$ and $Z(f) \cap Z(g) = Z(\lvert f \rvert + \lvert g \rvert)$. A countable intersection of zero sets is a zero set.
3. For $r \in \mathbb{R}$, the sets $\{ f \ge r \}$ and $\{ f \le r \}$ are zero sets.
4. Two disjoint zero sets $Z_1, Z_2$ are completely separated. There are zero sets $W_1, W_2$ with $W_1 \cup W_2 = X$, $W_1 \cap Z_1 = \varnothing$ and $W_2 \cap Z_2 = \varnothing$.
5. Let $X$ be Tychonoff, $F \subseteq X$ closed and $x \notin F$. There is a zero set $W \supseteq F$ with $x \notin W$, and the complement of $W$ is an open neighbourhood of $x$. So the zero sets form a base of the closed sets.
:::

::: proof
1. Both functions vanish at the same points.

2. A product of reals is $0$ exactly when one factor is $0$, and a sum of two numbers that are not negative is $0$ exactly when both are. For the countable case, take $0 \le g_n \le 1$ with $Z(g_n) = Z(f_n)$ by part 1. The series $g = \sum_{n \ge 1} 2^{-n} g_n$ converges uniformly, so $g$ is continuous, and $g(x) = 0$ exactly when each $g_n(x) = 0$.

3. $\{ f \ge r \} = Z(\min(f - r, 0))$ and $\{ f \le r \} = Z(\max(f - r, 0))$.

4. Write $Z_1 = Z(f)$ and $Z_2 = Z(g)$ with $f, g \ge 0$. Then $f + g > 0$ on $X$, and $h = f / (f + g)$ is continuous with values in $[0, 1]$, with $h = 0$ on $Z_1$ and $h = 1$ on $Z_2$. Put $W_1 = \{ h \ge \tfrac12 \}$ and $W_2 = \{ h \le \tfrac12 \}$, which are zero sets by part 3.

5. By @def:ury-completely-regular there is a continuous $f \colon X \to [0, 1]$ with $f(x) = 0$ and $f = 1$ on $F$. Put $W = \{ f \ge \tfrac12 \}$. Each closed set is the intersection of the zero sets that contain it.
:::

The family of zero sets is closed under finite unions and countable intersections, and by part 5 it holds all the information of the topology of a Tychonoff space. In a metric space each closed set is a zero set (@exr:stch-metric-zero). In $[0, \omega_1]$ the closed set $\{ \omega_1 \}$ is not one.

::: check chk:stch-compactifications
1. Why are the compactifications $[0, 1]$ and $S^1$ of $(0, 1)$ not equivalent?
2. Find a continuous function on $\mathbb{R}$ with zero set $\mathbb{Z}$, and one with zero set $[0, \infty)$.
3. Show that $\{ \omega_1 \}$ is not a zero set of $[0, \omega_1]$. Use that a zero set is a countable intersection of open sets, and that a countable set of countable ordinals has a countable supremum.
:::
