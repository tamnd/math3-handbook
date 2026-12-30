---
title: Archimedean groups
---

::: definition def:ogh-archimedean (Archimedean ordered group) {lean="none: Mathlib has the classes Archimedean, for an AddCommMonoid, and MulArchimedean, which needs a CommMonoid, at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
An **Archimedean ordered group** is an ordered group $G$ such that for all $a, b \in G$ with $1 < a$ there is an $n \ge 1$ with $b < a^n$. We then also call $G$ Archimedean.
:::

In an additive group the condition reads $b < na$. Each subgroup of $(\mathbb{R}, +)$ is Archimedean. Indeed, for $a > 0$ the [[archimedean-property|Archimedean property]] gives an $n$ with $n > b/a$, so $na > b$ (@thm:reals-archimedean). By @sec:ogh-opening, $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order is not Archimedean, with $a = (0, 1)$ and $b = (1, 0)$.

Let $1 < f$. Then $f^k < f^{k+1}$ for each integer $k$, so the powers of $f$ increase. In an Archimedean group they also catch each element. For each $g \in G$ there is exactly one integer $m$ with
$$ f^m \le g < f^{m+1} . $$ {#eq:ogh-floor}
Indeed, some $n$ has $g < f^n$, and some $n'$ has $g^{-1} < f^{n'}$. The second gives $1 < g f^{n'}$, so $f^{-n'} < g$. The set of the $k$ with $f^k \le g$ is therefore nonempty and bounded above by $n$. Since the powers increase, its largest element $m$ satisfies @eq:ogh-floor. If $m < m'$ both satisfy it, then $f^{m'} \le g < f^{m+1} \le f^{m'}$, which is impossible. Clay and Rolfsen pose this fact as a problem [@clayrolfsen2015, Problem 2.3, p. 17].

::: proposition prop:ogh-discrete (A least positive element) {lean="none: for abelian groups Mathlib has LinearOrderedCommGroup.multiplicative_int_orderMonoidIso_of_isLeast_one_lt and LinearOrderedAddCommGroup.int_orderAddMonoidIso_of_isLeast_pos at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an Archimedean ordered group. Suppose there is a least element $p$ among the elements $g > 1$. Then $n \mapsto p^n$ is an isomorphism of ordered groups from $\mathbb{Z}$ onto $G$.
:::

::: proof
The map is a homomorphism, and it is strictly increasing since $1 < p$. So it is injective, and $n \le n'$ holds exactly when $p^n \le p^{n'}$. Let $g \in G$. By @eq:ogh-floor there is an $n$ with $p^n \le g < p^{n+1}$. Multiply on the left by $p^{-n}$: $1 \le p^{-n} g < p$. No element lies strictly between $1$ and $p$, so $p^{-n} g = 1$ and $g = p^n$.
:::

::: lemma lem:ogh-halves (Halves) {lean="none: for Archimedean abelian groups Mathlib has the related LinearOrderedAddCommGroup.discrete_or_denselyOrdered at commit fc4f59e577f; the tie waits for Math3/A14/Ch05OrderedGroups.lean"}
Let $G$ be an ordered group with no least element among the elements $g > 1$. Then for each $g > 1$ there is an $f > 1$ with $f^2 \le g$.
:::

::: proof
Since $g$ is not the least element above $1$, there is an $h$ with $1 < h < g$. Multiply $h < g$ on the left by $h^{-1}$: $1 < h^{-1} g$. Let $f = \min(h, h^{-1} g)$, so $f > 1$. If $f = h$, then $h \le h^{-1} g$, and multiplying by $h$ on the left gives $f^2 = h h \le g$. If $f = h^{-1} g$, then $f \le h$, and multiplying by $f$ on the right gives $f^2 \le h f = g$. @fig:ogh-halves shows the choice of $f$ in $(\mathbb{Q}, +)$.
:::

For example, let $G = \mathbb{Z}[1/2]$, the additive group of the fractions $k/2^j$. It has no least positive element, since $0 < 2^{-j-1} < 2^{-j}$. Take $g = 1$ and $h = 3/4$. Then $g - h = 1/4$, so $f = 1/4$ and $2f = 1/2 \le g$.

::: figure fig:ogh-halves {fig=a14-ogh-halves width=0.8}
@lem:ogh-halves in $(\mathbb{Q}, +)$ with $g = 1$. For $h = 1/3$ the two pieces are $h = 1/3$ and $g - h = 2/3$. The smaller one $f = 1/3$ satisfies $2f \le g$.
:::

The lemma does not need the Archimedean property. In $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order, the element $(0, 1)$ is the least element above $(0, 0)$, so the lemma says nothing there.

::: check chk:ogh-archimedean

1. Is the subgroup $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ of $\mathbb{R}$ Archimedean? Does it have a least positive element?
2. In $(\mathbb{Z}, +)$ with $f = 3$, find the integer $m$ of @eq:ogh-floor for $g = -7$.
:::
