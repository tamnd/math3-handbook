---
title: A theorem about orders
---

A finite group is solvable when it has a chain of subgroups, each normal in the next, with abelian quotients (A3, @def:solv-solvable). A solvable simple group is cyclic of prime order (A3, @lem:solv-simple). So the simple group $A_5$ is not solvable. Which orders can a simple group have when it is not abelian? This section states the answer of Burnside and the plan of its proof.

Throughout the chapter, $G$ is a finite group, and characters are the characters of representations over $\mathbb{C}$ of finite dimension.

## Two primes are not enough

For primes $p$ and $q$, a group of order $p^a$ is nilpotent, so it is solvable (A3, @prop:solv-p-group-nilpotent and @prop:solv-nilpotent-solvable). A3 also proved by counting that the groups of order $pq$ and $p^2q$ are solvable (A3, @cor:solv-pq). The general case of two primes does not yield to Sylow counts. Burnside's theorem settles it: for primes $p$ and $q$, every group of order $p^aq^b$ is solvable. A3 stated it as @thm:solv-burnside, and Section 7.5 proves it as @thm:bpq-burnside.

With @lem:solv-simple, the theorem says that the order of a simple group that is not abelian has at least three distinct prime factors. The bound is sharp, since $A_5$ has the order $2^2 \cdot 3 \cdot 5$. @fig:bpq-orders shows how many orders the theorem covers.

::: figure fig:bpq-orders {fig=a8-bpq-orders width=0.95}
The numbers from $1$ to $1000$ in $25$ rows of $40$. A shaded cell is a number $p^aq^b$ with at most two distinct prime factors, and there are $702$ of them. Every group of such an order is solvable. The $298$ white cells have three or more prime factors. The five orders $60$, $168$, $360$, $504$ and $660$ of the simple groups that are not abelian are marked.
:::

## The plan of the proof

Let $|G| = p^aq^b$ with $a, b \ge 1$. The proof has a step from group theory and a step from characters.

1. Let $Q$ be a Sylow $q$-subgroup and let $g \ne 1$ lie in the center of $Q$. The centralizer $C_G(g)$ contains $Q$, so the class of $g$ has a size that divides $p^a$.
2. A group with a class of size $p^k > 1$ is not simple (@thm:bpq-prime-power-class).

Step 2 starts from the column orthogonality of @thm:ctab-column-orthogonality. For $g \ne 1$ it gives
$$ \sum_{\chi \in \operatorname{Irr}(G)} \chi(1)\chi(g) = 0 . $$
The trivial character adds $1$. If the other terms with $p \nmid \chi(1)$ vanish, then $-1/p$ is a sum of the numbers $\frac{\chi(1)}{p}\chi(g)$. The left side is a fraction. The right side is an integer in a wider sense, and this is the contradiction. Two tools make the argument precise.

1. A ring of numbers that contains all character values, and that meets $\mathbb{Q}$ only in $\mathbb{Z}$. These are the algebraic integers of Section 7.2.
2. A reason for $\chi(g)$ to vanish. If $|C|$ and $\chi(1)$ are coprime, then $\chi(g) = 0$ or $|\chi(g)| = \chi(1)$. This is Burnside's class lemma of Section 7.4.

The table of $S_4$ shows the sum at work. The class of $(1\ 2\ 3)$ has $8 = 2^3$ elements, and the degrees are $1, 1, 2, 3, 3$. The characters of degree $3$ vanish at $(1\ 2\ 3)$, and the sum is $1 + 1 + 2 \cdot (-1) + 0 + 0 = 0$. Here the sign character has $|\operatorname{sgn}(g)| = 1 = \operatorname{sgn}(1)$, and this happens because $S_4$ has the normal subgroup $A_4$.

::: check chk:bpq-opening
1. Which orders below $60$ have three distinct prime factors?
2. The class of $(1\ 2)(3\ 4)$ in $S_4$ has $3$ elements. Check the column sum $\sum_\chi \chi(1)\chi(g) = 0$ there. Which characters $\chi$ with $3 \nmid \chi(1)$ have $|\chi(g)| = \chi(1)$?
3. Use the center to show that a group of order $p^a$ with $a \ge 2$ is not simple.
:::
