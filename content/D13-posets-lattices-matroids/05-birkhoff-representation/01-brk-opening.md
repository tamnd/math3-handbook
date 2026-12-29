---
title: Divisors as staircases
---

Write $360 = 2^3 \cdot 3^2 \cdot 5$. A divisor of $360$ is a number $2^a 3^b 5^c$ with $0 \le a \le 3$, $0 \le b \le 2$ and $0 \le c \le 1$. So $360$ has $4 \cdot 3 \cdot 2 = 24$ divisors. One divisor divides another exactly when each of the three exponents is smaller or equal. So the [[divisor-lattice|divisor lattice]] $D_{360}$ is a box of $4 \times 3 \times 2$ points, as on the left of @fig:brk-divisors.

Now look at the six prime powers $p^k$ with $k \ge 1$ that divide $360$. They form three ladders:
$$ 2 < 4 < 8 , \qquad 3 < 9 , \qquad 5 . $$
A divisor $d$ is fixed by the prime powers that divide it. For $d = 60 = 2^2 \cdot 3 \cdot 5$ these are $2$, $4$, $3$ and $5$: two steps on the first ladder, one step on the second ladder and one on the third. A set $S$ of prime powers comes from a divisor exactly when it is closed downward on each ladder: if $4 \in S$, then $2 \in S$. Then $S$ comes from the least common multiple of its elements. Divisibility becomes inclusion, the least common multiple becomes the union, and the greatest common divisor becomes the intersection. For example, $\operatorname{lcm}(60, 72) = 360$, and the union of $\{2, 4, 3, 5\}$ and $\{2, 4, 8, 3, 9\}$ is the set of all six prime powers.

::: figure fig:brk-divisors {fig=d13-brk-divisors width=0.95}
Left: the 24 divisors of $360$, ordered by divisibility. A line goes up from $d$ to $d'$ when $d'/d$ is a prime. Right: the six prime powers that divide $360$, on three ladders. The divisor $60$ is marked on the left. Its prime powers $2$, $4$, $3$, $5$ are marked in both pictures.
:::

By @sec:dml-decompositions, the prime powers $p^k$ with $k \ge 1$ are exactly the join-irreducible elements of a divisor lattice. So the picture on the right of @fig:brk-divisors is the set of the join-irreducible elements of $D_{360}$, with the order of divisibility. It has no relations between different ladders.

In other distributive lattices there are rules between the ladders. Take the square with a new top from @fig:dml-five: the elements are $\hat{0} < a, b < s < \hat{1}$, with $a$ and $b$ incomparable. Its join-irreducible elements are $a$, $b$ and $\hat{1}$, since $\hat{1}$ covers only $s$, and $s = a \vee b$. Here $\hat{1}$ is above both $a$ and $b$. The sets of join-irreducible elements below the five elements are $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ and $\{a, b, \hat{1}\}$. These are exactly the subsets that are closed downward. The ladder of $\hat{1}$ can be climbed only after the ladders of $a$ and $b$.

So the question of this chapter is: is every finite distributive lattice a family of sets that are closed downward in a poset? Birkhoff's theorem in @sec:brk-theorem says yes. The poset is the set of the join-irreducible elements, and it is unique up to isomorphism.

## Conventions

All posets and lattices in this chapter are finite. A poset may be empty, and a lattice has at least one element. A chain with $k + 1$ elements has the length $k$, as in D2 Chapter 9. The height $h(P)$ of Chapter 1 counts elements, not steps. We write $[m]$ for the chain $1 < 2 < \dots < m$, with $[0] = \varnothing$. A poset with one element is written $1$, and $2 + 1$ is a chain $a < b$ with a third element $c$ that is incomparable to both, as in @def:lnx-ordinal-sum.

::: check chk:brk-opening

1. List the prime powers $p^k$ with $k \ge 1$ that divide $600$. Which divisors of $360$ are divisible by $8$ and by $9$?
2. Which set of prime powers belongs to $\gcd(60, 72)$? Check that it is the intersection of the two sets in the text.
3. In the square with a new top, which subsets of $\{a, b, \hat{1}\}$ are not closed downward?
:::
