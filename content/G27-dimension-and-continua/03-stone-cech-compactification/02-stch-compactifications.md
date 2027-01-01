---
title: Compactifications
---

This section orders the compactifications of a space and finds $\beta X$ at the top. It ends with zero sets, the closed sets from which Section 3.3 builds $\beta X$.

## Compactifications and their order

::: definition def:stch-compactification (Compactification) {lean="none: Mathlib has StoneCech and OnePoint; general compactifications are not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
A **compactification** of a space $X$ is a pair $(K, e)$ of a compact Hausdorff space $K$ and an embedding $e \colon X \to K$ with dense image. The set $K \setminus e(X)$ is its remainder.
:::

We often identify $X$ with $e(X)$. Compact Hausdorff spaces and their subspaces are completely regular (@thm:sax-compact-normal, @prop:ury-hierarchy). So by @thm:tych-stone-cech the spaces with a compactification are the completely regular spaces, which we call Tychonoff spaces. They are $T_1$ (@def:ury-completely-regular).

We write $X^* = \beta X \setminus X$, the **remainder of the Stone-Čech compactification**. For the discrete space $\mathbb{N}$ it is $\mathbb{N}^*$, the set of free ultrafilters (@thm:tych-beta-n).

::: definition def:stch-order (The order of compactifications) {lean="none: Mathlib has StoneCech and OnePoint; the order is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $(K_1, e_1)$ and $(K_2, e_2)$ be compactifications of $X$. We write $(K_1, e_1) \ge (K_2, e_2)$ when there is a continuous map $g \colon K_1 \to K_2$ with $g \circ e_1 = e_2$. The two are equivalent when there is such a $g$ that is a homeomorphism.
:::

::: proposition prop:stch-order (Properties of the order) {lean="none: Mathlib has StoneCech and OnePoint; the order is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a Tychonoff space.

1. A map $g$ as in @def:stch-order is unique, and it maps $K_1$ onto $K_2$.
2. The Stone-Čech compactification is larger than or equal to each compactification of $X$.
3. If $X$ is locally compact and not compact, then each compactification $(K, e)$ of $X$ is larger than or equal to the one-point compactification, and $e(X)$ is open in $K$.
:::

::: proof
1. Two such maps agree on the dense set $e_1(X)$, and $K_2$ is a Hausdorff space, so they are equal. The image $g(K_1)$ is compact, so closed, and it contains the dense set $e_2(X)$.

2. By @def:tych-stone-cech, $e \colon X \to K$ extends to a continuous $\bar{e} \colon \beta X \to K$ with $\bar{e} \circ \iota = e$.

3. Let $x \in X$, and let $U \ni x$ be open with compact closure $C$ in $X$ (by @def:tcpt-locally-compact, $x \in U \subseteq D$ with $D$ compact; $D$ is closed since $X$ is Hausdorff, so $C = \overline{U} \subseteq D$ is compact). Write $e(U) = V \cap e(X)$ with $V$ open in $K$. As $e(X)$ is dense and $e(C)$ is closed, $V \subseteq \overline{e(U)} \subseteq e(C)$. So $e(X)$ is open. Let $g$ be $e^{-1}$ on $e(X)$ and $\infty$ on $K \setminus e(X)$. It is continuous on the open set $e(X)$. A neighbourhood of $\infty$ contains a set $(X \setminus C) \cup \{ \infty \}$ with $C$ compact (@def:tcpt-one-point), and its preimage is the open set $K \setminus e(C)$. So $g$ is continuous.
:::

For $X = (0, 1)$ the four compactifications of Section 3.1 form a chain (@fig:stch-order), with the circle at the bottom by part 3 and $\beta (0, 1)$ at the top by part 2. No map in the chain is injective, so no two are equivalent.

::: figure fig:stch-order {fig=g27-stch-order width=0.9}
The order of four compactifications of $(0, 1)$. Each arrow is a continuous map onto the next space that is the identity on $(0, 1)$. The map from $S$ to $[0, 1]$ is the first coordinate, and the map from $[0, 1]$ to $S^1$ glues the two ends.
:::

## C\*-embedded subsets

::: definition def:stch-c-embedded (C*-embedded and C-embedded sets) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $A$ be a subspace of a space $X$. The set $A$ is **C*-embedded** in $X$ when each bounded continuous $f \colon A \to \mathbb{R}$ is the restriction of a continuous $g \colon X \to \mathbb{R}$. It is C-embedded when this holds for all continuous $f \colon A \to \mathbb{R}$.
:::

If $\lvert f \rvert \le M$ and $g$ extends $f$, then $\max(-M, \min(g, M))$ is a bounded extension. By the Tietze theorem (@thm:ury-tietze, @thm:ury-tietze-unbounded), a closed subset of a normal space is C-embedded. The interval $(0, 1)$ is not C*-embedded in $[0, 1]$.

::: proposition prop:stch-c-star-criterion (Stone-Čech compactifications by C*-embedding) {lean="none: Mathlib defines StoneCech by ultrafilters; this criterion is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $(K, e)$ be a compactification of a Tychonoff space $X$. Then $(K, e)$ is a Stone-Čech compactification of $X$ in the sense of @def:tych-stone-cech exactly when $e(X)$ is C*-embedded in $K$.
:::

::: proof
If $(K, e)$ is a Stone-Čech compactification and $f \colon e(X) \to [-M, M]$ is continuous, then the extension of $f \circ e$ to $K$ extends $f$.

Conversely, let $e(X)$ be C*-embedded, and let $f \colon X \to L$ be continuous, with $L$ compact and Hausdorff. By @thm:ury-cube-embedding there is an embedding $j \colon L \to [0, 1]^S$. Each coordinate $j_s \circ f \circ e^{-1}$ extends to a continuous function on $K$ with values in $[0, 1]$, as above. Together they form a continuous $F \colon K \to [0, 1]^S$ with $F \circ e = j \circ f$. As $j(L)$ is closed,
$$ F(K) = F\bigl(\overline{e(X)}\bigr) \subseteq \overline{F(e(X))} \subseteq j(L) . $$
So $\bar{f} = j^{-1} \circ F$ is continuous with $\bar{f} \circ e = f$. It is unique, since $e(X)$ is dense.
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
5. Let $X$ be Tychonoff, $F \subseteq X$ closed and $x \notin F$. There is a zero set $W \supseteq F$ with $x \notin W$. So each closed set is an intersection of zero sets.
:::

::: proof
1. Both functions vanish at the same points.

2. The first two claims are clear. For the countable case, take $0 \le g_n \le 1$ with $Z(g_n) = Z(f_n)$ by part 1. The series $g = \sum_{n \ge 1} 2^{-n} g_n$ converges uniformly, so $g$ is continuous, and $Z(g) = \bigcap_n Z(g_n)$.

3. $\{ f \ge r \} = Z(\min(f - r, 0))$ and $\{ f \le r \} = Z(\max(f - r, 0))$.

4. Write $Z_1 = Z(f)$ and $Z_2 = Z(g)$ with $f, g \ge 0$. Then $f + g > 0$, and $h = f / (f + g)$ separates $Z_1$ and $Z_2$. Put $W_1 = \{ h \ge \tfrac12 \}$ and $W_2 = \{ h \le \tfrac12 \}$.

5. By @def:ury-completely-regular there is a continuous $f \colon X \to [0, 1]$ with $f(x) = 0$ and $f = 1$ on $F$. Put $W = \{ f \ge \tfrac12 \}$.
:::

In a metric space each closed set is a zero set (@exr:stch-metric-zero), but $\{ \omega_1 \}$ is not a zero set of $[0, \omega_1]$.

::: check chk:stch-compactifications
1. Why are the compactifications $[0, 1]$ and $S^1$ of $(0, 1)$ not equivalent?
2. Find a continuous function on $\mathbb{R}$ with zero set $\mathbb{Z}$, and one with zero set $[0, \infty)$.
3. Show that $\{ \omega_1 \}$ is not a zero set of $[0, \omega_1]$. Use that a zero set is a countable intersection of open sets, and that a countable set of countable ordinals has a countable supremum.
:::
