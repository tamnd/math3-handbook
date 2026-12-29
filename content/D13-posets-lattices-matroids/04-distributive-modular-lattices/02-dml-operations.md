---
title: Orders and operations
---

D2 Chapter 9 defines a lattice as a poset in which each two elements $x$ and $y$ have a join $x \vee y$ and a meet $x \wedge y$ (@def:mob-lattice). So $\vee$ and $\wedge$ are two operations on the set $L$. In this chapter a lattice has at least one element. This section lists their laws and shows that the laws give back the order. Then it builds new lattices from old ones.

## The laws of join and meet

::: proposition prop:dml-laws (The laws of a lattice) {lean="none: Mathlib has the class `Lattice`; planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a lattice. For all $x, y, z \in L$:

1. $x \vee x = x$ and $x \wedge x = x$;
2. $x \vee y = y \vee x$ and $x \wedge y = y \wedge x$;
3. $(x \vee y) \vee z = x \vee (y \vee z)$ and $(x \wedge y) \wedge z = x \wedge (y \wedge z)$;
4. $x \vee (x \wedge y) = x$ and $x \wedge (x \vee y) = x$.

Moreover $x \le y$ holds exactly when $x \vee y = y$, and exactly when $x \wedge y = x$.

Conversely, let $L$ be a set with two operations $\vee$ and $\wedge$ that obey the laws 1 to 4. Define $x \le y$ when $x \vee y = y$. Then $\le$ is a partial order, $L$ is a lattice for it, and the join and the meet of this order are the given operations.
:::

::: proof
First let $L$ be a lattice. The least upper bound of $x$ and $x$ is $x$, and the definition of $x \vee y$ does not depend on the order of $x$ and $y$. This gives laws 1 and 2. For law 3, an element $u$ is above $(x \vee y) \vee z$ exactly when $u \ge x \vee y$ and $u \ge z$, so exactly when $u$ is above $x$, $y$ and $z$. The same holds for $x \vee (y \vee z)$. So both are the least upper bound of $\{x, y, z\}$. Law 4 holds since $x \wedge y \le x$, so the least upper bound of $x$ and $x \wedge y$ is $x$. The laws for $\wedge$ follow in the same way. Finally, $x \le y$ means that $y$ is the least upper bound of $x$ and $y$, that is $x \vee y = y$. In the same way $x \le y$ means $x \wedge y = x$.

Now let $L$ be a set with two operations that obey the laws. First, $x \vee y = y$ holds exactly when $x \wedge y = x$. If $x \vee y = y$, then $x \wedge y = x \wedge (x \vee y) = x$ by law 4. If $x \wedge y = x$, then $x \vee y = (x \wedge y) \vee y = y \vee (y \wedge x) = y$ by laws 2 and 4.

The relation $\le$ is reflexive by law 1. It is antisymmetric: $x \vee y = y$ and $y \vee x = x$ give $x = y$ by law 2. It is transitive: if $x \vee y = y$ and $y \vee z = z$, then $x \vee z = x \vee (y \vee z) = (x \vee y) \vee z = y \vee z = z$ by law 3.

The element $x \vee y$ is an upper bound of $x$, since $x \vee (x \vee y) = (x \vee x) \vee y = x \vee y$. By law 2 it is also an upper bound of $y$. Let $u$ be any upper bound of $x$ and $y$. Then $(x \vee y) \vee u = x \vee (y \vee u) = x \vee u = u$, so $x \vee y \le u$. So $x \vee y$ is the least upper bound. For the meet we use the second form of the order, $x \le y$ exactly when $x \wedge y = x$. Then the same steps with $\wedge$ in place of $\vee$ show that $x \wedge y$ is the greatest lower bound.
:::

The two constructions undo each other. From a lattice we get operations with the laws, and the order of these operations is the old order by the "moreover" part. From operations with the laws we get an order, and its join and meet are the old operations. So you can think of a lattice as an order or as an algebra, and use whichever is easier.

The laws come in pairs: each law for $\vee$ has a twin for $\wedge$. This gives the *duality principle*. The *dual* $L^*$ of a lattice $L$ is the same set with the reverse order: $x \le y$ in $L^*$ when $y \le x$ in $L$. It is again a lattice, with the join of $L$ as its meet and the meet of $L$ as its join. So when a statement holds in every lattice, the statement with $\le$ and $\ge$ exchanged, and $\vee$ and $\wedge$ exchanged, also holds in every lattice.

## Half of the operations is enough

To prove that a finite poset is a lattice, you need to check only one of the two operations.

::: proposition prop:dml-half (Meets give joins) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $P$ be a finite poset with a greatest element $\hat{1}$, in which each two elements have a meet. Then $P$ is a lattice. Dually, a finite poset with a least element $\hat{0}$, in which each two elements have a join, is a lattice.
:::

::: proof
Let $x, y \in P$, and let $U$ be the set of the upper bounds of $x$ and $y$. The set $U$ holds $\hat{1}$, so it is not empty. It is finite, since $P$ is finite. Write $U = \{u_1, \dots, u_k\}$ and let $m = u_1 \wedge u_2 \wedge \dots \wedge u_k$, computed two elements at a time. By induction on $k$, the element $m$ is the greatest lower bound of $U$: it is below each $u_i$, and each common lower bound of the $u_i$ is below $m$. Now $x$ is a lower bound of $U$, so $x \le m$, and in the same way $y \le m$. So $m \in U$. Since $m \le u$ for each $u \in U$, the element $m$ is the least upper bound of $x$ and $y$. The second statement is the dual of the first.
:::

Finiteness is used in one place: the meet of all of $U$ is built from finitely many meets of two elements. Without it the statement fails. Take the elements $\hat{0}$, $a$, $b$, $\hat{1}$ and $c_1, c_2, c_3, \dots$, with $\hat{0}$ below everything, $\hat{1}$ above everything, $a < c_n$ and $b < c_n$ for all $n$, and $c_1 > c_2 > c_3 > \dots$. Each two elements have a meet, for example $c_n \wedge c_m = c_{\max(n, m)}$ and $a \wedge b = \hat{0}$. But the upper bounds of $a$ and $b$ are the $c_n$ and $\hat{1}$, and no one of them is least. So $a \vee b$ does not exist.

## Sublattices, homomorphisms, products

::: definition def:dml-sublattice (Sublattice) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ be a lattice. A **sublattice** of $L$ is a nonempty subset $S \subseteq L$ such that $x \vee y \in S$ and $x \wedge y \in S$ for all $x, y \in S$.
:::

A sublattice is a lattice with the operations of $L$. Each interval $[a, b]$ of a lattice is a sublattice (D2 Chapter 9), and so is each chain. The sublattice *generated* by a nonempty subset $X$ is the smallest sublattice that contains $X$. It is the intersection of all sublattices that contain $X$, and its elements are the values of the expressions in elements of $X$ built with $\vee$ and $\wedge$.

::: pitfall pit:dml-subset-lattice (A lattice inside a lattice need not be a sublattice)
A subset can be a lattice in the order of $L$ and still not be a sublattice. In the Boolean lattice $B_3$ take $S = \{\emptyset, \{1\}, \{2\}, \{3\}, \{1, 2, 3\}\}$. In the order of inclusion, $S$ is the diamond $M_3$, a lattice in which the join of $\{1\}$ and $\{2\}$ is $\{1, 2, 3\}$. But the join in $B_3$ is $\{1, 2\} \notin S$. So $S$ is not a sublattice of $B_3$. The operations of a sublattice must be those of $L$.
:::

::: definition def:dml-homomorphism (Lattice homomorphism) {lean="none: planned for Math3/D13/Ch04Lattices.lean, which is not written yet"}
Let $L$ and $K$ be lattices. A **lattice homomorphism** is a map $f \colon L \to K$ with $f(x \vee y) = f(x) \vee f(y)$ and $f(x \wedge y) = f(x) \wedge f(y)$ for all $x, y \in L$. A bijective lattice homomorphism is an isomorphism, and then we write $L \cong K$.
:::

A lattice homomorphism keeps the order: if $x \le y$, then $x \vee y = y$, so $f(x) \vee f(y) = f(y)$, and $f(x) \le f(y)$. The converse fails. The map from $B_2$ to the chain $C_2 = \{0, 1, 2\}$ that sends a set to its size keeps the order. But it sends $\{1\} \vee \{2\} = \{1, 2\}$ to $2$, and $1 \vee 1 = 1$ in $C_2$. So it is not a homomorphism. The image $f(L)$ of a homomorphism is a sublattice of $K$. On the other hand, a bijection $f$ such that $f$ and its inverse both keep the order is an isomorphism, since the order fixes the join and the meet.

The *product* $L \times K$ of two lattices is the set of the pairs $(x, x')$, ordered as in D2 Chapter 9: $(x, x') \le (y, y')$ when $x \le y$ and $x' \le y'$. It is a lattice, and both operations act in each coordinate:

$$ \begin{aligned} (x, x') \vee (y, y') &= (x \vee y, \, x' \vee y') , \\ (x, x') \wedge (y, y') &= (x \wedge y, \, x' \wedge y') . \end{aligned} $$

Indeed $(u, u')$ is above both pairs exactly when $u \ge x, y$ and $u' \ge x', y'$, and the least such pair is $(x \vee y, x' \vee y')$.

::: example ex:dml-divisors-twelve (The divisors of 12)
The divisor lattice $D_{12}$ has the six elements $1, 2, 3, 4, 6, 12$. Here $4 \vee 6 = \operatorname{lcm}(4, 6) = 12$ and $4 \wedge 6 = \gcd(4, 6) = 2$, while $4 \vee 3 = 12$ and $4 \wedge 3 = 1$. The map $2^i 3^j \mapsto (i, j)$ is a bijection onto $C_2 \times C_1$, and it keeps the order both ways, as in D2 Chapter 9. So it is an isomorphism $D_{12} \cong C_2 \times C_1$. The interval $[2, 12]$ is the sublattice $\{2, 4, 6, 12\}$, a square. The subset $\{1, 4, 6, 12\}$ is not a sublattice, since $4 \wedge 6 = 2$ is missing.
:::

::: example ex:dml-five-lattices (The lattices with five elements)
Let $L$ be a lattice with five elements. It has $\hat{0}$ and $\hat{1}$, and the other three elements form a poset $Q$ with three elements. Up to isomorphism, $Q$ is one of five posets. It is a chain, or three pairwise incomparable elements, or one element below two incomparable ones, or two incomparable elements below one. Or else $Q$ is a pair $a < c$ and one more element $b$ that is comparable to neither. Put $\hat{0}$ below and $\hat{1}$ above $Q$. In each case each two elements get a join and a meet. For example in the third case the two upper elements of $Q$ have the lower element of $Q$ as their meet and $\hat{1}$ as their join. So we get exactly the five lattices of @fig:dml-five. The chain $Q$ gives the chain with five elements, and the three incomparable elements give $M_3$. The third case gives a square with a new bottom, the fourth a square with a new top, and the last case gives $N_5$. So in $N_5$ we have $\hat{0} < a < c < \hat{1}$ and $b$, with $a \vee b = c \vee b = \hat{1}$ and $a \wedge b = c \wedge b = \hat{0}$.
:::

The same method counts all lattices with $n$ elements up to isomorphism. For $n = 1, 2, \dots, 7$ the numbers are $1, 1, 1, 2, 5, 15, 53$. @exr:dml-count computes them.

::: check chk:dml-operations

1. In $D_{12}$, compute $(4 \vee 3) \wedge 6$ and $4 \vee (3 \wedge 6)$.
2. Show that the lattice laws 1 to 4 hold in $\mathbb{R}$ with $x \vee y = \max(x, y)$ and $x \wedge y = \min(x, y)$. Which order do they give?
3. Is the set $\{1, 2, 3, 12\}$ a sublattice of $D_{12}$? Is it a lattice in the order of divisibility?
:::
