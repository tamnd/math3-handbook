---
title: Maximal ideals exist
---

Maximal ideals give fields, so we want many of them. In $\mathbb{Z}$ the ideal $n\mathbb{Z}$ with $n \geq 2$ lies in $p\mathbb{Z}$ for each prime $p$ that divides $n$. A general ring has no such factorization, and we need a different argument.

## Climbing in the integers

Start with a proper ideal $I_1$ of $\mathbb{Z}$. If it is not maximal, choose a proper ideal $I_2$ with $I_1 \subsetneq I_2$, and continue. With $I_k = n_k\mathbb{Z}$ this gives
$$ n_1\mathbb{Z} \subsetneq n_2\mathbb{Z} \subsetneq n_3\mathbb{Z} \subsetneq \cdots , $$
and each $n_{k+1}$ is a divisor of $n_k$ smaller than $n_k$. Positive integers cannot decrease forever, so the climb stops at a maximal ideal. The argument works in every ring in which each strictly increasing chain of ideals is finite. Chapter 11 studies these rings.

Other rings, such as the continuous functions on $[0, 1]$ in @ex:rquo-continuous, have infinite chains of ideals. For them we need [[zorns-lemma|Zorn's lemma]] (@thm:fld-zorn).

## The theorem of Krull

::: proposition prop:rquo-maximal-exists (Maximal ideals exist)
Let $R$ be a commutative ring and $I \neq R$ an ideal. Then $I$ is contained in a maximal ideal of $R$.
:::

::: proof
Let $\mathcal{S}$ be the set of ideals $J$ of $R$ with $I \subseteq J$ and $J \neq R$, ordered by inclusion. It is not empty, since $I \in \mathcal{S}$. We check that each [[chain-in-order|chain]] in $\mathcal{S}$ has an upper bound in $\mathcal{S}$ (@def:fld-chain). The ideal $I$ is an upper bound of the empty chain.

Let $\mathcal{C}$ be a chain in $\mathcal{S}$ that is not empty, and let $U$ be the union of the ideals in $\mathcal{C}$. Then $U$ is an ideal:

- Let $a, b \in U$, say $a \in J_1$ and $b \in J_2$ with $J_1$, $J_2$ in $\mathcal{C}$. As $\mathcal{C}$ is a chain, one of them contains the other, say $J_1 \subseteq J_2$. Then $a - b \in J_2 \subseteq U$.
- Let $a \in U$ and $r \in R$, say $a \in J_1$. Then $ra \in J_1 \subseteq U$.

Also $I \subseteq U$, and $1 \notin U$, since $1$ lies in no proper ideal. So $U \in \mathcal{S}$, and $U$ contains each member of $\mathcal{C}$.

By Zorn's lemma, $\mathcal{S}$ has a [[maximal-element|maximal element]] $M$. Then $M$ is a maximal ideal. Indeed, let $J$ be an ideal with $M \subseteq J \neq R$. Then $J \in \mathcal{S}$, so $J = M$ by the choice of $M$.
:::

::: lean prop:rquo-maximal-exists
:::

The step that needs care is that $1 \notin U$. A proper ideal is an ideal that does not contain $1$, and a union of ideals without $1$ has no $1$. This is where the ring needs its one.

::: corollary cor:rquo-nonunit-maximal (Every non-unit lies in a maximal ideal)
Let $R$ be a commutative ring with $1 \neq 0$.

1. $R$ has a maximal ideal.
2. An element $a$ of $R$ that is not a [[ring-unit|unit]] lies in a maximal ideal.
:::

::: proof
1. Apply @prop:rquo-maximal-exists to $I = \{0\}$, which is proper since $1 \neq 0$.
2. The ideal $(a) = \{ra : r \in R\}$ contains $1$ exactly when $ra = 1$ for some $r$, that is, when $a$ is a unit. So $(a)$ is proper, and @prop:rquo-maximal-exists applies to it.
:::

::: lean cor:rquo-nonunit-maximal
:::

::: pitfall pit:rquo-no-one (A ring without a one)
In this book a ring has a $1$. Without it, the theorem can fail. Give the group $(\mathbb{Q}, +)$ the product $ab = 0$ for all $a$ and $b$. Every subgroup is then an ideal. Suppose that $H$ were a maximal one. Then $\mathbb{Q}/H$ would be a group with no subgroups other than itself and $\{0\}$, so it would be cyclic of a prime order $p$. Then $pa \in H$ for every rational $a$. But every rational is $p \cdot (a/p)$, so $H = \mathbb{Q}$, which is a contradiction. So this ring has no maximal ideal.
:::

Zorn's lemma proves that $M$ exists, but it does not say how to find it (@pit:fld-zorn-not-algorithm). For the rings of this book a maximal ideal can often be found directly. In $F[x]$, a proper ideal $(f)$ lies in $(g)$ for each irreducible factor $g$ of $f$, as @sec:rquo-adjoin shows. In the next example compactness does the work of Zorn's lemma.

## Continuous functions

::: example ex:rquo-continuous (The maximal ideals of $C[0, 1]$)
Let $R = C[0, 1]$ be the ring of continuous real functions on $[0, 1]$, with the sum and product of values. For each $c \in [0, 1]$, evaluation at $c$ maps $R$ onto $\mathbb{R}$, so its kernel
$$ M_c = \{f \in R : f(c) = 0\} $$
is a maximal ideal by @thm:rquo-first-isomorphism and @thm:rquo-prime-maximal.

We show that every maximal ideal $M$ is some $M_c$. Suppose first that $M$ lies in no $M_c$. Then for each $c$ there is $f_c \in M$ with $f_c(c) \neq 0$, and by continuity $f_c$ has no zero on an open interval $U_c$ around $c$. The interval $[0, 1]$ is compact, so finitely many of these intervals, say $U_{c_1}, \dots, U_{c_k}$, cover it. Let
$$ g = f_{c_1}^2 + \cdots + f_{c_k}^2 . $$
Then $g \in M$, and $g(t) > 0$ for every $t$, since some $f_{c_i}$ has no zero near $t$. So $1/g$ is continuous, $g$ is a unit, and $M = R$, which is a contradiction. So $M \subseteq M_c$ for some $c$, and as $M$ is maximal, $M = M_c$.

So the maximal ideals of $C[0, 1]$ match the points of $[0, 1]$. Chapter 11 returns to this link between points and maximal ideals.
:::

::: check chk:rquo-zorn
1. Find a maximal ideal of $\mathbb{Z}$ that contains $(60)$. How many are there?
2. In the proof of @prop:rquo-maximal-exists, where is it used that $\mathcal{C}$ is a chain?
3. Is the ideal $\{f \in C[0,1] : f(0) = f(1) = 0\}$ maximal? Name a maximal ideal that contains it.
:::
