---
title: Wallman's compactification and the countable ordinals
---

Wallman built a compact space from closed sets in place of zero sets [@wallman1938]. It is $\beta X$ exactly when $X$ is normal. Then we compute $\beta [0, \omega_1)$.

## Closed ultrafilters

In this part $X$ is a $T_1$ space. Closed filters and closed ultrafilters are defined as in @def:stch-z-filter, with closed sets in place of zero sets. Parts 1, 2 and 3 of @lem:stch-z-ultra hold for them with the same proofs.

::: definition def:stch-wallman (Wallman compactification) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a $T_1$ space. Its **Wallman compactification** $wX$ is the set of the closed ultrafilters on $X$. For a closed set $F$ put $F^w = \{ p \in wX : F \in p \}$, and give $wX$ the topology whose closed sets are the intersections of sets $F^w$. Put $\iota(x) = \{ F \text{ closed} : x \in F \}$.
:::

The family $\iota(x)$ is a closed ultrafilter: if $q \supseteq \iota(x)$ is a closed filter and $F \in q$, then $\{ x \} \in q$, since $X$ is $T_1$, so $\{ x \} \cap F \ne \varnothing$ and $F \in \iota(x)$.

::: theorem thm:stch-wallman (Wallman's theorem) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a $T_1$ space.

1. $wX$ is a compact $T_1$ space, and $\iota$ is an embedding with dense image.
2. $wX$ is a Hausdorff space exactly when $X$ is normal.
3. If $X$ is normal, then $(wX, \iota)$ is a Stone-Čech compactification of $X$.
:::

::: proof
1. Steps 1 and 2 of the proof of @thm:stch-z-construction work with closed sets in place of zero sets, so the sets $F^w$ form a base of closed sets and $wX$ is compact. A point $p$ is closed, since $\{ p \} = \bigcap_{F \in p} F^w$ by maximality. The map $\iota$ is injective, since $\{ x \} \in \iota(x) \setminus \iota(y)$ for $y \ne x$. Step 4 then works word for word.

2. Let $X$ be normal, and let $p \ne q$. By part 2 of @lem:stch-z-ultra there are disjoint closed sets $A \in p$ and $B \in q$. Normality gives disjoint open sets $U \supseteq A$ and $V \supseteq B$, and the closed sets $W_1 = X \setminus U$ and $W_2 = X \setminus V$ have $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ and $W_2 \cap B = \varnothing$. Step 3 of the proof of @thm:stch-z-construction now separates $p$ and $q$.

Conversely, let $wX$ be a Hausdorff space, and let $A, B$ be disjoint closed sets of $X$. Then $A^w \cap B^w = (A \cap B)^w = \varnothing$. The space $wX$ is normal (@thm:sax-compact-normal), so there are disjoint open sets $U \supseteq A^w$ and $V \supseteq B^w$. The disjoint open sets $\iota^{-1}(U)$ and $\iota^{-1}(V)$ contain $A$ and $B$.

3. By parts 1 and 2, $(wX, \iota)$ is a compactification. Let $f \colon X \to [a, b]$ be continuous, and for $p \in wX$ define $p_f$ as in Step 5 of the proof of @thm:stch-z-construction. The sets $f^{-1}(Z')$ are closed and $p$ is prime, so $p_f$ is a prime z-filter on $[a, b]$, and Step 5 gives a continuous extension of $f$ to $wX$. So $\iota(X)$ is C*-embedded, and @prop:stch-c-star-criterion applies, since a normal space is Tychonoff (@prop:ury-hierarchy).
:::

Let $X$ be normal, and let $A, B$ be closed in $X$. By part 3 we may take $\beta X = wX$. Step 4 gives $\overline{A} = A^w$ and $\overline{B} = B^w$, and $A^w \cap B^w = (A \cap B)^w = \overline{A \cap B}$. This proves @thm:stch-c-star, part 4.

For the Moore plane, which is completely regular but not normal (@prop:sax-moore-plane, @exr:ury-moore-cr), the Wallman space is compact and $T_1$ but not a Hausdorff space.

## The countable ordinals

Let $W = [0, \omega_1)$ with its order topology. It is normal (@prop:sax-well-ordered-normal) and not compact (@prop:tcpt-omega-one). Its Stone-Čech compactification adds one point.

::: theorem thm:stch-omega-one (The Stone-Čech compactification of the countable ordinals) {lean="none: Mathlib has the order topology on ordinals; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Each continuous $f \colon W \to \mathbb{R}$ is eventually constant: there is $\alpha < \omega_1$ such that $f$ is constant on $[\alpha, \omega_1)$.
2. $[0, \omega_1]$ is a Stone-Čech compactification of $W$, and it is also the one-point compactification.
:::

::: proof
1. Let $n \ge 1$. We claim that there is $\alpha_n < \omega_1$ with $\lvert f(\beta) - f(\gamma) \rvert < 1/n$ for all $\beta, \gamma \ge \alpha_n$. If not, we can choose $\beta_1 < \gamma_1 < \beta_2 < \gamma_2 < \cdots$ with $\lvert f(\beta_k) - f(\gamma_k) \rvert \ge 1/n$. Their supremum $\lambda$ is countable (@thm:crd-union-bound), and $\beta_k \to \lambda$ and $\gamma_k \to \lambda$. By continuity $f(\beta_k) - f(\gamma_k) \to 0$, which is false. The supremum $\alpha$ of the $\alpha_n$ is countable, and $f$ is constant on $[\alpha, \omega_1)$.

2. First, $[0, \omega_1]$ is compact. Let $\mathcal{U}$ be an open cover, and let $\beta$ be the least ordinal such that finitely many members of $\mathcal{U}$ cover $[\beta, \omega_1]$. It exists, since a member that contains $\omega_1$ contains an interval $(\delta, \omega_1]$. If $\beta = \delta + 1$, then finitely many members cover $[\delta, \omega_1]$. If $\beta$ is a limit, a member that contains $\beta$ contains an interval $(\delta, \beta]$, and finitely many members cover $[\delta + 1, \omega_1]$. Both are false, so $\beta = 0$. The space is a Hausdorff space, and $W$ is an open dense subspace with its order topology.

A bounded continuous $f$ on $W$ is constant, say $c$, on some $[\alpha, \omega_1)$ by part 1. With $f(\omega_1) = c$ it is constant on the neighbourhood $(\alpha, \omega_1]$ of $\omega_1$, so it is continuous. So $W$ is C*-embedded, and @prop:stch-c-star-criterion gives the first claim. The space $W$ is locally compact: each $\alpha < \omega_1$ lies in the open set $[0, \alpha + 1)$, which equals $[0, \alpha]$ and is closed in the compact space $[0, \omega_1]$. So the one-point compactification of $W$ is a Hausdorff space (@thm:tcpt-one-point, part 2). By @prop:stch-order, part 3, there is a continuous map from $[0, \omega_1]$ onto the one-point compactification that is the identity on $W$. It is a bijection, so a homeomorphism (@thm:tcpt-homeomorphism).
:::

::: example ex:stch-omega-one-map (An eventually constant map)
Put $f(n) = 1 - \frac{1}{n + 1}$ for $n < \omega$ and $f(\alpha) = 1$ for $\omega \le \alpha < \omega_1$. It is continuous, since $0$ and the successor ordinals are isolated, $f$ is constant near each limit $\lambda > \omega$, and $f \ge 1 - \frac{1}{n + 2}$ on $(n, \omega]$, which is a neighbourhood of $\omega$. Its extension has $f(\omega_1) = 1$ (@fig:stch-omega-one). Unlike $H^*$, the remainder $W^*$ is a single point.
:::

::: figure fig:stch-omega-one {fig=g27-stch-omega-one width=0.9}
The values of the map of @ex:stch-omega-one-map. The points $0, 1, 2, \dots$ crowd towards $\omega$, and so do the blocks $\omega \cdot k + n$ towards $\omega \cdot (k + 1)$. The values rise to $1$ on the first block and stay at $1$. The added point $\omega_1$, at the right, gets the value $1$.
:::

::: check chk:stch-wallman
1. Let $X$ be a compact $T_1$ space. Show that each closed ultrafilter is $\iota(x)$ for some $x$, so that $wX = \iota(X)$.
2. Show that the identity of $W$ is not the restriction of a continuous map $[0, \omega_1] \to W$. Why does this not contradict part 2?
3. Show that each continuous map $W \to \mathbb{R}$ is bounded.
:::
