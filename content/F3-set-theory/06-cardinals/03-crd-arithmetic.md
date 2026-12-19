---
title: Addition and multiplication
---

The sum of two natural numbers counts the elements of two disjoint sets together, and the product counts the pairs. The same definitions work for any two cardinals. This section gives them, proves their laws, and shows that $\aleph_0 + \aleph_0 = \aleph_0 \cdot \aleph_0 = \aleph_0$ with an explicit bijection.

## The definitions

Two sets $A$ and $B$ may share elements, so we first make them disjoint. The sets $A \times \{0\}$ and $B \times \{1\}$ are copies of $A$ and $B$ with no common element, as @fig:crd-disjoint-union shows.

::: figure fig:crd-disjoint-union {fig=f3-crd-disjoint-union width=0.85}
The sum $\kappa + \lambda$ as the size of a disjoint union. The sets $A$ and $B$ share the point $c$, so their union has 6 points. The copies $A \times \{0\}$ and $B \times \{1\}$ are disjoint, and their union has $3 + 4 = 7$ points.
:::

::: definition def:crd-sum (Sum of two cardinals)
For cardinals $\kappa$ and $\lambda$, the sum is

$$
\kappa + \lambda = |(\kappa \times \{0\}) \cup (\lambda \times \{1\})|.
$$

This operation is **cardinal addition**.
:::

::: lean def:crd-sum
:::

::: definition def:crd-product (Product of two cardinals)
For cardinals $\kappa$ and $\lambda$, the product is $\kappa \cdot \lambda = |\kappa \times \lambda|$. This operation is **cardinal multiplication**.
:::

::: lean def:crd-product
:::

Both sets have well-orders with no use of choice. The set $(\kappa \times \{0\}) \cup (\lambda \times \{1\})$ is the ordered sum of Chapter 5, which puts the copy of $\kappa$ first. The product $\kappa \times \lambda$ has the lexicographic order of @prop:wo-lex-product. So the two cardinals exist. As ordinals, these well-orders have the types $\kappa + \lambda$ and $\lambda \cdot \kappa$ of Chapter 5, and the cardinals are the sizes of these ordinals.

::: pitfall
In this chapter, $+$ and $\cdot$ between cardinals are the operations of @def:crd-sum and @def:crd-product, and $\kappa^\lambda$ is the power of @def:crd-power. The ordinal operations of Chapter 5 give different results on the same sets. As ordinals, $\omega + 1 \ne 1 + \omega$, while as cardinals $\aleph_0 + 1 = 1 + \aleph_0 = \aleph_0$. When a formula has ordinal operations, the text says so.
:::

The definitions do not depend on the sets we use. If $A \approx \kappa$ and $B \approx \lambda$, and $A$ and $B$ are disjoint, then a bijection on each part gives $A \cup B \approx (\kappa \times \{0\}) \cup (\lambda \times \{1\})$. So $|A \cup B| = \kappa + \lambda$. In the same way, $|A \times B| = \kappa \cdot \lambda$.

For finite cardinals the operations are the ones of the natural numbers. The proof is by induction on $n$: $m + 0 = m$, and adding one more element to a set of size $m + n$ gives a set of size $m + n + 1$. The product follows from the sum, as $m \times (n + 1)$ is the disjoint union of $m \times n$ and $m \times \{n\}$.

## The laws

::: proposition prop:crd-laws (Laws of cardinal arithmetic)
For all cardinals $\kappa$, $\lambda$ and $\mu$:

1. $\kappa + \lambda = \lambda + \kappa$ and $\kappa \cdot \lambda = \lambda \cdot \kappa$;
2. $(\kappa + \lambda) + \mu = \kappa + (\lambda + \mu)$ and $(\kappa \cdot \lambda) \cdot \mu = \kappa \cdot (\lambda \cdot \mu)$;
3. $\kappa \cdot (\lambda + \mu) = \kappa \cdot \lambda + \kappa \cdot \mu$;
4. $\kappa + 0 = \kappa$, $\kappa \cdot 1 = \kappa$ and $\kappa \cdot 0 = 0$;
5. if $\kappa \le \kappa'$ and $\lambda \le \lambda'$, then $\kappa + \lambda \le \kappa' + \lambda'$ and $\kappa \cdot \lambda \le \kappa' \cdot \lambda'$.
:::

::: proof
Each part names a bijection or an injection between the sets of the definitions.

1. The map $(x, 0) \mapsto (x, 1)$, $(y, 1) \mapsto (y, 0)$ is a bijection between the two disjoint unions. The map $(x, y) \mapsto (y, x)$ is a bijection from $\kappa \times \lambda$ to $\lambda \times \kappa$.
2. Both sums are the size of a union of three disjoint copies of $\kappa$, $\lambda$ and $\mu$. Both products are the size of the set of triples, as $((x, y), z) \mapsto (x, (y, z))$ is a bijection.
3. The set $\kappa \times (B \cup C)$, for disjoint $B$ and $C$, is the disjoint union of $\kappa \times B$ and $\kappa \times C$.
4. The empty set adds nothing, $\kappa \times 1 = \kappa \times \{0\}$ is a copy of $\kappa$, and $\kappa \times \emptyset = \emptyset$.
5. Here $\kappa \subseteq \kappa'$ and $\lambda \subseteq \lambda'$, so each set for $\kappa$ and $\lambda$ is a subset of the set for $\kappa'$ and $\lambda'$. Part 2 of @prop:crd-compare ends the proof.
:::

::: lean prop:crd-laws
:::

Two laws of the natural numbers fail. There is no cancellation: $1 + \aleph_0 = 2 + \aleph_0$ while $1 \ne 2$. And strict inequalities do not survive: $1 < 2$, but $1 + \aleph_0 = 2 + \aleph_0$. So there is no subtraction and no division of infinite cardinals.

## Countable sums and products

The even and the odd numbers are two disjoint copies of $\omega$, with union $\omega$. So $\aleph_0 + \aleph_0 = \aleph_0$. For the product, we need a bijection from $\omega \times \omega$ to $\omega$. F1 counted $\mathbb{N} \times \mathbb{N}$ by the diagonals. The following algorithm gives that count as a formula.

::: algorithm alg:crd-cantor-pairing (Cantor's pairing function)
1. input: a pair $(x, y)$ of natural numbers
2. set $d = x + y$, the diagonal of the pair
3. return $d(d + 1)/2 + y$
:::

The diagonals $0, 1, \dots, d - 1$ hold $1 + 2 + \dots + d = d(d + 1)/2$ pairs. On diagonal $d$, the pair $(x, y)$ comes after the $y$ pairs $(d, 0), (d - 1, 1), \dots$ with a smaller second coordinate. So line 3 gives the place of $(x, y)$ in the listing of @fig:crd-pairing, and the map is a bijection from $\omega \times \omega$ to $\omega$. The package `examples/F3/pairing` computes it, and its inverse finds $d$ from the square root of $8z + 1$:

```go file=examples/F3/pairing/pairing.go region=cantor
d := x + y           // the diagonal of the pair
return d*(d+1)/2 + y // the pairs of earlier diagonals, then y
```

::: figure fig:crd-pairing {fig=f3-crd-pairing width=0.5}
Cantor's pairing function on $\omega \times \omega$. The pairs are listed diagonal by diagonal, from the $x$-axis up to the $y$-axis. The diagonal $x + y = d$ holds $d + 1$ pairs, and the place of $(x, y)$ is $d(d + 1)/2 + y$.
:::

The tests of the package check that the map and its inverse undo each other for each $z < 10^6$ and on a grid of $1000 \times 1000$ pairs. So $\aleph_0 \cdot \aleph_0 = \aleph_0$. From the laws, $\aleph_0 \cdot n = \aleph_0$ and $\aleph_0 + n = \aleph_0$ for each natural $n \ge 1$, by part 5 of @prop:crd-laws.

::: example ex:crd-rationals (The rationals)
Each rational number is $\pm p/q$ with natural numbers $p$ and $q \ge 1$. So $\mathbb{Q}$ is the image of $2 \times \omega \times \omega$, and it has a well-order with at most $2 \cdot \aleph_0 \cdot \aleph_0 = \aleph_0$ elements. As $\omega \subseteq \mathbb{Q}$, we get $|\mathbb{Q}| = \aleph_0$.
:::

::: check chk:crd-arithmetic
1. Compute $3 + 4$, $3 \cdot \aleph_0$ and $\aleph_0 + \aleph_1$ as cardinals, with $\aleph_1 \le \aleph_0 + \aleph_1 \le \aleph_1 + \aleph_1$ for the last.
2. Find the place of $(2, 3)$ in Cantor's listing, and the pair at place $12$.
3. Give an ordinal $\alpha$ such that the ordinal sum $\alpha + 1$ and the cardinal sum $|\alpha| + 1$ differ.
:::
