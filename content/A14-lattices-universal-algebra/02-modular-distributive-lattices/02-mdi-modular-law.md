---
title: The modular law
---

This section names the two laws of the chapter. It proves that the lattices of @sec:mdi-opening satisfy the weaker one. Then it introduces the two lattices with five elements that break them.

## Modular and distributive lattices

In each lattice, $x \le z$ gives
$$ x \vee (y \wedge z) \le (x \vee y) \wedge z . $$ {#eq:mdi-modular-inequality}
Indeed $x$ lies below $x \vee y$ and below $z$, and $y \wedge z$ lies below $y \le x \vee y$ and below $z$. So both terms of the left side lie below the right side.

::: definition def:mdi-modular (Modular lattice) {lean="none: Mathlib has IsModularLattice, with the field sup_inf_le_assoc_of_le, at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
A lattice $L$ is *modular* when $x \le z$ gives $x \vee (y \wedge z) = (x \vee y) \wedge z$ for all $x, y, z \in L$.
:::

Take the dual of the modular law: exchange $\vee$ and $\wedge$, and reverse the order. The result is the same law with the names $x$ and $z$ exchanged. So the dual of a modular lattice is modular. A sublattice of a modular lattice is modular, since the law speaks only of joins, meets and the order.

::: definition def:mdi-distributive (Distributive lattice) {lean="none: Mathlib has the class DistribLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
A lattice $L$ is *distributive* when for all $x, y, z \in L$
$$ x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z) . $$ {#eq:mdi-d1}
:::

::: proposition prop:mdi-distributive-dual (The two distributive laws) {lean="none: Mathlib proves the two laws from one in DistribLattice.ofInfSupLe at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
A lattice satisfies @eq:mdi-d1 for all $x, y, z$ exactly when it satisfies $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z)$ for all $x, y, z$. Each distributive lattice is modular.
:::

::: proof
Suppose @eq:mdi-d1. We apply it twice, with absorption and associativity:
$$ \begin{aligned} (x \vee y) \wedge (x \vee z) &= ((x \vee y) \wedge x) \vee ((x \vee y) \wedge z) = x \vee (x \wedge z) \vee (y \wedge z) \\ &= x \vee (y \wedge z) . \end{aligned} $$
The converse is the dual argument. Now let $L$ be distributive and $x \le z$. By the second law, $x \vee (y \wedge z) = (x \vee y) \wedge (x \vee z) = (x \vee y) \wedge z$.
:::

This is the route of Burris and Sankappanavar [@burrissankappanavar1981, Theorems I.3.2 and I.3.4]. Chains, the divisors of a number and the subsets of a set form distributive lattices (@exr:mdi-chain, @exr:mdi-divisors).

## The pentagon and the diamond

The *pentagon* $N_5$ has the elements $0 < a < b < 1$ and a fifth element $c$ with $a \wedge c = b \wedge c = 0$ and $a \vee c = b \vee c = 1$. The *diamond* $M_3$ has a least element $0$, a largest element $1$, and three elements $a$, $b$, $c$ between them. Each two of $a$, $b$, $c$ have the meet $0$ and the join $1$. @fig:mdi-n5-m3 shows both. Burris and Sankappanavar write $M_5$ for the diamond [@burrissankappanavar1981, Section I.3]. This volume writes $M_3$, for its three middle elements.

::: figure fig:mdi-n5-m3 {fig=a14-mdi-n5-m3 width=0.6}
Left: the pentagon $N_5$, which is not modular. Right: the diamond $M_3$, which is modular and not distributive.
:::

The pentagon is not modular: $a \le b$, but $a \vee (c \wedge b) = a$ and $(a \vee c) \wedge b = b$.

The diamond is modular. Let $x \le z$ in $M_3$, and let $y \in M_3$. If $x = z$, then both sides of the law are $x$, by absorption:
$$ x \vee (y \wedge x) = x , \qquad (x \vee y) \wedge x = x . $$
If $x < z$, then $x = 0$ or $z = 1$, since the only element strictly above an atom is $1$. For $x = 0$ the two sides are
$$ 0 \vee (y \wedge z) = y \wedge z , \qquad (0 \vee y) \wedge z = y \wedge z . $$
For $z = 1$ the two sides are
$$ x \vee (y \wedge 1) = x \vee y , \qquad (x \vee y) \wedge 1 = x \vee y . $$
The diamond is not distributive: $a \wedge (b \vee c) = a$, while $(a \wedge b) \vee (a \wedge c) = 0$.

::: example ex:mdi-klein (The subgroups of the Klein four-group)
The Klein four-group $V = \{1, u, v, uv\}$ has three subgroups of order $2$: $\langle u \rangle$, $\langle v \rangle$ and $\langle uv \rangle$. Each two of them meet in $1$ and generate $V$. So the lattice of the subgroups of $V$ is $M_3$. Since $V$ is abelian, these subgroups are normal. So the lattice of the normal subgroups of a group need not be distributive. Burris and Sankappanavar ask for this lattice in an exercise [@burrissankappanavar1981, Section I.3, Exercise 5]. The test of the package finds the five subgroups and checks that they form $M_3$.
:::

The lattice of the normal subgroups is always modular, as we now prove.

## Modular lattices from algebra

::: proposition prop:mdi-modular-examples (Modular lattices in algebra) {lean="none: Mathlib has instances of IsModularLattice for Submodule and for the subgroups of a commutative group at commit fc4f59e577f; the tie waits for Math3/A14/Ch02ModularDistributive.lean"}
Each of the following, ordered by inclusion, is a modular lattice:

1. the normal subgroups of a group;
2. the subgroups of an abelian group;
3. the submodules of a module over a ring;
4. the ideals of a ring.
:::

::: proof
Let $G$ be a group, and let $\mathcal{S}$ be a set of subgroups of $G$ such that $H \cap K \in \mathcal{S}$ and $HK \in \mathcal{S}$ for all $H, K \in \mathcal{S}$. Each subgroup that contains $H$ and $K$ contains $HK$. So $HK$ is the join of $H$ and $K$ in $\mathcal{S}$, and $H \cap K$ is their meet. So $\mathcal{S}$ is a lattice, and @eq:mdi-normal-law is the modular law in $\mathcal{S}$.

It remains to check the conditions on $\mathcal{S}$. For part 1, if $N$ and $K$ are normal, then $NK$ is a subgroup, since $nk \, n'k' = n (kn'k^{-1}) kk'$ and $(nk)^{-1} = k^{-1}n^{-1} = (k^{-1}n^{-1}k)k^{-1}$. It is normal, since $g \, nk \, g^{-1} = (gng^{-1})(gkg^{-1})$. An intersection of normal subgroups is normal. Part 2 follows, since each subgroup of an abelian group is normal. For part 3, the submodules are subgroups of the abelian group $(M, +)$, and $N + P$ and $N \cap P$ are submodules when $N$ and $P$ are. For part 4, the ideals are subgroups of $(R, +)$, and the sum and the intersection of two ideals are ideals (@prop:rng-ideal-operations).
:::

::: check chk:mdi-modular-law

1. Show that the dual of $N_5$ is isomorphic to $N_5$.
2. Find three subspaces of $\mathbb{R}^2$ that form a sublattice isomorphic to $M_3$.
:::
