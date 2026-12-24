---
title: Consequences
---

A theorem on zeros is also a theorem on values and on equivalence. We draw these conclusions for $\mathbb{Q}$ now. In this section all forms are nondegenerate.

::: corollary cor:lhmk-meyer (Meyer's theorem) {lean="none: the proof needs the Hasse-Minkowski theorem, which Mathlib does not have"}
Let $Q$ be a quadratic form of rank $n \geq 5$ over $\mathbb{Q}$ that takes positive and negative values. Then $Q$ has a zero over $\mathbb{Q}$.
:::

::: proof
Over $\mathbb{R}$ there is a zero because $Q$ is indefinite. Over each $\mathbb{Q}_p$ there is a zero by @thm:lqfm-isotropy. So @thm:lhmk-hasse-minkowski gives a zero over $\mathbb{Q}$.
:::

**Meyer's theorem** was known before the theorem of Hasse and Minkowski. It says that the finite places do no harm from five variables on. The bound $5$ is best: $x^2 + y^2 + z^2 - 7w^2$ is indefinite and has no zero, by @ex:lhmk-one-bad-place.

::: corollary cor:lhmk-represents (Values) {lean="none: the proof needs the Hasse-Minkowski theorem, which Mathlib does not have"}
Let $Q$ be a form over $\mathbb{Q}$ and $a \in \mathbb{Q}^\times$. Then $Q$ represents $a$ over $\mathbb{Q}$ if and only if $Q$ represents $a$ over $\mathbb{Q}_v$ for each place $v$.
:::

::: proof
By @cor:lqfm-represents this is a statement on the zeros of $Q \perp \langle -a \rangle$, over $\mathbb{Q}$ and over each $\mathbb{Q}_v$.
:::

## Equivalence

::: theorem thm:lhmk-equivalence (Equivalence at all places) {lean="none: the proof needs the Hasse-Minkowski theorem, which Mathlib does not have"}
Let $Q$ and $Q'$ be forms of the same rank over $\mathbb{Q}$. They are equivalent over $\mathbb{Q}$ if and only if they are equivalent over $\mathbb{Q}_v$ for each place $v$.
:::

::: proof
One direction is immediate. For the other direction we use induction on the rank $n$. For $n = 0$ there is nothing to prove. Let $n \geq 1$, and let $Q$ and $Q'$ be equivalent over each $\mathbb{Q}_v$. Choose a number $a \in \mathbb{Q}^\times$ that $Q$ represents over $\mathbb{Q}$. Then $Q$ represents $a$ over each $\mathbb{Q}_v$, and so does $Q'$. By @cor:lhmk-represents $Q'$ represents $a$ over $\mathbb{Q}$. So by @eq:lqfm-split
$$ Q \cong \langle a \rangle \perp Q_1 , \qquad Q' \cong \langle a \rangle \perp Q_1' $$
over $\mathbb{Q}$. Over each $\mathbb{Q}_v$ we may cancel $\langle a \rangle$ by @thm:lqfm-cancellation. So $Q_1$ and $Q_1'$ are equivalent over each $\mathbb{Q}_v$. By the induction hypothesis they are equivalent over $\mathbb{Q}$, and so are $Q$ and $Q'$.
:::

Over $\mathbb{Q}_p$ a form is known from its rank, its discriminant and its Hasse invariant (@thm:lqfm-classification). Over $\mathbb{R}$ it is known from its signature $(r, s)$. So the class of $Q$ over $\mathbb{Q}$ is given by
$$ n , \qquad d(Q) \in \mathbb{Q}^\times/\mathbb{Q}^{\times 2} , \qquad (r, s) , \qquad \varepsilon_v(Q) \text{ for all } v . $$ {#eq:lhmk-invariants}
It is enough to know $d(Q)$ in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$, since it gives the discriminant in each $\mathbb{Q}_v^\times/\mathbb{Q}_v^{\times 2}$. Only finitely many signs $\varepsilon_v(Q)$ are $-1$.

::: example ex:lhmk-equivalence (Two pairs of binary forms)
1. The forms $x^2 + 15y^2$ and $3x^2 + 5y^2$ have the discriminant $15$. The first has all signs $(1, 15)_v = 1$. For the second, $(3, 5)_3 = \left(\frac53\right) = -1$ and $(3, 5)_5 = \left(\frac35\right) = -1$. So they are not equivalent over $\mathbb{Q}$. They differ at the places $3$ and $5$ and are equivalent at all others.
2. The forms $2x^2 + 3y^2$ and $5x^2 + 30y^2$ have the discriminants $6$ and $150 = 6 \cdot 5^2$. For $(2, 3)$ and for $(5, 30)$ the signs are $-1$ exactly at $2$ and $3$. Both are positive definite. So they are equivalent. A basis that shows it consists of $(1, 1)$ with the value $2 + 3 = 5$, and $(3, -2)$ with the value $18 + 12 = 30$. The two vectors are orthogonal, since $2 \cdot 3 - 3 \cdot 2 = 0$.
:::

## Which invariants occur?

There are relations between the invariants. The signs $\varepsilon_v$ have the product $1$, because they are products of symbols. The next theorem says that this is the only relation between different places.

::: theorem thm:lhmk-existence (Forms with given invariants) {lean="none: the proof needs the Hasse-Minkowski theorem, which Mathlib does not have"}
Let $n \geq 1$, $d \in \mathbb{Q}^\times$, $r, s \geq 0$ with $r + s = n$, and let $\varepsilon_v \in \{1, -1\}$ for each place $v$. There is a form over $\mathbb{Q}$ of rank $n$ with discriminant $d$, signature $(r, s)$ and Hasse invariants $\varepsilon_v$ if and only if the following conditions hold:

1. almost all $\varepsilon_v$ are $1$, and $\prod_v \varepsilon_v = 1$;
2. if $n = 1$, then all $\varepsilon_v$ are $1$; if $n = 2$, then $\varepsilon_v = 1$ for each $v$ such that $-d$ is a square in $\mathbb{Q}_v$;
3. the sign of $d$ is $(-1)^s$, and $\varepsilon_\infty = (-1)^{s(s - 1)/2}$.
:::

::: proof
*The conditions are necessary.* Condition 1 is the product formula. Condition 2 is @prop:lqfm-existence for primes. For $v = \infty$ and $n = 2$, a form with $d < 0$ is indefinite and has $\varepsilon_\infty = 1$. For condition 3 write the form over $\mathbb{R}$ as $\langle 1, \dots, 1, -1, \dots, -1 \rangle$. The symbol of a pair is $-1$ exactly if both entries are $-1$, and there are $s(s - 1)/2$ such pairs.

*The conditions are sufficient.* We go up with $n$. We first note a fact for $n \leq 3$: the signs of $d$ and $\varepsilon_\infty$ determine $s$. For $s = 0, 1, 2, 3$ the pairs $\bigl( (-1)^s, (-1)^{s(s - 1)/2} \bigr)$ are $(1, 1)$, $(-1, 1)$, $(1, -1)$ and $(-1, -1)$, and they are different. So for $n \leq 3$ a form with the right $d$ and the right $\varepsilon_v$ has the right signature.

*Rank $1$.* The form $\langle d \rangle$ has the invariants.

*Rank $2$.* For each $v$ there is an $x_v \in \mathbb{Q}_v^\times$ with $(-d, x_v)_v = \varepsilon_v$. If $-d$ is a square in $\mathbb{Q}_v$, then $x_v = 1$ is good by condition 2. If not, then both signs occur. By condition 1 and @thm:lhmk-given-symbols with $a_1 = -d$ there is an $x \in \mathbb{Q}^\times$ with $(-d, x)_v = \varepsilon_v$ for all $v$. The form $\langle x, xd \rangle$ has the discriminant $d$ and the Hasse invariants
$$ (x, xd)_v = (x, -x)_v\,(x, -d)_v = \varepsilon_v . $$

*Rank $3$.* Let $B$ be the set of places with $\varepsilon_v = -(-d, -1)_v$. By condition 1 and the product formula it is finite. By weak approximation there is a $c \in \mathbb{Q}^\times$ such that $-cd$ is not a square in $\mathbb{Q}_v$ for each $v \in B$. We look for a form $g$ of rank $2$ with
$$ d(g) = cd , \qquad \varepsilon_v(g) = \varepsilon_v \cdot (c, -d)_v . $$ {#eq:lhmk-rank-two-part}
Condition 1 holds for $g$ by the product formula. For condition 2 let $-cd$ be a square in $\mathbb{Q}_v$. Then $v \notin B$, and $c$ and $-d$ are in the same square class. So $(c, -d)_v = (-d, -d)_v = (-d, -1)_v = \varepsilon_v$, and $\varepsilon_v(g) = 1$. For $v = \infty$ this shows that the case $d(g) < 0$, $\varepsilon_\infty(g) = -1$ does not occur. The other three cases belong to the signatures $(2, 0)$, $(1, 1)$ and $(0, 2)$, so condition 3 holds for one of them. By rank $2$ the form $g$ exists. Now $\langle c \rangle \perp g$ has the discriminant $c \cdot cd = d$ and by @eq:lqfm-hasse-sum the invariants
$$ \varepsilon_v(g) \cdot (c, cd)_v = \varepsilon_v \cdot (c, -d)_v \cdot (c, -d)_v = \varepsilon_v . $$

*Rank $n \geq 4$.* We use induction. Condition 2 is empty for the rank $n - 1 \geq 3$. If $r \geq 1$, then the numbers $d$, $(r - 1, s)$ and $\varepsilon_v$ satisfy the conditions for rank $n - 1$. Let $f$ be a form with these invariants. Then $\langle 1 \rangle \perp f$ has the given ones, because $(1, d)_v = 1$. If $r = 0$, then $s = n$. We look for a form $f$ of rank $n - 1$ with
$$ d(f) = -d , \qquad \varepsilon_v(f) = \varepsilon_v \cdot (-1, -d)_v \quad \text{and signature } (0, n - 1) . $$
Condition 1 holds. The sign of $-d$ is $(-1)^{n - 1}$, so $(-1, -d)_\infty = (-1)^{n - 1}$. The exponent of $\varepsilon_\infty(f)$ is $\frac{n(n - 1)}2 - (n - 1) = \frac{(n - 1)(n - 2)}2$ modulo $2$, and this is condition 3. So $f$ exists, and $\langle -1 \rangle \perp f$ has the given invariants.
:::

::: example ex:lhmk-existence (A definite form with one bad prime)
We look for a positive definite form of rank $3$ with $d = 1$ that has a zero in $\mathbb{Q}_p$ for all $p$ except $p = 3$. By @thm:lqfm-isotropy it must have $\varepsilon_v = (-1, -1)_v$ for $v \neq 3, \infty$ and $\varepsilon_3 = -(-1, -1)_3 = -1$. So $\varepsilon_2 = \varepsilon_3 = -1$, and all other signs are $1$. The product is $1$, and condition 3 holds with $s = 0$. So there is such a form, and it is unique up to equivalence over $\mathbb{Q}$.

It is $x^2 + 3y^2 + 3z^2$. Its discriminant is $9$, and its invariants are $(3, 3)_v = (3, -1)_v$, with $-1$ exactly at $2$ and $3$. At the place $2$ there is a zero, because $1^2 \cdot 3 + 2^2 \cdot 3 = 15$ and $-15 \equiv 1 \pmod 8$ is a square in $\mathbb{Q}_2$.
:::

::: check chk:lhmk-consequences
1. For which whole numbers $c \geq 1$ does $x^2 + y^2 + z^2 + w^2 - cu^2$ have a zero over $\mathbb{Q}$?
2. Are $x^2 + 6y^2$ and $2x^2 + 3y^2$ equivalent over $\mathbb{Q}$?
3. Is there a positive definite form of rank $4$ over $\mathbb{Q}$ with $d = 1$ that has a zero in $\mathbb{Q}_p$ for all primes $p$?
:::
