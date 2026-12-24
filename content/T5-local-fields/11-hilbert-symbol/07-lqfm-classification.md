---
title: Zeros and classes
---

Rank, discriminant and Hasse invariant decide if a form has a zero, and they decide its class. We begin with the values of a form of rank $2$.

::: lemma lem:lqfm-binary-values (Values of a binary form) {lean="none: the proof needs the symbol as a norm condition, which this library has not stated yet"}
Let $K$ be a local field of characteristic not $2$, let $Q$ be a nondegenerate form of rank $2$ over $K$ and $x \in K^\times$. Then
$$ Q \text{ represents } x \quad \text{if and only if} \quad \bigl( x, -d(Q) \bigr) = \varepsilon(Q) . $$ {#eq:lqfm-binary-values}
If $d(Q) \neq -1$, then the numbers $x$ that $Q$ represents are a union of exactly half of the square classes.
:::

::: proof
Let $Q = \langle a, b \rangle$. The equation $ax_1^2 + bx_2^2 = x$ has a solution if and only if $\langle xa, xb \rangle$ represents $x^2$, or, what is the same, $1$. So the condition is $(xa, xb) = 1$. By the rules for the symbol $(xa, xb) = (x, x)(x, ab)(a, b) = (x, -ab)(a, b)$. This proves the first claim. If $-ab$ is not a square, then $x \mapsto (x, -ab)$ takes both values equally often on $K^\times/K^{\times 2}$ by @thm:lqfm-symbol.
:::

::: theorem thm:lqfm-isotropy (When does a form have a zero?) {lean="none: the proof needs the values of binary forms and Witt cancellation, which this library has not stated yet"}
Let $Q$ be a nondegenerate quadratic form of rank $n \geq 1$ over a local field $K$ of characteristic not $2$, with $d = d(Q)$ and $\varepsilon = \varepsilon(Q)$. Then $Q$ is isotropic exactly in the following cases:

- $n = 2$ and $d = -1$;
- $n = 3$ and $\varepsilon = (-1, -d)$;
- $n = 4$, and $d \neq 1$ or $\varepsilon = (-1, -1)$;
- $n \geq 5$.
:::

::: proof
*Plan.* Rank $3$ is a computation with one symbol. In rank $4$ we ask if two binary forms have a common value, and @lem:lqfm-binary-values turns this into linear algebra over $\mathbb{F}_2$. In rank $5$ we split off a variable so that the rest has $d \neq 1$.

*Ranks $1$ and $2$.* For $n = 1$ there is no zero. For $n = 2$ the claim is part 2 of @prop:lqfm-isotropic.

*Rank $3$.* Let $Q = \langle a, b, c \rangle$. By @eq:lqfm-ternary the condition is $(-ac, -bc) = 1$. We multiply out. The factors $(-1, c)$, $(c, -1)$ and $(c, c)$ are equal, so they count as one $(-1, c)$, and we get
$$ (-ac, -bc) = (-1, -1)\,(-1, abc)\,(a, b)(a, c)(b, c) = (-1, -d)\,\varepsilon . $$
This is $1$ if and only if $\varepsilon = (-1, -d)$.

*Rank $4$, a common value.* Let $Q = \langle a_1, a_2, a_3, a_4 \rangle$, and put $R = \langle a_1, a_2 \rangle$ and $S = \langle -a_3, -a_4 \rangle$. We claim that $Q$ is isotropic if and only if there is an $x \in K^\times$ that both $R$ and $S$ represent. If there is such an $x$, then $R(y) = x = S(z)$ gives the zero $(y, z)$ of $Q$. Now let $(y, z)$ be a zero of $Q$, and $t = R(y) = S(z)$. If $t \neq 0$, take $x = t$. If $t = 0$, then one of the forms $R$ and $S$ has a zero, because $y$ and $z$ are not both $0$. This form is universal, so it represents each value of the other one.

*Rank $4$, linear algebra.* Let $r = -d(R) = -a_1a_2$ and $s = -d(S) = -a_3a_4$. By @lem:lqfm-binary-values we look for an $x$ with
$$ (x, r) = \varepsilon(R) \quad \text{and} \quad (x, s) = \varepsilon(S) . $$ {#eq:lqfm-common-value}
Each of the two conditions has a solution, since each form represents something.

- If $r = 1$, then the first condition holds for one $x$ and does not depend on $x$. So it holds for all $x$, and there is a common solution. The case $s = 1$ is the same.
- If $r$ and $s$ are not $1$ and $r \neq s$, then @cor:lqfm-duality gives a common solution.
- If $r = s \neq 1$, then there is a common solution exactly for $\varepsilon(R) = \varepsilon(S)$.

If $d \neq 1$, then $r \neq s$, since $d = a_1a_2a_3a_4 = rs$. So $Q$ is isotropic. Let $d = 1$, so that $r = s$. In this case $Q$ is isotropic if and only if $\varepsilon(R) = \varepsilon(S)$. This is true for $r = s = 1$ too, because then both signs are $1$.

*Rank $4$, the sign.* Let $d = 1$ and $D = a_1a_2 = a_3a_4$. By @eq:lqfm-hasse-sum, and by @eq:lqfm-hasse-scale with $c = -1$ for $S$, we have $\varepsilon = \varepsilon(R)(a_3, a_4)(D, D)$ and $\varepsilon(S) = (a_3, a_4)(-1, -1)(-1, D)$. As $(D, D) = (D, -1)$, we get $\varepsilon = \varepsilon(R)\,\varepsilon(S)\,(-1, -1)$. So $\varepsilon(R) = \varepsilon(S)$ means $\varepsilon = (-1, -1)$.

*Rank at least $5$.* It is enough to find a zero for $n = 5$, because we can put the other variables equal to $0$. By @lem:lqfm-binary-values the form $\langle a_1, a_2 \rangle$ represents at least half of the square classes. There are at least $4$ classes, so it represents at least $2$. One of them is a class $a \neq d(Q)$. By @eq:lqfm-split $Q \cong \langle a \rangle \perp Q'$, where $Q'$ has rank $4$ and $d(Q') = a\,d(Q) \neq 1$. So $Q'$ is isotropic, and so is $Q$.
:::

The proof uses no property of the residue field. So it is valid also for $\mathbb{Q}_2$ and its extensions.

::: example ex:lqfm-sums-of-squares (Sums of squares)
Let $Q_n = x_1^2 + \dots + x_n^2$ over $\mathbb{Q}_p$. Then $d = 1$ and $\varepsilon = 1$.

- $n = 3$: there is a zero if and only if $(-1, -1) = 1$. This is true for odd $p$ and false for $p = 2$.
- $n = 4$: as $d = 1$, the condition is again $1 = (-1, -1)$. So $x^2 + y^2 + z^2 + w^2$ has a zero for odd $p$, and it has none in $\mathbb{Q}_2$.
- $n = 5$: there is a zero in each $\mathbb{Q}_p$. In $\mathbb{Q}_2$ one zero is $(2, 1, 1, 1, \sqrt{-7})$, because $4 + 1 + 1 + 1 = 7$ and $-7 \equiv 1 \pmod 8$.

Over $\mathbb{R}$ no $Q_n$ has a zero. So the last case of the theorem is false for $\mathbb{R}$.
:::

::: corollary cor:lqfm-values (Which numbers are represented?) {lean="none: the proof needs the isotropy theorem, which this library has not stated yet"}
Let $Q$ be as in the theorem, and $a \in K^\times$. Then $Q$ represents $a$ exactly in the following cases:

- $n = 1$ and $a = d$;
- $n = 2$ and $(a, -d) = \varepsilon$;
- $n = 3$, and $a \neq -d$ or $\varepsilon = (-1, -d)$;
- $n \geq 4$.

In particular, each form of rank at least $4$ is universal.
:::

::: proof
The case $n = 1$ is clear, and $n = 2$ is the lemma. For $n \geq 3$ we use @cor:lqfm-represents: we ask if $Q' = Q \perp \langle -a \rangle$ is isotropic. For $n \geq 4$ the rank of $Q'$ is at least $5$. For $n = 3$ the form $Q'$ has $d(Q') = -ad$ and $\varepsilon(Q') = \varepsilon \cdot (d, -a)$. If $a \neq -d$, then $d(Q') \neq 1$, and $Q'$ is isotropic. If $a = -d$, the condition is $\varepsilon \cdot (d, d) = (-1, -1)$. This means $\varepsilon = (-1, -1)(-1, d) = (-1, -d)$.
:::

So a form of rank $3$ represents all classes, or all classes except one. If it has no zero, the missing class is $-d$. For example $x^2 + y^2 + z^2$ over $\mathbb{Q}_2$ represents each number that is not $-1$ times a square. These missing numbers are $4^m(8t + 7)$ with $m \in \mathbb{Z}$ and $t \in \mathbb{Z}_2$. The theorem on three squares in $\mathbb{Z}$, which Chapter 12 proves, has the same exceptions.

::: example ex:lqfm-ternary-places (The forms $\langle 1, 1, -a \rangle$)
For which $a$ does $x^2 + y^2 = az^2$ have a zero? The condition is $(a, -1) = 1$. @fig:lqfm-ternary shows the classes $a$ with this property at five places. For $p = 5$ all four classes are good, since $-1$ is a square. For $p = 3$ and $p = 7$ the classes with even valuation are good. For $p = 2$ they are $1$, $5$, $2$ and $10$. For $a = 3$ the bad places are $2$ and $3$, as we know. For $a = 105$ they are $3$ and $7$. The place $5$ is good, and $2$ is good because $105 \equiv 1 \pmod 8$.
:::

::: figure fig:lqfm-ternary {fig=t5-lqfm-ternary width=0.95}
The square classes $a$ at the places $2, 3, 5, 7$ and $\infty$. A filled box means that $x^2 + y^2 = az^2$ has a zero in this field. For $p = 3$ and $p = 7$ the class $-1$ is the class of the units that are not squares, and for $p = 5$ this class is $2$.
:::

## The classification

::: theorem thm:lqfm-classification (Rank, discriminant and Hasse invariant) {lean="none: the proof needs the isotropy theorem, which this library has not stated yet"}
Two nondegenerate quadratic forms over a local field $K$ of characteristic not $2$ are equivalent if and only if they have the same rank, the same discriminant and the same Hasse invariant.
:::

::: proof
Equivalent forms have the same invariants, by @def:form-congruent and @thm:lqfm-hasse-invariant. For the converse let $Q$ and $Q'$ have the same rank $n$ and the same $d$ and $\varepsilon$. We use induction on $n$. For $n = 1$ both forms are $\langle d \rangle$.

Let $n \geq 2$. By @cor:lqfm-values the numbers that a form represents depend only on $n$, $d$ and $\varepsilon$. So there is an $a \in K^\times$ that both forms represent. By @eq:lqfm-split $Q \cong \langle a \rangle \perp Q_1$ and $Q' \cong \langle a \rangle \perp Q_1'$. Both $Q_1$ and $Q_1'$ have rank $n - 1$, the discriminant $ad$, and by @eq:lqfm-remove-one the same Hasse invariant $\varepsilon \cdot (a, ad)$. By the induction hypothesis $Q_1 \cong Q_1'$. So $Q \cong Q'$.
:::

::: proposition prop:lqfm-existence (Which invariants occur) {lean="none: the proof needs the isotropy theorem, which this library has not stated yet"}
Let $K$ be a local field of characteristic not $2$. For $n \geq 1$, $d \in K^\times/K^{\times 2}$ and $\varepsilon \in \{1, -1\}$ there is a form of rank $n$ with these invariants, except in two cases:

- $n = 1$ and $\varepsilon = -1$;
- $n = 2$, $d = -1$ and $\varepsilon = -1$.

If $K^\times/K^{\times 2}$ has $N$ elements, then there are $N$ classes of rank $1$, $2N - 1$ classes of rank $2$, and $2N$ classes of each rank $n \geq 3$.
:::

::: proof
For $n = 1$ we have $\varepsilon = 1$ by definition, and $\langle d \rangle$ has the discriminant $d$.

Let $n = 2$. If $d = -1$, then the form is $H$, and $\varepsilon(H) = 1$. If $d \neq -1$, then by @thm:lqfm-symbol there is an $a$ with $(a, -d) = \varepsilon$. The form $\langle a, ad \rangle$ has the discriminant $d$ and the Hasse invariant $(a, ad) = (a, -d) = \varepsilon$, by @eq:lqfm-rules.

Let $n = 3$. We choose a class $a \neq -d$. By the case $n = 2$ there is a form $Q'$ of rank $2$ with $d(Q') = ad \neq -1$ and $\varepsilon(Q') = \varepsilon \cdot (a, ad)$. Then $\langle a \rangle \perp Q'$ has the invariants $d$ and $\varepsilon$.

For $n \geq 4$ we add $n - 3$ entries $1$ to a form of rank $3$. This changes neither $d$ nor $\varepsilon$, since $(1, c) = 1$. The numbers of classes follow with @thm:lqfm-classification.
:::

::: example ex:lqfm-counts (The number of classes over $\mathbb{Q}_p$)
For odd $p$ we have $N = 4$. So there are $4$, $7$, $8$ and $8$ classes of rank $1$, $2$, $3$ and $4$. For $p = 2$ we have $N = 8$, and the numbers are $8$, $15$, $16$ and $16$. Over $\mathbb{R}$ there are $n + 1$ classes of rank $n$ by @thm:form-sylvester.

@fig:lqfm-classes has a diagonal form for each class over $\mathbb{Q}_5$. There are $4$, $6$, $4$ and $1$ anisotropic classes in rank $1$ to $4$. Each one is the sum of different forms from the list $\langle 1 \rangle$, $\langle 2 \rangle$, $\langle 5 \rangle$, $\langle 10 \rangle$.
:::

::: figure fig:lqfm-classes {fig=t5-lqfm-classes width=1.0}
The classes of quadratic forms over $\mathbb{Q}_5$ by rank, discriminant $d$ and Hasse invariant $\varepsilon$, with a diagonal form for each class. Filled boxes are the anisotropic classes. The crossed boxes are values that do not occur. In rank $1$ this is $\varepsilon = -1$, and in rank $2$ it is $d = -1 = 1$ with $\varepsilon = -1$.
:::

::: corollary cor:lqfm-anisotropic (The anisotropic forms) {lean="none: the proof needs the classification by rank, discriminant and Hasse invariant, which this library has not stated yet"}
Let $K$ be as above, and let $K^\times/K^{\times 2}$ have $N$ elements. Up to equivalence there are $N$ anisotropic forms of rank $1$, $2(N - 1)$ of rank $2$, $N$ of rank $3$, exactly one of rank $4$, and none of rank $5$ or more. The one of rank $4$ has $d = 1$ and $\varepsilon = -(-1, -1)$.
:::

::: proof
This is a count with @thm:lqfm-isotropy and @prop:lqfm-existence. In rank $2$ all classes with $d \neq -1$ are anisotropic. In rank $3$ there is one value of $\varepsilon$ for each $d$. In rank $4$ only $d = 1$ with $\varepsilon = -(-1, -1)$ is left.
:::

::: check chk:lqfm-classification
1. Which of these forms have a zero in $\mathbb{Q}_2$: $\langle 1, 1, 7 \rangle$, $\langle 3, 3, 3 \rangle$, $\langle 1, 1, 1, 5 \rangle$, $\langle 1, 1, 2, 2 \rangle$?
2. Are $\langle 1, 2, 3 \rangle$ and $\langle 1, 1, 6 \rangle$ equivalent over $\mathbb{Q}_2$, over $\mathbb{Q}_3$ and over $\mathbb{Q}_5$?
3. Which class does the form $\langle 1, 3, 3 \rangle$ over $\mathbb{Q}_3$ not represent?
:::
