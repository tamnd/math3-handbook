---
title: The complementation theorem of Crapo
---

Weisner's theorem cuts the recursion for $\mu(\hat{0}, \hat{1})$ down to the elements $x$ with $x \vee a = \hat{1}$. If we use the dual form as well, then only the complements of $a$ remain. Recall from @def:dml-complement that $x$ is a complement of $a$ when $x \wedge a = \hat{0}$ and $x \vee a = \hat{1}$. We write $\operatorname{comp}(a)$ for the set of the complements of $a$.

## The theorem

::: theorem thm:mfl-crapo (The complementation theorem) {lean="none: Mathlib has `IsCompl` and `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice, and let $a \in L$. Then

$$ \mu(\hat{0}, \hat{1}) = \sum_{x, y \in \operatorname{comp}(a), \; x \le y} \mu(\hat{0}, x) \, \mu(y, \hat{1}) . $$ {#eq:mfl-crapo}
:::

This is **Crapo's complementation theorem**. Both $x$ and $y$ run over the complements of $a$, and the pairs with $x = y$ count. Before the proof, here is its plan in four lines.

1. The equation $\mu = \mu \zeta \mu$ writes $\mu(\hat{0}, \hat{1})$ as a sum over all pairs $x \le y$.
2. The pairs with $x \vee a \ne \hat{1}$ give $0$, by a sum over $y$.
3. The pairs with $y \wedge a \ne \hat{0}$ give $0$, by @thm:mfl-weisner in the interval $[\hat{0}, y]$.
4. In the pairs that remain, both $x$ and $y$ are complements of $a$.

::: proof
Step 1. In the incidence algebra of $L$ we have $\zeta \mu = \delta$ (@thm:mob-incidence-inverse), so $\mu = \mu \zeta \mu$. At $(\hat{0}, \hat{1})$ this gives

$$ \mu(\hat{0}, \hat{1}) = \sum_{x \le y} \mu(\hat{0}, x) \, \mu(y, \hat{1}) , $$

where the sum runs over all pairs $x \le y$ in $L$.

Step 2. Fix $x$ with $x \vee a \ne \hat{1}$. Then $x \ne \hat{1}$, and $\sum_{y \ge x} \mu(y, \hat{1}) = \delta(x, \hat{1}) = 0$. So these $x$ add nothing, and

$$ \mu(\hat{0}, \hat{1}) = \sum_{y \in L} \mu(y, \hat{1}) \, S(y), \quad S(y) = \sum_{x \le y, \; x \vee a = \hat{1}} \mu(\hat{0}, x) . $$

Step 3. Fix $y$ with $b = y \wedge a \ne \hat{0}$. For $x \le y$ we have $x \vee b \le y$, and $x \vee a = (x \vee b) \vee a$, since $b \le a$. So whether $x \vee a = \hat{1}$ depends only on $z = x \vee b$. We group the terms of $S(y)$ by $z$:

$$ S(y) = \sum_{z \in [b, y], \; z \vee a = \hat{1}} \;\; \sum_{x \in [\hat{0}, y], \; x \vee b = z} \mu(\hat{0}, x) . $$

The interval $[\hat{0}, y]$ is a lattice with the same joins and the same values of $\mu$ as $L$, and $b > \hat{0}$ is in it. By @eq:mfl-weisner in $[\hat{0}, y]$, each inner sum is $0$. So $S(y) = 0$.

Step 4. The terms that remain have $x \le y$, $x \vee a = \hat{1}$ and $y \wedge a = \hat{0}$. Then $y \vee a \ge x \vee a = \hat{1}$ and $x \wedge a \le y \wedge a = \hat{0}$. So $x$ and $y$ are both complements of $a$. Conversely, each pair of complements $x \le y$ satisfies the two conditions. This is @eq:mfl-crapo.
:::

The edge cases fit. For $a = \hat{0}$ the only complement is $\hat{1}$, and @eq:mfl-crapo reads $\mu(\hat{0}, \hat{1}) = \mu(\hat{0}, \hat{1}) \, \mu(\hat{1}, \hat{1})$. For $a = \hat{1}$ the only complement is $\hat{0}$, with the same result. In the lattice with one element, $a = \hat{0} = \hat{1}$ is its own complement, and both sides are $1$. The function `Crapo` of `examples/D13/mobiuslat` computes the right side.

::: example ex:mfl-crapo-partitions (The partitions of four points)
In $\Pi_4$ let $a = 12$. A complement $x$ has rank at least $2$, since $x \vee a = \hat{1}$ (@thm:dml-semimodular), and $x \ne \hat{1}$, since $x \wedge a = \hat{0}$. So $x$ has rank $2$, and it does not put $1$ and $2$ in one block. This leaves $134$, $234$, $13|24$ and $14|23$. No two of them are comparable, so only the pairs $x = y$ count. The values are $\mu(\hat{0}, 134) = 2$, $\mu(\hat{0}, 13|24) = 1$, and $\mu(x, \hat{1}) = -1$ for each $x$ of rank $2$. So @eq:mfl-crapo gives $-(2 + 2 + 1 + 1) = -6$. Compare @fig:mfl-partitions: Weisner's theorem used five elements, and the complements are four of them.
:::

::: example ex:mfl-crapo-pentagon (The pentagon)
In $N_5$ take the element $b$. Its complements are $a$ and $c$, and $a < c$. So three pairs count: $(a, a)$, $(a, c)$ and $(c, c)$. @fig:mfl-complements shows the products. The intervals $[a, \hat{1}]$ and $[\hat{0}, c]$ are chains with three elements, so $\mu(a, \hat{1}) = \mu(\hat{0}, c) = 0$. Only the pair $(a, c)$ is left, with $\mu(\hat{0}, a) \, \mu(c, \hat{1}) = (-1)(-1) = 1$. This agrees with $\mu(\hat{0}, \hat{1}) = 1$ from @ex:mfl-pentagon-algebra.
:::

::: figure fig:mfl-complements {fig=d13-mfl-complements width=0.75}
Left: the pentagon $N_5$ with the element $b$ (hollow) and its two complements $a < c$ (large dots). Right: the three pairs $x \le y$ of complements and their products $\mu(\hat{0}, x) \, \mu(y, \hat{1})$. Only the pair $(a, c)$ is not $0$.
:::

## Comparable complements and the modular case

In $N_5$ the complements $a < c$ of $b$ are comparable, and the pair $(a, c)$ gives the whole value. In a modular lattice this cannot happen. Let $x \le y$ be complements of $a$ in a modular lattice. The law of @def:dml-modular with $x \le y$ gives

$$ x = x \vee (a \wedge y) = (x \vee a) \wedge y = y . $$

So in a modular lattice @eq:mfl-crapo is a sum over single complements:

$$ \mu(\hat{0}, \hat{1}) = \sum_{x \in \operatorname{comp}(a)} \mu(\hat{0}, x) \, \mu(x, \hat{1}) . $$ {#eq:mfl-crapo-modular}

The lattice $\Pi_4$ is not modular, but @ex:mfl-crapo-partitions has the same form, since its complements of $12$ are not comparable. In general the pairs $x < y$ are needed: of the 78 lattices with at most 7 elements, 27 have an element with two comparable complements.

## Lattices without complements

::: corollary cor:mfl-no-complement (No complement gives zero) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Let $L$ be a finite lattice. If some $a \in L$ has no complement, then $\mu(\hat{0}, \hat{1}) = 0$. So if $\mu(\hat{0}, \hat{1}) \ne 0$, then $L$ is complemented.
:::

::: proof
If $\operatorname{comp}(a)$ is empty, then the sum in @eq:mfl-crapo is empty.
:::

For example, a chain with $n \ge 3$ elements is not complemented, as @sec:dml-decompositions shows, and its $\mu(\hat{0}, \hat{1})$ is $0$. The converse of the corollary is false: @exr:mfl-complemented asks for a complemented lattice with $\mu(\hat{0}, \hat{1}) = 0$.

The corollary turns the sign theorem into a statement about complements. Let $L$ be a finite semimodular lattice that is atomistic. By @thm:mfl-sign, part 3, $\mu(x, y) \ne 0$ for all $x \le y$. Each interval $[x, y]$ is a lattice whose Möbius function at $(x, y)$ is $\mu(x, y)$. So by @cor:mfl-no-complement each interval is complemented, and $L$ is relatively complemented. This is a second proof of the result of @exr:dml-relative.

::: check chk:mfl-crapo

1. In $B_3$ let $a = \{1\}$. Find $\operatorname{comp}(a)$, and check @eq:mfl-crapo.
2. In $\Pi_3$ let $a = 12$. Find $\operatorname{comp}(a)$, and check @eq:mfl-crapo with $\mu(\hat{0}, \hat{1}) = 2$.
3. Where does the proof use that $y \wedge a \ne \hat{0}$ in Step 3?
:::
