---
title: Transpositions and the sign
---

The simplest permutations after the identity exchange two points. Every permutation is a product of such exchanges, in many ways. The number of exchanges is not fixed, but A1 found that its parity is (@lem:sign-exchange). This section proves again that the sign is a homomorphism, without determinants, and reads the sign from the cycle type.

## Transpositions generate

::: definition def:alt-transposition (Transposition)
A **transposition** is a 2-cycle $(a\ b)$: it exchanges the two points $a \neq b$ and fixes all other points.
:::

::: lean def:alt-transposition
:::

A transposition is its own inverse. A cycle is a product of transpositions, all with the first point of the cycle:
$$ (a_1\ a_2\ \dots\ a_k) = (a_1\ a_k)(a_1\ a_{k-1}) \cdots (a_1\ a_3)(a_1\ a_2) . $$ {#eq:alt-cycle-transpositions}
To check this, follow a point from right to left. The point $a_1$ goes to $a_2$ in the first factor, and the later factors fix $a_2$. A point $a_i$ with $1 < i < k$ stays fixed until the factor $(a_1\ a_i)$ sends it to $a_1$, and the next factor $(a_1\ a_{i+1})$ sends it on to $a_{i+1}$. The point $a_k$ goes to $a_1$ in the last factor. For example, $(1\ 2\ 3) = (1\ 3)(1\ 2)$ and $(1\ 5\ 9\ 4) = (1\ 4)(1\ 9)(1\ 5)$.

::: proposition prop:alt-transpositions-generate (Transpositions generate)
Let $n \geq 2$.

1. Every permutation in $S_n$ is a product of transpositions.
2. Every permutation in $S_n$ is a product of the $n - 1$ adjacent transpositions $(1\ 2), (2\ 3), \dots, (n-1\ n)$.
:::

::: proof
1. The identity is $(1\ 2)(1\ 2)$. Every other permutation is a product of cycles by @thm:alt-cycle-decomposition, and each cycle is a product of transpositions by @eq:alt-cycle-transpositions.
2. By part 1 it is sufficient to write each transposition $(i\ j)$ with $i < j$ as a product of adjacent ones. We use induction on $j - i$. For $j = i + 1$ there is nothing to do. For $j > i + 1$, the relabel rule @eq:alt-relabel gives
$$ (i\ j) = (i\ i{+}1)\,(i{+}1\ j)\,(i\ i{+}1) , $$
since $(i\ i{+}1)$ is its own inverse and exchanges the labels $i$ and $i + 1$. The middle factor has the smaller distance $j - i - 1$, so it is a product of adjacent transpositions by induction.
:::

::: lean prop:alt-transpositions-generate
:::

Products of adjacent transpositions are the wiring diagrams of @fig:alt-adjacent-swaps. Each crossing exchanges the wires in two neighbouring places. This is the picture of the strings in A1 (@fig:permutation-sign), drawn one crossing at a time.

::: figure fig:alt-adjacent-swaps {fig=a3-alt-adjacent-swaps width=0.7}
Three exchanges of neighbours take the list $1\ 2\ 3\ 4$ to $3\ 1\ 4\ 2$: first in the places 2 and 3, then in the places 3 and 4, then in the places 1 and 2. The list $3\ 1\ 4\ 2$ has the three inversions $3 > 1$, $3 > 2$ and $4 > 2$, and any sorting by exchanges uses an odd number of them.
:::

## The sign is a homomorphism

A1 defined the sign $\operatorname{sgn} \sigma = (-1)^{N(\sigma)}$, with $N(\sigma)$ the number of inversions of the list $\sigma(1), \dots, \sigma(n)$ (@def:permutation-sign). Chapter 3 proved that $\operatorname{sgn}$ is a homomorphism by the product rule for determinants. Here is a proof with transpositions only.

::: proposition prop:alt-sign-hom (The sign of a product)
For all $\sigma, \tau \in S_n$,
$$ \operatorname{sgn}(\sigma\tau) = \operatorname{sgn} \sigma \operatorname{sgn} \tau . $$
A transposition has sign $-1$, and a product of $m$ transpositions has sign $(-1)^m$. A $k$-cycle has sign $(-1)^{k-1}$.
:::

::: proof
Let $t = (i\ j)$ with $i < j$. The list of $\sigma t$ is $\sigma(t(1)), \dots, \sigma(t(n))$. It is the list of $\sigma$ with the entries in the places $i$ and $j$ exchanged. So $\operatorname{sgn}(\sigma t) = -\operatorname{sgn} \sigma$ by @lem:sign-exchange. With $\sigma = e$ this gives $\operatorname{sgn} t = -1$.

Now write $\tau = t_1 t_2 \cdots t_m$ as a product of transpositions (@prop:alt-transpositions-generate). Applying the first step $m$ times gives $\operatorname{sgn}(\sigma t_1 \cdots t_m) = (-1)^m \operatorname{sgn} \sigma$. With $\sigma = e$ this reads $\operatorname{sgn} \tau = (-1)^m$, and so $\operatorname{sgn}(\sigma\tau) = \operatorname{sgn} \sigma \operatorname{sgn} \tau$. A $k$-cycle is a product of $k - 1$ transpositions by @eq:alt-cycle-transpositions, so its sign is $(-1)^{k-1}$.
:::

::: lean prop:alt-sign-hom
:::

So a permutation cannot be both a product of an even number and of an odd number of transpositions. The sign of a permutation can now be read from its cycle type: a cycle of even length is odd, and a cycle of odd length is even. The permutation of @fig:alt-cycle-arrows, with the type $4 + 3 + 2$, has the sign $(-1)^3 (-1)^2 (-1)^1 = 1$. In general, if $\sigma \in S_n$ has $c$ cycles, fixed points included, then $\operatorname{sgn} \sigma = (-1)^{n - c}$, since a cycle of length $k$ contributes $k - 1$ to the exponent.

## The alternating group

::: definition def:alt-alternating-group (Alternating group)
A permutation $\sigma$ is an **even permutation** if $\operatorname{sgn} \sigma = 1$ and an **odd permutation** if $\operatorname{sgn} \sigma = -1$. The even permutations in $S_n$ form the **alternating group**
$$ A_n = \ker(\operatorname{sgn} : S_n \to \{1, -1\}) . $$
:::

::: lean def:alt-alternating-group
:::

As a kernel, $A_n$ is a normal subgroup of $S_n$. For $n \geq 2$ the sign is onto, since $\operatorname{sgn}(1\ 2) = -1$. So $S_n / A_n$ has order 2 by the first isomorphism theorem (@thm:hom-first-isomorphism), and $|A_n| = n!/2$. The odd permutations form the other coset, $(1\ 2) A_n$.

The small cases are $A_2 = \{e\}$ and $A_3 = \{e, (1\ 2\ 3), (1\ 3\ 2)\}$, a cyclic group of order 3. The group $A_4$ has 12 elements: the identity, the three products of two disjoint transpositions and the eight 3-cycles. In $S_5$ the even classes are the four shaded boxes of @fig:alt-classes-s5, with the types $1+1+1+1+1$, $2+2+1$, $3+1+1$ and $5$, and $1 + 15 + 20 + 24 = 60$.

Under the map $\sigma \mapsto M_\sigma$ to permutation matrices, $\operatorname{sgn} \sigma = \det M_\sigma$. So $A_n$ is the set of permutations whose matrix lies in $\mathrm{SL}_n$. Let the rotation group of the cube act on the four diagonals, as in @sec:act-orbit-stabilizer. The rotations that give even permutations of the diagonals are the identity, the 8 turns by a third about a corner axis and the 3 half turns about a face axis.

::: check chk:alt-sign
1. Find the signs of $(1\ 2\ 3\ 4)$, $(1\ 2)(3\ 4\ 5)$ and $(1\ 2\ 3)(4\ 5\ 6\ 7\ 8)$.
2. Write $(1\ 4)$ as a product of adjacent transpositions.
3. Is the permutation of $\{1, \dots, 8\}$ with the bottom row $2\ 1\ 4\ 3\ 6\ 5\ 8\ 7$ even or odd?
:::
