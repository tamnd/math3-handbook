---
title: Noetherian rings
---

The Hilbert basis theorem (A4, @thm:noeth-hilbert-basis) makes most rings of algebra and geometry Noetherian. The next proposition collects the ways to build new Noetherian rings from old ones.

::: proposition prop:nart-stability (New Noetherian rings from old)
Let $A$ be a Noetherian ring.

1. For every ideal $I$, the ring $A/I$ is Noetherian.
2. For every multiplicative set $S$, the ring $S^{-1}A$ is Noetherian.
3. Every finitely generated $A$-algebra $B = A[b_1, \dots, b_n]$ is Noetherian.
4. If $A'$ is Noetherian too, then so is $A \times A'$.
:::

::: proof
Part 1 is A4, @prop:noeth-quotient, and part 2 is @prop:lclz-noetherian. For part 3, the map $A[x_1, \dots, x_n] \to B$ with $x_i \mapsto b_i$ is onto. The polynomial ring is Noetherian by A4, @cor:noeth-polynomials, so $B$ is Noetherian by part 1. For part 4, every ideal of $A \times A'$ has the form $I \times I'$, since it contains $(1, 0)(a, a') = (a, 0)$ with each of its elements $(a, a')$. A rising chain $I_n \times I'_n$ stops when both chains $I_n$ and $I'_n$ stop.
:::

::: lean prop:nart-stability
:::

So $\mathbb{Z}[i]$, $k[x, y]/(xy)$, $\mathbb{Z}[\tfrac12]$ and $\mathbb{Z}[x]_{(2, x)}$ are Noetherian. A subring of a Noetherian ring need not be one (A4, @pit:noeth-subring).

## Noetherian induction

The maximal form of the chain condition gives a way of proving statements about all ideals at once.

::: definition def:nart-noetherian-induction (Noetherian induction)
Let $A$ be a ring and $P$ a property of ideals of $A$. To prove $P$ for every ideal by **Noetherian induction** is to prove one step: if $P$ holds for every ideal that strictly contains $I$, then it holds for $I$.
:::

::: lean def:nart-noetherian-induction
:::

The step includes the case $I = A$, where nothing strictly contains $I$, so $P(A)$ must be proved outright. It is the analogue of strong induction on $\mathbb{N}$, run downwards from the largest ideal. Often the step is stated for proper ideals, and $P(A)$ is checked by hand.

::: proposition prop:nart-noetherian-induction (Noetherian induction works)
Let $A$ be a Noetherian ring. If the step of @def:nart-noetherian-induction holds for $P$, then $P$ holds for every ideal of $A$.
:::

::: proof
Suppose the set $\Sigma$ of the ideals without $P$ is not empty. Since $A$ is Noetherian, $\Sigma$ has a maximal element $I$. Every ideal that strictly contains $I$ lies outside $\Sigma$, so it has $P$. By the step $I$ has $P$, a contradiction.
:::

::: lean prop:nart-noetherian-induction
:::

The same argument works for the closed sets of a Noetherian space with minimal elements. That was the existence part of the proof of @thm:prsp-components. @exr:nart-product-primes gives another use: in a Noetherian ring every proper ideal contains a product of primes that contain it.

## Radicals and their powers

In a general ring the radical of $I$ can be far from $I$. In a Noetherian ring a fixed power of the radical falls inside $I$.

::: proposition prop:nart-radical-power (A power of the radical)
Let $A$ be a Noetherian ring and $I$ an ideal. Then $\operatorname{rad}(I)^N \subseteq I$ for some $N \ge 1$. In particular the nilradical $\operatorname{nil}(A)$ is nilpotent.
:::

::: lean prop:nart-radical-power
:::

The proof is @exr:nart-radical-power. The ideal $\operatorname{rad}(I)$ has finitely many generators, each has a power in $I$, and a high power of the ideal is a sum of products in which some generator appears often. The case $I = 0$ gives the second claim, since $\operatorname{rad}(0) = \operatorname{nil}(A)$.

::: example ex:nart-staircase (A staircase in the plane)
Let $I = (x^2, xy, y^3)$ in $k[x, y]$. Since $x^2$ and $y^3$ lie in $I$, $\operatorname{rad}(I) = (x, y)$. The four monomials $x^3$, $x^2 y$, $x y^2$, $y^3$ of degree $3$ lie in $I$, so $(x, y)^3 \subseteq I$. But $y^2 \notin I$, so $(x, y)^2 \not\subseteq I$, and the least $N$ is $3$. @fig:nart-staircase draws the monomials of $I$ and the four monomials $1, x, y, y^2$ outside it.
:::

::: figure fig:nart-staircase {fig=a7-nart-staircase width=0.6}
The monomial $x^a y^b$ sits at $(a, b)$. Hollow dots lie in $I = (x^2, xy, y^3)$, and the ringed dots are its generators. The four filled dots are the monomials outside $I$. The dashed line of degree $3$ lies wholly in the hollow part.
:::

The Noetherian condition is needed. In $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ every $x_i$ is nilpotent, and $\operatorname{nil}(A) = (x_1, x_2, \dots)$, since the quotient by this ideal is $k$. Yet $x_1 x_2 \cdots x_n \neq 0$ lies in $\operatorname{nil}(A)^n$ for every $n$. So the nilradical is not nilpotent.

::: check chk:nart-noetherian
1. Show that $\mathbb{Z}[\sqrt{2}, \tfrac13]$ is Noetherian.
2. Find the least $N$ with $\operatorname{rad}(I)^N \subseteq I$ for $I = (72)$ in $\mathbb{Z}$.
3. Why is $x_1 x_2 \cdots x_n$ not $0$ in $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$?
:::
