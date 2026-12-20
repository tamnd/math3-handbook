---
title: The Baire category theorem
---

The proof in @sec:cmpl-nested built a point that avoids each term of a sequence, with nested closed balls in a complete space. The same construction gives a point in each of countably many dense open sets. This is the theorem of Baire.

::: theorem thm:baire-category (Baire category theorem)
Let $X$ be a complete metric space, and let $U_1, U_2, U_3, \dots$ be dense open sets of $X$. Then the intersection $\bigcap_{n \ge 1} U_n$ is dense in $X$.
:::

::: proof
Let $W$ be a nonempty open set of $X$. We find a point of $\bigcap_n U_n$ in $W$. We write $\overline{B}(c, r) = \{ x : d(x, c) \le r \}$ for the closed ball. It is a closed set, of diameter at most $2r$. If the open ball $B(c, 2r)$ lies in an open set $V$, then $\overline{B}(c, r) \subseteq V$.

Since $U_1$ is dense, it meets the nonempty open set $W$, and $W \cap U_1$ is open and nonempty. So it contains an open ball $B(c_1, 2r_1)$ with $0 < r_1 \le 1$. Let $B_1 = \overline{B}(c_1, r_1)$, so that $B_1 \subseteq W \cap U_1$.

Let $n \ge 2$, and let $B_{n-1} = \overline{B}(c_{n-1}, r_{n-1})$ be chosen. The open ball $B(c_{n-1}, r_{n-1})$ is nonempty and open, and it meets the dense set $U_n$. So the open set $B(c_{n-1}, r_{n-1}) \cap U_n$ is nonempty, and it contains an open ball $B(c_n, 2r_n)$ with $0 < r_n \le r_{n-1}/2$. Let $B_n = \overline{B}(c_n, r_n)$. Then
$$ B_n \subseteq B_{n-1} \cap U_n , \qquad r_n \le 2^{1-n} . $$ {#eq:baire-nested}

The sets $B_n$ are nonempty, closed and nested, and their diameters are at most $2r_n \to 0$. Since $X$ is complete, they have a common point $x$ by Cantor's intersection theorem (@thm:cmpl-cantor-intersection). For each $n$, $x \in B_n \subseteq U_n$ by @eq:baire-nested, and $x \in B_1 \subseteq W$. So $W$ meets $\bigcap_n U_n$. Since $W$ was any nonempty open set, $\bigcap_n U_n$ is dense.
:::

::: lean thm:baire-category
:::

@fig:baire-nested-balls shows the construction in the plane, where each $U_n$ is the complement of a curve. The curves are closed and contain no disc, so their complements are dense open sets. Each new ball lies in the one before and misses the next curve.

::: figure fig:baire-nested-balls {fig=n3-baire-nested-balls width=0.8}
The proof of @thm:baire-category in the plane, with $U_n$ the complement of the curve $C_n$. (a) The ball $B_1$ misses the curve $C_1$, and the ball $B_2$ inside it misses $C_2$. (b) The dashed square of (a), enlarged: $B_3$ lies in $B_2$ and misses $C_3$, and $B_4$ lies in $B_3$ and misses $C_4$. Each radius is less than half the one before, so the balls close in on one point, which lies on none of the curves.
:::

The proof needs both hypotheses. In the space $\mathbb{Q}$, which is not complete, the sets $U_q = \mathbb{Q} \setminus \{q\}$ are open, and dense since no rational is isolated in $\mathbb{Q}$. There are countably many of them, and their intersection is empty. The proof also needs countably many sets: in $\mathbb{R}$ the dense open sets $\mathbb{R} \setminus \{x\}$, one for each real $x$, have an empty intersection.

## Equivalent forms

The theorem has several forms. They follow from @thm:baire-category and @prop:baire-residual-dense-open.

::: corollary cor:baire-category (Forms of the Baire category theorem)
Let $X$ be a nonempty complete metric space.

1. Each residual set of $X$ is dense in $X$. In particular it is nonempty.
2. No nonempty open set of $X$ is meagre in $X$. In particular $X$ is not meagre in itself.
3. If $X = \bigcup_{n \ge 1} F_n$ with each $F_n$ closed, then the open set $\bigcup_n \operatorname{int} F_n$ is dense in $X$. In particular some $F_n$ has a nonempty interior.
:::

::: proof
1. A residual set contains an intersection $\bigcap_n U_n$ of dense open sets by @prop:baire-residual-dense-open. This intersection is dense by @thm:baire-category, and so is each set that contains it. A dense subset of a nonempty space is nonempty.
2. Let $U$ be open, nonempty and meagre. Then $X \setminus U$ is residual, so it is dense by part 1. But it misses the nonempty open set $U$, which contradicts its density.
3. The set $A_n = F_n \setminus \operatorname{int} F_n$ is closed, as the intersection of $F_n$ with the closed set $X \setminus \operatorname{int} F_n$. Its interior is empty: an open set inside $A_n$ lies inside $F_n$, so inside $\operatorname{int} F_n$, and it also misses $\operatorname{int} F_n$. So each $A_n$ is nowhere dense. Let $V$ be the open set $X \setminus \overline{\bigcup_n \operatorname{int} F_n}$. Each point of $V$ lies in some $F_n$ and in no $\operatorname{int} F_n$, so it lies in some $A_n$. So $V \subseteq \bigcup_n A_n$ is meagre, and $V = \varnothing$ by part 2. This says that $\bigcup_n \operatorname{int} F_n$ is dense.
:::

::: lean cor:baire-category
:::

Part 3 is the form that most applications use. A complete space covered by countably many closed sets has a ball inside one of them. The uses in the next sections choose closed sets $F_n$ by a bound with the number $n$, and then part 3 gives a ball on which the bound holds.

## Baire spaces

The conclusion of @thm:baire-category speaks only of open sets and dense sets. It holds in some spaces that are not complete, and it gets a name.

::: definition def:baire-space (Baire space)
A metric space $X$ is a **Baire space** when each countable intersection of dense open sets of $X$ is dense in $X$.
:::

::: lean def:baire-space
:::

So @thm:baire-category says that each complete metric space is a Baire space. The proofs of @prop:baire-residual-dense-open and @cor:baire-category use only this property, so the corollary holds in each nonempty Baire space.

::: example ex:baire-spaces (Baire spaces)
1. The spaces $\mathbb{R}^n$, $C[a, b]$ with the uniform distance (@cor:cmpl-continuous-functions), the Banach spaces of Chapter 7, and the closed subsets of these spaces are complete (@thm:cmpl-closed-subspace). So they are Baire spaces.
2. The space $\mathbb{Q}$ is not a Baire space, as shown above. It is meagre in itself (@ex:baire-meagre).
3. The interval $(0, 1)$ with the distance $|x - y|$ is not complete. The map $h(t) = \tan(\pi t - \tfrac{\pi}{2})$ is a continuous bijection onto $\mathbb{R}$ with a continuous inverse. It maps open sets to open sets and dense sets to dense sets, in both directions. So $(0, 1)$ is a Baire space, since $\mathbb{R}$ is one.
:::

Example 3 shows that the Baire property is a property of the open sets, while completeness depends on the metric. A theorem of Alexandroff, proved in Chapter 1 of [@kechris1995], says that each $G_\delta$ subset of a complete metric space has a complete metric with the same open sets. So each such set is a Baire space.

## Category and size

In the language of Baire, a meagre set is of the first category, and a set that is not meagre is of the second category. The theorem says that a nonempty complete space is of the second category in itself, and this explains its name. A meagre set is small, and a residual set is large, in a sense that differs from size by counting. The Cantor set is uncountable and meagre. Chapter 13 introduces a third sense, the sets of measure zero. The two senses do not agree, and the book of Oxtoby compares them [@oxtoby1980].

::: check chk:baire-theorem
1. In the proof of @thm:baire-category, why are the closed balls $B_n$ used, and not the open balls $B(c_n, r_n)$?
2. Let $F_n = [\tfrac1n, 1]$ for $n \ge 1$, together with $F_0 = \{0\}$. These closed sets cover $[0, 1]$. Which of them have a nonempty interior?
3. Is the set $\mathbb{N}$ with the distance $|m - n|$ a Baire space?
:::
