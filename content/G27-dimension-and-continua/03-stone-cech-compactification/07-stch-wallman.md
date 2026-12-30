---
title: Wallman's compactification and the countable ordinals
---

Wallman built a compact space from closed sets in place of zero sets [@wallman1938]. It works for each $T_1$ space, and it is $\beta X$ exactly when $X$ is normal. Then we compute $\beta [0, \omega_1)$.

## Closed ultrafilters

In this part $X$ is a $T_1$ space. A closed filter on $X$ is a nonempty family of closed sets that does not contain $\varnothing$ and is closed under finite intersections and under closed supersets. A closed ultrafilter is a maximal closed filter. The proofs of parts 1, 2 and 3 of @lem:stch-z-ultra use only that the zero sets are closed under finite unions and intersections. So they hold for closed sets: each family of closed sets with the finite intersection property lies in a closed ultrafilter, a closed set that meets each member of a closed ultrafilter $p$ is in $p$, and closed ultrafilters are prime.

::: definition def:stch-wallman (Wallman compactification) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a $T_1$ space. Its **Wallman compactification** $wX$ is the set of the closed ultrafilters on $X$. For a closed set $F$ put $F^w = \{ p \in wX : F \in p \}$, and give $wX$ the topology whose closed sets are the intersections of sets $F^w$. Put $\iota(x) = \{ F \text{ closed} : x \in F \}$.
:::

The family $\iota(x)$ is a closed ultrafilter. Let $q \supseteq \iota(x)$ be a closed filter and $F \in q$. The set $\{ x \}$ is closed, since $X$ is $T_1$, so $\{ x \} \in q$ and $\{ x \} \cap F \ne \varnothing$. So $x \in F$, and $q = \iota(x)$.

::: theorem thm:stch-wallman (Wallman's theorem) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Let $X$ be a $T_1$ space.

1. $wX$ is a compact $T_1$ space, and $\iota$ is an embedding with dense image.
2. $wX$ is a Hausdorff space exactly when $X$ is normal.
3. If $X$ is normal, then $(wX, \iota)$ is a Stone-Čech compactification of $X$.
:::

::: proof
1. Steps 1 and 2 of the proof of @thm:stch-z-construction work with closed sets in place of zero sets: the sets $F^w$ form a base of closed sets, and $wX$ is compact. A point $p$ is closed, since $\{ p \} = \bigcap_{F \in p} F^w$: a $q$ in this intersection contains $p$, so $q = p$. If $x \ne y$, then $\{ x \} \in \iota(x)$ and $\{ x \} \notin \iota(y)$, so $\iota$ is injective. Step 4 then works word for word, with $\iota^{-1}(F^w) = F$ and $\overline{\iota(F)} = F^w$.

2. Let $X$ be normal, and let $p \ne q$. By the second property above there are disjoint closed sets $A \in p$ and $B \in q$. Normality gives disjoint open sets $U \supseteq A$ and $V \supseteq B$. The closed sets $W_1 = X \setminus U$ and $W_2 = X \setminus V$ have $W_1 \cup W_2 = X$, $W_1 \cap A = \varnothing$ and $W_2 \cap B = \varnothing$. Step 3 of the proof of @thm:stch-z-construction now separates $p$ and $q$.

Conversely, let $wX$ be a Hausdorff space, and let $A, B$ be disjoint closed sets of $X$. Then $A^w \cap B^w = (A \cap B)^w = \varnothing$. These are closed sets of the compact Hausdorff space $wX$, which is normal (@thm:sax-compact-normal). So there are disjoint open sets $U \supseteq A^w$ and $V \supseteq B^w$. Since $\iota(A) \subseteq A^w$ and $\iota(B) \subseteq B^w$, the disjoint open sets $\iota^{-1}(U)$ and $\iota^{-1}(V)$ contain $A$ and $B$. So $X$ is normal.

3. By parts 1 and 2, $(wX, \iota)$ is a compactification. Let $f \colon X \to [a, b]$ be continuous. For $p \in wX$ define $p_f$ from the zero sets $Z'$ of $[a, b]$ with $f^{-1}(Z') \in p$, as in Step 5 of the proof of @thm:stch-z-construction. The sets $f^{-1}(Z')$ are closed and $p$ is prime, so $p_f$ is a prime z-filter on $[a, b]$, and Step 5 works without change. It gives a continuous extension of $f$ to $wX$. So $\iota(X)$ is C*-embedded, and @prop:stch-c-star-criterion finishes the proof.
:::

For the Moore plane of G1, which is completely regular but not normal (@prop:sax-moore-plane), the Wallman space is compact and $T_1$ but not a Hausdorff space. So it is not a compactification in the sense of @def:stch-compactification.

## The countable ordinals

Let $W = [0, \omega_1)$ with its order topology. It is normal (@prop:sax-well-ordered-normal), and @prop:tcpt-omega-one shows that it is not compact. Its Stone-Čech compactification adds only one point.

::: theorem thm:stch-omega-one (The Stone-Čech compactification of the countable ordinals) {lean="none: Mathlib has the order topology on ordinals; this result is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Each continuous $f \colon W \to \mathbb{R}$ is eventually constant: there is $\alpha < \omega_1$ such that $f$ is constant on $[\alpha, \omega_1)$.
2. $[0, \omega_1]$ is a Stone-Čech compactification of $W$, and it is also the one-point compactification.
:::

::: proof
1. Let $n \ge 1$. We claim that there is $\alpha_n < \omega_1$ with $\lvert f(\beta) - f(\gamma) \rvert < 1/n$ for all $\beta, \gamma \ge \alpha_n$. If not, then above each countable ordinal there are $\beta < \gamma$ with $\lvert f(\beta) - f(\gamma) \rvert \ge 1/n$. Choose such pairs with $\beta_1 < \gamma_1 < \beta_2 < \gamma_2 < \cdots$. The supremum $\lambda$ of this countable set of countable ordinals is countable (@thm:crd-union-bound), so $\lambda < \omega_1$. Each neighbourhood $(\delta, \lambda]$ of $\lambda$ contains all $\beta_k$ and $\gamma_k$ from some $k$ on, so $\beta_k \to \lambda$ and $\gamma_k \to \lambda$. As $f$ is continuous, $f(\beta_k) - f(\gamma_k) \to 0$, which is false. Now let $\alpha$ be the supremum of the $\alpha_n$, again a countable ordinal. For $\beta, \gamma \ge \alpha$ we get $\lvert f(\beta) - f(\gamma) \rvert < 1/n$ for each $n$, so $f(\beta) = f(\gamma)$.

2. First, $[0, \omega_1]$ is compact. Let $\mathcal{U}$ be an open cover, and let $\beta$ be the least ordinal such that $[\beta, \omega_1]$ is covered by finitely many members of $\mathcal{U}$. It exists, since a member that contains $\omega_1$ contains an interval $(\delta, \omega_1]$. If $\beta = \delta + 1$, then $[\delta, \omega_1]$ is also covered by finitely many members. If $\beta$ is a limit ordinal, a member that contains $\beta$ contains an interval $(\delta, \beta]$, and then $[\delta + 1, \omega_1]$ is covered by finitely many members. Both contradict the choice of $\beta$, so $\beta = 0$. The space is a Hausdorff space, as an ordered space, and $W$ is an open dense subspace, since each interval $(\delta, \omega_1]$ meets $W$. On $W$ the subspace topology is the order topology, since $W$ is an open initial segment.

Let $f \colon W \to \mathbb{R}$ be bounded and continuous. By part 1 it is constant, say $c$, on some $[\alpha, \omega_1)$. Put $f(\omega_1) = c$. Then $f$ is constant on the neighbourhood $(\alpha, \omega_1]$ of $\omega_1$, so it is continuous. So $W$ is C*-embedded in $[0, \omega_1]$, and @prop:stch-c-star-criterion gives the first claim. By @prop:stch-order, part 4, there is a continuous map from $[0, \omega_1]$ onto the one-point compactification that is the identity on $W$. It is a bijection, since both remainders have one point, so it is a homeomorphism by @thm:tcpt-homeomorphism.
:::

::: example ex:stch-omega-one-map (An eventually constant map)
Put $f(n) = 1 - \frac{1}{n + 1}$ for $n < \omega$ and $f(\alpha) = 1$ for $\omega \le \alpha < \omega_1$. Each successor ordinal is isolated, and near a limit ordinal $\lambda > \omega$ the map is constant. At $\omega$ the neighbourhoods $(n, \omega]$ carry values in $(1 - \frac{1}{n + 2}, 1]$. So $f$ is continuous. It is constant from $\alpha = \omega$ on, and its extension to $\beta W = [0, \omega_1]$ has $f(\omega_1) = 1$ (@fig:stch-omega-one). In contrast to $H^*$, the remainder $W^*$ is a single point.
:::

::: figure fig:stch-omega-one {fig=g27-stch-omega-one width=0.9}
The values of the map of @ex:stch-omega-one-map. The points $0, 1, 2, \dots$ crowd towards $\omega$, and so do the blocks $\omega \cdot k + n$ towards $\omega \cdot (k + 1)$. The values rise to $1$ on the first block and stay at $1$. The added point $\omega_1$, at the right, gets the value $1$.
:::

::: check chk:stch-wallman
1. Let $X$ be a compact $T_1$ space. Show that each closed ultrafilter is $\iota(x)$ for some $x$, so that $wX = \iota(X)$.
2. Show that the identity of $W$ is not the restriction of a continuous map $[0, \omega_1] \to W$. Why does this not contradict part 2?
3. Show that each continuous map $W \to \mathbb{R}$ is bounded.
:::
