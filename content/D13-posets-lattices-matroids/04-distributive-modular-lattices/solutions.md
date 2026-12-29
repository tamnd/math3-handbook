---
title: Solutions
---

## Check yourself

::: answer chk:dml-opening

1. $\operatorname{lcm}(4, 25) = 100$ and $\gcd(10, 100) = 10$. On the other side, $\gcd(10, 4) = 2$, $\gcd(10, 25) = 5$ and $\operatorname{lcm}(2, 5) = 10$. Both sides are 10.
2. Here $x = \{\mathbf{0}\} \le U = z$. The left side is $\{\mathbf{0}\} + (W \cap U) = \{\mathbf{0}\}$. The right side is $(\{\mathbf{0}\} + W) \cap U = W \cap U = \{\mathbf{0}\}$.
3. Take $X = \{1\}$, $Z = \{1, 2\}$ and $Y = \{3\}$. Then $X \cup (Y \cap Z) = \{1\} \cup \emptyset = \{1\}$, and $(X \cup Y) \cap Z = \{1, 3\} \cap \{1, 2\} = \{1\}$. Here $X \cup Y = \{1, 3\}$ is not a subset of $Z$, and still the law holds.
:::

::: answer chk:dml-operations

1. $(4 \vee 3) \wedge 6 = 12 \wedge 6 = 6$, and $4 \vee (3 \wedge 6) = 4 \vee 3 = 12$.
2. $\max(x, x) = x$, and $\max$ and $\min$ do not depend on the order of their arguments. Both $\max(\max(x, y), z)$ and $\max(x, \max(y, z))$ are the largest of the three numbers, and in the same way for $\min$. Since $\min(x, y) \le x$, we get $\max(x, \min(x, y)) = x$, and dually. The order is $x \le y$ exactly when $\max(x, y) = y$, the usual order of $\mathbb{R}$.
3. It is not a sublattice, since $2 \vee 3 = 6$ is missing. In the order of divisibility it is a lattice. There 1 is below all and 12 is above all. The only two incomparable elements, 2 and 3, have the least upper bound 12 and the greatest lower bound 1 in the set. It is a square.
:::

::: answer chk:dml-closure

1. Each $X$ lies in $\overline{X}$. If $X \subseteq Y$ and $X \ne \emptyset$, then $Y \ne \emptyset$ and $X \cup \{3\} \subseteq Y \cup \{3\}$. If $X = \emptyset$, then $\overline{X} = \emptyset \subseteq \overline{Y}$. Last, $\overline{X}$ is nonempty when $X$ is, and $\overline{X} \cup \{3\} = \overline{X}$, so $\overline{\overline{X}} = \overline{X}$. The closed sets are $\emptyset$, $\{3\}$, $\{1, 3\}$, $\{2, 3\}$ and $\{1, 2, 3\}$. Their lattice is a square with a new bottom $\emptyset$.
2. Yes. It holds $\{1, 2, 3\}$, and the only intersection that is new is $\{1\} \cap \{2\} = \emptyset$, which is in the family. The join $\{1\} \vee \{2\}$ is the smallest member that contains $\{1, 2\}$, so it is $\{1, 2, 3\}$.
3. $4 \vee 3 = 12$, so the closure is $\mathord{\downarrow} 12 = \{1, 2, 3, 4, 6, 12\}$, all of $D_{12}$.
:::

::: answer chk:dml-modular

1. The line $y$ is not in $z$, so $y \cap z = \{\mathbf{0}\}$ and the left side is $x$. The plane $x + y$ is not $z$, since it holds $y$. Two different planes through $x$ meet in $x$, so the right side is $x$ too.
2. Each subset of a chain is a chain, so a chain has no sublattice $N_5$. By @thm:dml-pentagon, $C_3$ is modular.
3. $4 \wedge 6 = 2$ and $4 \vee 6 = 12$. The intervals are $[2, 4] = \{2, 4\}$ and $[6, 12] = \{6, 12\}$, and the map sends $2 \mapsto 6$ and $4 \mapsto 12$.
:::

::: answer chk:dml-distributive

1. $p \vee (q \wedge r) = p \vee \hat{0} = p$, and $(p \vee q) \wedge (p \vee r) = \hat{1} \wedge \hat{1} = \hat{1}$. The dual law fails too.
2. None exists. The lattice $D_{12}$ is distributive by @exr:dml-divisors, so such an $a$ would give $4 = 2$ by @cor:dml-cancellation.
3. Only $N_5$ and $M_3$. A sublattice with five elements of a lattice with five elements is the whole lattice. The chain and the two squares with a new top or bottom are not isomorphic to $N_5$ or $M_3$.
:::

::: answer chk:dml-semimodular

1. The maximal chains $\hat{0} < a < c < \hat{1}$ and $\hat{0} < b < \hat{1}$ have the lengths 3 and 2. So $N_5$ is not graded, and Part 1 of the proof says that a semimodular lattice is graded.
2. $x \wedge y = \hat{0}$ and $x \vee y = 12|34$. The ranks give $1 + 1 = 2 + 0$, an equality.
3. Yes, since $|X| + |Y| = |X \cup Y| + |X \cap Y|$. This agrees with @cor:dml-both-sides, since $B_n$ is distributive and so modular.
:::

::: answer chk:dml-decompositions

1. The join-irreducible elements are the powers of primes 2, 4, 3, 9. The irredundant decomposition of 36 is $\{4, 9\}$.
2. For example $\hat{1} = 12 \vee 23 \vee 34$ and $\hat{1} = 12 \vee 13 \vee 14$. A set of atoms has the join $\hat{1}$ when its pairs connect the four points, and it is irredundant when no pair can be removed. A set of atoms is an irredundant decomposition of $\hat{1}$ exactly when its pairs form a tree on the four points, and each such tree has 3 edges. So both have 3 terms. @thm:dml-kurosh-ore does not apply here, since $\Pi_4$ is not modular.
3. In $D_{30}$ each $d$ has the complement $30/d$. In $D_{12}$ the elements 1 and 12 are complements, and so are 3 and 4. The elements 2 and 6 have no complement: a $y$ with $\gcd(2, y) = 1$ is 1 or 3, and $\operatorname{lcm}(2, 1) = 2$, $\operatorname{lcm}(2, 3) = 6$. For 6, only $y = 1$ has $\gcd(6, y) = 1$.
:::

::: answer chk:dml-free

1. $x \wedge (y \vee xz) = xy \vee xz$, by the distributive law and $x \wedge x = x$.
2. In the up-sets of the cube, a normal form is below $X_1$ exactly when each set of its antichain holds $x$, since $\chi_S \in X_1$ exactly when $1 \in S$. So the elements below $x$ are $xyz$, $xy$, $xz$, $xy \vee xz$ and $x$ itself.
3. The six elements $xy$, $xz$, $yz$, $x$, $y$, $z$. An antichain with two or more sets gives a join of smaller elements, and $xyz$ is the least element. Below $xy$ there is only $xyz$. Below $x$ there are $xyz$, $xy$, $xz$ and $xy \vee xz$, and the join of any two of them is at most $xy \vee xz < x$.
:::

::: solution exr:dml-five-distributive
The chain with five elements and the two squares with a new top or a new bottom are distributive, and $N_5$ and $M_3$ are not. A sublattice isomorphic to $N_5$ or $M_3$ has five elements, so in a lattice with five elements it is the whole lattice. The chain and the two squares are not isomorphic to $N_5$ or $M_3$. The chain has no pair of incomparable elements, and each square has exactly one such pair. But $N_5$ has two such pairs and $M_3$ three. So by @thm:dml-diamond these three are distributive. The lattices $N_5$ and $M_3$ are not, by Step 1 of the proof of @thm:dml-diamond.
:::

::: solution exr:dml-chain
In a chain, $x \vee y = \max(x, y)$ and $x \wedge y = \min(x, y)$. If $x \le y$ or $x \le z$, say $x \le y$, then $x \wedge (y \vee z) = x$, and $(x \wedge y) \vee (x \wedge z) = x \vee (x \wedge z) = x$. The case $x \le z$ is the same with $y$ and $z$ exchanged. Otherwise $y < x$ and $z < x$. Then $y \vee z = \max(y, z) < x$, and both sides are $y \vee z$. These cases cover all orders of $x$, $y$, $z$.

By @thm:dml-diamond: each subset of a chain is a chain, and neither $N_5$ nor $M_3$ is a chain. So a chain has no sublattice $N_5$ or $M_3$.
:::

::: solution exr:dml-divisors
Let $n = p_1^{e_1} \cdots p_r^{e_r}$. The map $d \mapsto (a_1, \dots, a_r)$, where $p_i^{a_i}$ is the power of $p_i$ in $d$, is a bijection from $D_n$ onto $C_{e_1} \times \dots \times C_{e_r}$. It keeps the order both ways, since $d \mid d'$ exactly when each exponent of $d$ is at most that of $d'$. So it is an isomorphism of lattices. Each chain $C_{e_i}$ is distributive by @exr:dml-chain. In a product the operations act in each coordinate, so the law holds in each coordinate and so in the product. An isomorphism carries the law over to $D_n$. For $n = 1$ the lattice has one element, and the law holds.
:::

::: solution exr:dml-m3-modular
Let $x \le z$. If $x = z$, both sides are $x$: $x \vee (y \wedge x) = x$ and $(x \vee y) \wedge x = x$ by absorption. If $x < z$, then in $M_3$ either $x = \hat{0}$ or $z = \hat{1}$, since two middle elements are not comparable. For $x = \hat{0}$ both sides are $y \wedge z$. For $z = \hat{1}$ both sides are $x \vee y$. So only the pairs with $x = z$, with $x = \hat{0}$ and with $z = \hat{1}$ need a check, and in each the two sides agree.
:::

::: solution exr:dml-n5-complements
The complement of $\hat{0}$ is only $\hat{1}$, and conversely. For $a$, the elements $y$ with $a \wedge y = \hat{0}$ are $\hat{0}$ and $b$, and only $b$ has $a \vee b = \hat{1}$. In the same way $c$ has only the complement $b$. For $b$, the elements $y$ with $b \wedge y = \hat{0}$ are $\hat{0}$, $a$ and $c$, and $a \vee b = c \vee b = \hat{1}$. So $b$ has the two complements $a$ and $c$, and $N_5$ is complemented. By @cor:dml-cancellation, in a distributive lattice each element has at most one complement. So $N_5$ is not distributive.
:::

::: solution exr:dml-sublattice
1. A sublattice $S$ uses the operations of $L$. So for $x, y, z \in S$ the two sides of @eq:dml-distributive are computed in $L$, where they are equal.
2. For $x, y \in L$ we have $f(x) \vee f(y) = f(x \vee y) \in f(L)$, and in the same way for meets, so $f(L)$ is a sublattice. For $u = f(x)$, $v = f(y)$, $w = f(z)$,

    $$ u \wedge (v \vee w) = f(x \wedge (y \vee z)) = f((x \wedge y) \vee (x \wedge z)) = (u \wedge v) \vee (u \wedge w) . $$

3. The set $S = \{\emptyset, \{1\}, \{2\}, \{3\}, \{1, 2, 3\}\}$ of @pit:dml-subset-lattice is a diamond $M_3$ in the order of $B_3$, so it is not distributive. This does not contradict part 1, since $S$ is not a sublattice: its join of $\{1\}$ and $\{2\}$ is $\{1, 2, 3\}$, not the join $\{1, 2\}$ of $B_3$.
:::

::: solution exr:dml-median
1. Each of $x \wedge y$, $y \wedge z$, $z \wedge x$ is below each of $x \vee y$, $y \vee z$, $z \vee x$. For example $x \wedge y \le y \le y \vee z$. So $m \le m'$.
2. By the dual law of @prop:dml-two-laws, $(y \vee x) \wedge (y \vee z) = y \vee (x \wedge z)$. Then the first law gives

    $$ \begin{aligned} m' &= \bigl( y \vee (x \wedge z) \bigr) \wedge (z \vee x) = \bigl( y \wedge (z \vee x) \bigr) \vee (x \wedge z) \\ &= (y \wedge z) \vee (y \wedge x) \vee (x \wedge z) = m , \end{aligned} $$

    where the middle step uses $(x \wedge z) \wedge (z \vee x) = x \wedge z$.
3. In $M_3$ with the middle elements $p$, $q$, $r$, all meets of two are $\hat{0}$ and all joins of two are $\hat{1}$, so $m = \hat{0}$ and $m' = \hat{1}$. In $N_5$, $m = \hat{0} \vee \hat{0} \vee a = a$ and $m' = \hat{1} \wedge \hat{1} \wedge c = c$. If $L$ is not distributive, it has a sublattice $N_5$ or $M_3$ by @thm:dml-diamond, and these three elements give $m \ne m'$ in $L$. With part 2 this proves the claim.
:::

::: solution exr:dml-affine-plane
1. The plane is in $L$. Two different lines meet in one point or in $\emptyset$, a point and a line meet in the point or in $\emptyset$, and two points meet in $\emptyset$. So $L$ is closed under intersection, and it has $1 + 4 + 6 + 1 = 12$ members. The meet is $\cap$. The join of two different points is the line through them. The join of a point and a line that does not hold it is the plane. So is the join of two different lines, since no member of $L$ has three points.
2. Each maximal chain is $\emptyset$, a point, a line, the plane, of length 3. So $L$ is graded, with the ranks 0, 1, 2, 3. For comparable $x$, $y$ the two sides of @eq:dml-rank-inequality are equal. For two points, $1 + 1 = 2 + 0$. For a point and a line without it, $1 + 2 = 3 + 0$. For two lines with a common point, $2 + 2 = 3 + 1$. For two lines with no common point, $2 + 2 > 3 + 0$. So the inequality holds, and $L$ is semimodular by @thm:dml-semimodular.
3. The lines $\ell = \{00, 10\}$ and $\ell' = \{01, 11\}$ give $2 + 2 > 3 + 0$. The elements $\emptyset < \{00\} < \ell < \mathbb{F}_2^2$ and $\ell'$ form a pentagon: $\{00\} \wedge \ell' = \ell \wedge \ell' = \emptyset$, and $\{00\} \vee \ell' = \ell \vee \ell' = \mathbb{F}_2^2$.
:::

::: solution exr:dml-n5-semimodular
1. Take $x = b$ and $y = a$. Then $x \wedge y = \hat{0} \lessdot b$, but $x \vee y = \hat{1}$ and $a < c < \hat{1}$, so $\hat{1}$ does not cover $a$.
2. The map $\hat{0} \mapsto \hat{1}$, $a \mapsto c$, $c \mapsto a$, $b \mapsto b$, $\hat{1} \mapsto \hat{0}$ reverses the order of $N_5$, so it is an isomorphism of $N_5$ onto its dual. The dual is then not semimodular, which means that $N_5$ is not lower semimodular.
3. Take $\hat{0}$, two atoms $a$ and $b$, three elements $a \vee b$, $a^{+}$ and $b^{+}$ of rank 2, where $a^{+}$ covers only $a$ and $b^{+}$ covers only $b$, and $\hat{1}$ above all. Each maximal chain has length 3. The pairs that are not comparable give $1 + 1 = 2 + 0$ for $a, b$; $1 + 2 = 3 + 0$ for $a, b^{+}$ and for $b, a^{+}$; $2 + 2 = 3 + 1$ for $a^{+}, a \vee b$ and for $b^{+}, a \vee b$; and $2 + 2 > 3 + 0$ for $a^{+}, b^{+}$. So the lattice is semimodular by @thm:dml-semimodular and not modular by @cor:dml-both-sides.
:::

::: solution exr:dml-closure-count
1. A family of subsets of a finite set is finite. So an intersection of a nonempty subfamily is an intersection of finitely many sets, and we can take it two at a time.
2. Write $A = \{2, 3\}$, $B = \{1, 3\}$, $C = \{1, 2\}$. Two of these meet in a point, and two points meet in $\emptyset$.

    - No pair. The one-point sets in $\mathcal{C}$ form any set $S$ of points. If $|S| \le 1$, the set $\emptyset$ may be in or out, which gives $2 + 3 \cdot 2 = 8$ systems. If $|S| \ge 2$, then $\emptyset$ must be in, which gives 4. Together 12.
    - One pair, say $C$. If $3 \in S$, then $\{3\} \cap C = \emptyset$ must be in. If $|S| \ge 2$, then $\emptyset$ must be in too. So $\emptyset$ is free only for $S = \emptyset$, $\{1\}$, $\{2\}$. This gives $3 \cdot 2 + 5 = 11$, and $3 \cdot 11 = 33$ for the three pairs.
    - Two pairs, say $B$ and $C$. Then $B \cap C = \{1\}$ must be in. For $S = \{1\}$ the set $\emptyset$ is free, and for the three larger $S$ it must be in. This gives 5, and 15 for the three choices.
    - Three pairs. Then all points and $\emptyset$ are in, and $\mathcal{C}$ holds all 8 subsets. This gives 1.

    The total is $12 + 33 + 15 + 1 = 61$. The test `TestClosureSystems` of `examples/D13/lattice` counts the same number.
3. A lattice isomorphic to $B_3$ has 8 elements, so only the family of all subsets gives $B_3$. A family is a chain of sets exactly when its lattice is a chain. A chain with four members holds $\{1, 2, 3\}$ and three proper subsets of the sizes 0, 1, 2, one inside the next. There are $3 \cdot 2 = 6$ such chains, and each is a closure system.
:::

::: solution exr:dml-convex
1. The intersection of two convex sets is convex: $\{i, \dots, j\} \cap \{k, \dots, l\}$ is $\{\max(i, k), \dots, \min(j, l)\}$ or empty. The set $E$ is convex. There are $n(n + 1)/2$ pairs $i \le j$, and one empty set. The join of two nonempty convex sets is the smallest convex set that holds both, $\{\min, \dots, \max\}$ of their union. The empty set is the least element.
2. $\{i, \dots, j\} = \{i\} \vee \{j\}$, and $\emptyset$ is the empty join, so the lattice is atomistic. A convex set $x \ne E$ is covered exactly by the convex sets with one more point, so each maximal chain adds one point at each step, from $\emptyset$ to $E$. So the lattice is graded of rank $n$, and $\rho(x) = |x|$.
3. If $x \cap y \ne \emptyset$, then $x \cup y$ is convex, so $x \vee y = x \cup y$ and $x \wedge y = x \cap y$, and the two sides are equal. If $x \cap y = \emptyset$, then $\rho(x \wedge y) = 0$ and $x \vee y \supseteq x \cup y$, so $\rho(x \vee y) \ge \rho(x) + \rho(y)$. As in the proof of @cor:dml-both-sides, the dual has the rank $n - \rho$, and this inequality is @eq:dml-rank-inequality for the dual. So the dual is semimodular by @thm:dml-semimodular. For $n \ge 3$, the sets $x = \{1\}$ and $y = \{3\}$ give $1 + 1 < 3 + 0$, so the lattice is not semimodular.
4. A complement $y$ of $\{2\}$ has $2 \notin y$, and $\{2\} \vee y = E$, so $y$ holds 1 and $n$. A convex set that holds 1 and $n$ holds 2. So no complement exists. The lattice is atomistic and not complemented. This does not contradict @prop:dml-atomistic, since the lattice is not semimodular, and so not modular.
:::

::: solution exr:dml-count
The program prints the following counts for $n = 1, \dots, 7$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| lattices | 1 | 1 | 1 | 2 | 5 | 15 | 53 |
| distributive | 1 | 1 | 1 | 2 | 3 | 5 | 8 |
| modular | 1 | 1 | 1 | 2 | 4 | 8 | 16 |
| semimodular | 1 | 1 | 1 | 2 | 4 | 8 | 17 |

`All` lists the orders on the elements between $\hat{0}$ and $\hat{1}$, keeps those that give a lattice, and keeps one lattice of each class of isomorphism. By hand: a lattice with four elements has two middle elements, and they are comparable or not. This gives the chain $C_3$ and the square $B_2$, both distributive. The five lattices with five elements are those of @ex:dml-five-lattices. Three are distributive by @exr:dml-five-distributive, $M_3$ is modular and not distributive, and $N_5$ is not semimodular by @exr:dml-n5-semimodular. So the counts for $n = 5$ are 3, 4 and 4, as the program says. The one semimodular lattice with 7 elements that is not modular is the one of @exr:dml-n5-semimodular.
:::

::: solution exr:dml-lean
The first proof uses the law of joins over meets, `sup_inf_left`, and then $x \sqcup z = z$, which is `sup_eq_right.mpr h`. The second applies the first to the natural numbers, where $\sqcup$ is $\max$ and $\sqcap$ is $\min$. For the divisors of a number, the exponents of one prime $p$ in $\gcd$ and $\operatorname{lcm}$ are the $\min$ and the $\max$ of the exponents, as in @sec:dml-opening. So this is the modular law for $p^a$, $p^b$, $p^c$.

```lean
import Mathlib

theorem modular_of_distrib {α : Type*} [DistribLattice α] {x z : α} (y : α) (h : x ≤ z) :
    x ⊔ (y ⊓ z) = (x ⊔ y) ⊓ z := by
  rw [sup_inf_left, sup_eq_right.mpr h]

example (a b c : ℕ) (h : a ≤ c) : max a (min b c) = min (max a b) c :=
  modular_of_distrib b h
```
:::

::: solution exr:dml-chains-length
1. The elements $d_i \vee c_1$ increase with $i$, and they lie in $[c_1, \hat{1}]$. Let $d_i \vee c_1 = d_{i+1} \vee c_1$. If $c_1 \le d_i$, this says $d_i = d_{i+1}$, which is false. So $c_1 \not\le d_i$, and then $c_1 \wedge d_i = \hat{0}$, since $c_1$ is an atom. The condition on covers, used for $c_1$ and $d_i$, gives $d_i \lessdot d_i \vee c_1$. Now $d_i < d_{i+1} \le d_{i+1} \vee c_1 = d_i \vee c_1$, so $d_{i+1} = d_i \vee c_1$, and $c_1 \le d_{i+1}$. So $i$ is the last index with $c_1 \not\le d_i$. There is at most one such index.
2. For $n = 0$ the lattice has one element. Let $n \ge 1$. The interval $[c_1, \hat{1}]$ is semimodular, since it has the same joins, meets and covers, and $c_1 \lessdot \dots \lessdot c_n$ is a maximal chain of length $n - 1$ in it. By induction, each chain of $[c_1, \hat{1}]$ has at most $n$ elements. Let $d_0 < \dots < d_m$ be a finite chain of $L$. By part 1, the elements $d_i \vee c_1$ form a chain in $[c_1, \hat{1}]$ with at least $m$ different elements. So $m \le n$, and the chain has at most $n + 1$ elements. An infinite chain would have a finite part with $n + 2$ elements, so it does not exist.
3. Let $D$ be a maximal chain. By part 2 it is finite, of length $m \le n$. It holds $\hat{0}$ and $\hat{1}$, and each step of $D$ is a cover, since $D$ is maximal. So part 2 applies with $D$ in the place of the chain $c_0, \dots, c_n$, and gives $n \le m$. So $m = n$.
:::

::: solution exr:dml-two-chains
1. Each element of the generated sublattice is the value of an expression in finitely many elements of $C \cup D$. Take three elements of it, and finite sets $C_0 \subseteq C$ and $D_0 \subseteq D$ of the elements that their expressions use. Let $o$ be the meet and $i$ the join of $C_0 \cup D_0$. Then $C_0 \cup \{o, i\}$ and $D_0 \cup \{o, i\}$ are finite chains with the common ends $o$ and $i$. The three elements lie in the sublattice that these chains generate. If that sublattice is distributive, the law holds for the three elements.
2. For $p = 1$, the claim is $c_0 \vee (c_1 \wedge \delta_1) = c_1 \wedge (c_0 \vee \delta_1)$, the modular law for $c_0 \le c_1$. Let $p \ge 2$, and let $A$ and $c_{p-1} \wedge B$ be the two sides for $p - 1$, so $A = c_{p-1} \wedge B$ with $B = \bigwedge_{s < p} (c_{s-1} \vee \delta_s)$ by induction. The left side for $p$ is $A \vee (c_p \wedge \delta_p)$. Since $A \le c_{p-1} \le c_p$, the modular law gives $A \vee (\delta_p \wedge c_p) = (A \vee \delta_p) \wedge c_p$. Since $\delta_p \le \delta_s \le c_{s-1} \vee \delta_s$ for $s < p$, we have $\delta_p \le B$, and the modular law gives

    $$ A \vee \delta_p = \delta_p \vee (c_{p-1} \wedge B) = (\delta_p \vee c_{p-1}) \wedge B . $$

    So the left side for $p$ is $c_p \wedge (c_{p-1} \vee \delta_p) \wedge B$, which is the right side for $p$.
3. The maximum and the minimum of two non-increasing functions are non-increasing. So $H$ is a sublattice of the product of $p$ chains $\{0, \dots, q\}$, and it is distributive by @exr:dml-chain and @exr:dml-sublattice. Let $h, h' \in H$, and put $\delta_s = d_{h(s)}$ and $\delta'_s = d_{h'(s)}$. Since $D$ is a chain, $d_{\max(h(s), h'(s))} = \delta_s \vee \delta'_s$, and since $\delta_s$ and $\delta'_s$ are comparable, $c_s \wedge (\delta_s \vee \delta'_s) = (c_s \wedge \delta_s) \vee (c_s \wedge \delta'_s)$. So the left side of @eq:dml-staircase gives $\varphi(h \vee h') = \varphi(h) \vee \varphi(h')$. In the same way the right side gives $\varphi(h \wedge h') = \varphi(h) \wedge \varphi(h')$. For $1 \le s \le p$, let $h(r) = q$ for $r \le s$ and $h(r) = 0$ for $r > s$. Then $\varphi(h) = c_0 \vee c_1 \vee \dots \vee c_s \vee o = c_s$. The function $h = 0$ gives $c_0$. For $0 \le t \le q$, the constant function $h = t$ gives $\varphi(h) = c_0 \vee (c_p \wedge d_t) = o \vee d_t = d_t$, since the terms $c_s \wedge d_t$ increase with $s$.
4. By @exr:dml-sublattice, $\varphi(H)$ is a distributive sublattice of $L$. It holds both chains, so it holds the sublattice that they generate. This sublattice is then distributive by @exr:dml-sublattice.
:::

::: solution exr:dml-relative
Let $x \le z \le y$. The set of the $w \in [x, y]$ with $z \wedge w = x$ holds $x$, and $L$ is finite, so it has a maximal element $w$. Suppose $z \vee w < y$. Since $y$ is a join of atoms, some atom $p \le y$ has $p \not\le z \vee w$. Then $p \not\le w$, so $w \wedge p = \hat{0} \lessdot p$, and the condition on covers gives $w \lessdot w \vee p$. Let $u = z \wedge (w \vee p)$. Then $x = z \wedge w \le u$. If $u \le w$, then $u \le z \wedge w = x$, so $u = x$. If $u \not\le w$, then $w < w \vee u \le w \vee p$, so $w \vee u = w \vee p$, since $w \vee p$ covers $w$. Then $p \le w \vee u \le w \vee z$, which is false. So $z \wedge (w \vee p) = x$. Since $w \vee p \le y$, the element $w \vee p$ is in $[x, y]$ and larger than $w$, against the choice of $w$. So $z \vee w = y$, and $w$ is a complement of $z$ in $[x, y]$.
:::

::: solution exr:dml-dilworth
1. If $g(x) = 0$ for all $x$, take a minimal row $j$ with $c_j \ne 0$. Then $g(j) = c_j + \sum_{j' < j} c_{j'} = c_j \ne 0$, which is false. So all $c_j$ are 0.
2. If $j \le a$, then $j \vee a = a$. Otherwise $j \in \operatorname{Irr}(L)$, and $j$ covers exactly one element $j_*$. Each $y < j$ satisfies $y \le j_*$, so $j \wedge a \le j_*$. By @thm:dml-transposition, $y \mapsto y \vee a$ is an isomorphism from $[j \wedge a, j]$ onto $[a, j \vee a]$. In $[j \wedge a, j]$ the element $j$ covers exactly one element, so in $[a, j \vee a]$ the element $j \vee a$ covers exactly one element. All elements that $j \vee a$ covers in $[a, \hat{1}]$ lie in $[a, j \vee a]$. So $j \vee a \in \operatorname{Irr}([a, \hat{1}])$. The elements that cover some $x \ge a$ are also $\ge a$, so an element $x \ge a$ is covered by exactly one element in $L$ exactly when it is covered by exactly one element in $[a, \hat{1}]$. This gives $M([a, \hat{1}]) = M(L) \cap [a, \hat{1}]$.
3. For $x \ge a$, the row $j$ has $j \le x$ exactly when $j \vee a \le x$. So $g(x) = \sum_{k \le x} c'_k$ on $[a, \hat{1}]$, where $k$ runs over $\operatorname{Irr}([a, \hat{1}]) \cup \{a\}$ and $c'_k$ is the sum of the $c_j$ with $j \vee a = k$. This $g$ vanishes on $M([a, \hat{1}]) \cup \{\hat{1}\}$ by part 2. The interval is a modular lattice with fewer elements, so by induction and part 1 all $c'_k$ are 0, and $g = 0$ on $[a, \hat{1}]$. Each $x \ne \hat{0}$ lies above an atom. The induction starts with $|L| = 1$, where the only row and the only column are $\hat{0} = \hat{1}$.
4. If $L$ has one atom, then $\hat{0}$ is covered by exactly one element, so $\hat{0} \in M(L)$ and $g(\hat{0}) = 0$ by assumption. If $L$ has two atoms $a \ne b$, let $z = a \vee b$. By @cor:dml-both-sides, $\rho(z) = 2$, so the elements below $z$ are $\hat{0}$, the $t \ge 2$ atoms $p \le z$, and $z$. The element $z$ covers at least two atoms, so it is not a row. Part 3 gives $0 = g(p) = c_{\hat{0}} + c_p$ for each of the $t$ atoms, and $0 = g(z) = c_{\hat{0}} + \sum_p c_p = (1 - t) c_{\hat{0}}$. So $c_{\hat{0}} = 0$. If $L$ has one element, part 3 has treated it.
5. By parts 1 to 4, the $|\operatorname{Irr}(L)| + 1$ rows of $A$ are linearly independent vectors in a space of dimension $|M(L)| + 1$. So $|\operatorname{Irr}(L)| \le |M(L)|$. The dual of $L$ is modular, and its join-irreducible elements are the meet-irreducible elements of $L$. So also $|M(L)| \le |\operatorname{Irr}(L)|$. The test `TestDilworth` of `examples/D13/lattice` checks the rank of $A$ and the general statement of Dilworth on all modular lattices with at most 7 elements.
:::
