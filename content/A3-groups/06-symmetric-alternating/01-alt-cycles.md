---
title: Cycles
---

Chapter 1 wrote permutations as products of cycles by a walk: start at a point, follow the arrows until the walk returns, and start again at a point not yet used. This section makes the walk precise with the orbits of Chapter 4, and proves that the result is unique. The cycles are the shape of a permutation, and the rest of the chapter reads the properties of a permutation from them.

## Cycles

::: definition def:alt-cycle (Cycle)
Let $X$ be a finite set, and let $a_1, \dots, a_k$ be $k \geq 2$ distinct points of $X$. The **cycle** $(a_1\ a_2\ \dots\ a_k)$ is the permutation of $X$ that sends $a_i$ to $a_{i+1}$ for $i < k$, sends $a_k$ to $a_1$, and fixes every other point. Its length is $k$, and a cycle of length $k$ is a [$k$-cycle]{.idx}. The set $\{a_1, \dots, a_k\}$ is the [support]{.idx} of the cycle. Two cycles are [disjoint]{.idx} when their supports are disjoint.
:::

::: lean def:alt-cycle
:::

The same cycle has $k$ names, one for each starting point: $(1\ 5\ 9\ 4) = (5\ 9\ 4\ 1) = (9\ 4\ 1\ 5) = (4\ 1\ 5\ 9)$. The support of a cycle is the set of points that it moves. A $k$-cycle has order $k$, and its inverse runs the other way: $(a_1\ a_2\ \dots\ a_k)^{-1} = (a_k\ \dots\ a_2\ a_1)$. Disjoint cycles commute, as we saw in @sec:grp-order.

Take the permutation $\sigma$ of $\{1, \dots, 9\}$ with the bottom row $5\ 7\ 2\ 1\ 9\ 8\ 3\ 6\ 4$ in two-line notation. The left panel of @fig:alt-cycle-arrows draws an arrow from each point to its image. The arrows close up into three loops, in the right panel:
$$ \sigma = (1\ 5\ 9\ 4)(2\ 7\ 3)(6\ 8) . $$

::: figure fig:alt-cycle-arrows {fig=a3-alt-cycle-arrows width=0.95}
The permutation $\sigma$ of nine points with the bottom row $5\ 7\ 2\ 1\ 9\ 8\ 3\ 6\ 4$. Left: an arrow from each point to its image. Right: the same arrows sorted into the cycles $(1\ 5\ 9\ 4)$, $(2\ 7\ 3)$ and $(6\ 8)$. The order of $\sigma$ is $\operatorname{lcm}(4, 3, 2) = 12$.
:::

## The cycles are the orbits

The cyclic group $\langle \sigma \rangle$ acts on $X$, and its orbits are the loops of the picture. The orbit of a point $a$ is $\{a, \sigma(a), \sigma^2(a), \dots\}$, the set of points that the walk from $a$ visits. By @prop:act-orbits-partition the orbits form a partition of $X$. This is the reason why the walk never runs into a loop that it has already drawn.

::: theorem thm:alt-cycle-decomposition (Cycle decomposition)
Let $X$ be a finite set. Every permutation $\sigma \neq e$ of $X$ is a product of disjoint cycles. The cycles are the permutations that agree with $\sigma$ on one orbit of $\langle \sigma \rangle$ with at least two points, and fix all other points. So the product is unique up to the order of the factors.
:::

::: proof
Let $O$ be an orbit of $\langle \sigma \rangle$, let $a \in O$, and let $k$ be the least $j \geq 1$ with $\sigma^j(a) = a$. It exists, since $\sigma$ has finite order (@prop:grp-finite-order). The points $a, \sigma(a), \dots, \sigma^{k-1}(a)$ are distinct: if $\sigma^i(a) = \sigma^j(a)$ with $0 \leq i < j < k$, then $\sigma^{j - i}(a) = a$ with $0 < j - i < k$. Every power $\sigma^m(a)$ is one of them, since $\sigma^m(a) = \sigma^r(a)$ for the remainder $r$ of $m$ on division by $k$. So $O = \{a, \sigma(a), \dots, \sigma^{k-1}(a)\}$ has $k$ points, and on $O$ the permutation $\sigma$ agrees with the cycle
$$ c_O = (a\ \ \sigma(a)\ \ \sigma^2(a)\ \dots\ \sigma^{k-1}(a)) $$
when $k \geq 2$.

Let $O_1, \dots, O_r$ be the orbits with at least two points. The cycles $c_{O_1}, \dots, c_{O_r}$ are disjoint, so they commute. Their product sends a point $x$ of $O_i$ to $c_{O_i}(x) = \sigma(x)$, since the other cycles fix $x$ and $c_{O_i}(x)$. It fixes a point that lies in no $O_i$, and so does $\sigma$. So $\sigma = c_{O_1} \cdots c_{O_r}$.

For the uniqueness, let $\sigma = d_1 \cdots d_s$ with disjoint cycles $d_j$. On the support $D_j$ of $d_j$ the other cycles act as the identity, so $\sigma$ agrees with $d_j$ on $D_j$. So $D_j$ is closed under $\sigma$ and is one loop of $d_j$, hence one orbit of $\langle \sigma \rangle$, and $d_j = c_{D_j}$. Every point moved by $\sigma$ lies in some $D_j$, so every orbit with two or more points is some $D_j$. Hence the $d_j$ are the $c_{O_i}$ in some order.
:::

::: lean thm:alt-cycle-decomposition
:::

The theorem is the decomposition promised in Chapter 1. The orbits of size 1 are the fixed points of $\sigma$. We leave them out of the product, but we count them when we describe the shape of $\sigma$ in @sec:alt-conjugacy. The program of Chapter 1, `Cycles` in the package `perm`, is the walk of the proof. With the decomposition, @prop:grp-permutation-order gives the order: $\sigma$ above has order $\operatorname{lcm}(4, 3, 2) = 12$.

## Powers of a cycle

A power of a cycle need not be a cycle. Let $c = (1\ 2\ 3\ 4\ 5\ 6)$. Then $c^2$ sends each point two steps along the loop, and
$$ c^2 = (1\ 3\ 5)(2\ 4\ 6), \qquad c^3 = (1\ 4)(2\ 5)(3\ 6), \qquad c^4 = (1\ 5\ 3)(2\ 6\ 4) . $$
The square of a 6-cycle splits into two 3-cycles, and the cube into three transpositions. In general, if $c$ is a $k$-cycle and $d = \gcd(k, m)$, then $c^m$ is a product of $d$ disjoint cycles of length $k/d$ (@exr:alt-cycle-powers).

::: example ex:alt-cycles (Cycle decompositions)
1. In $S_6$, let $\sigma$ have the bottom row $3\ 6\ 1\ 5\ 4\ 2$. The walk from 1 gives $1 \mapsto 3 \mapsto 1$, then $2 \mapsto 6 \mapsto 2$, then $4 \mapsto 5 \mapsto 4$. So $\sigma = (1\ 3)(2\ 6)(4\ 5)$, of order 2.
2. The product $(1\ 2\ 3)(3\ 4\ 5)$ is not a product of disjoint cycles as written. Follow each point from right to left: $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 4$, $4 \mapsto 5$, and $5 \mapsto 3 \mapsto 1$. So it is the 5-cycle $(1\ 2\ 3\ 4\ 5)$, of order 5.
3. The permutation $(1\ 2)(3\ 4\ 5)$ has order 6. Its square is $(3\ 5\ 4)$ and its cube is $(1\ 2)$.
:::

::: check chk:alt-cycles
1. Write the permutation of $\{1, \dots, 8\}$ with the bottom row $4\ 8\ 6\ 1\ 3\ 5\ 7\ 2$ as a product of disjoint cycles, and find its order.
2. Compute $(1\ 3\ 5\ 7)^2$ and $(1\ 2\ 3\ 4\ 5\ 6\ 7\ 8)^6$.
3. How many orbits does $\langle (1\ 2)(3\ 4\ 5) \rangle$ have on $\{1, \dots, 7\}$?
:::
