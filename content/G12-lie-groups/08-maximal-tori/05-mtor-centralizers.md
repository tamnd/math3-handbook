---
title: Centralizers and conjugacy classes
---

Which elements commute with a given torus $S \subseteq G$? They form the centralizer $Z_G(S)$, a closed subgroup. In the next proof a torus and one more element are put together into one maximal torus.

::: theorem thm:mtor-centralizer (Centralizers of tori) {lean="none: the proof needs the conjugacy of maximal tori, which this library has not stated yet"}
Let $G$ be a compact connected Lie group, and let $S \subseteq G$ be a torus.

1. If $x \in G$ commutes with each element of $S$, then some maximal torus of $G$ contains $S$ and $x$.
2. $Z_G(S)$ is connected. It is the union of the maximal tori of $G$ that contain $S$.
3. If $T$ is a maximal torus, then $Z_G(T) = T$. So only the neutral element of $W$ keeps each element of $T$.
:::

::: proof
*Part 1.* Let $A$ be the closure of the group that $S$ and $x$ generate. It is a compact abelian Lie group, but it need not be connected. Its identity component $A_0$ is a torus, and it contains $S$. The quotient $A/A_0$ is finite, because the cosets of $A_0$ are open. The union of the cosets $x^kA_0$ is a finite union of closed sets, so it is closed. It contains $S$ and $x$, so it is $A$. Hence $A/A_0$ is cyclic, and the class of $x$ generates it. Let $m$ be its order. So $x^m \in A_0$.

Let $t_0$ be a topological generator of $A_0$. The element $t_0x^{-m}$ is in the torus $A_0$. Since $\exp$ maps the Lie algebra of $A_0$ onto $A_0$, there is an $a \in A_0$ with $a^m = t_0x^{-m}$. Put $y = xa$. Then $y^m = x^ma^m = t_0$. Let $B$ be the closure of the set of the powers of $y$. It contains the powers of $t_0$, so it contains $A_0$. In particular $a \in B$, and so $x = ya^{-1} \in B$. By @thm:mtor-conjugacy the element $y$ lies in a maximal torus of $G$. This torus is closed, so it contains $B$, and with it $S$ and $x$.

*Part 2.* By part 1 each $x \in Z_G(S)$ lies in a maximal torus that contains $S$. A maximal torus that contains $S$ is abelian, so it lies in $Z_G(S)$. It is connected and contains $e$. A union of connected sets with a common point is connected.

*Part 3.* The only maximal torus that contains $T$ is $T$. If $nT \in W$ keeps each element of $T$, then $n \in Z_G(T) = T$.
:::

For one element of $G$ the centralizer can have more than one component.

::: example ex:mtor-centralizer-so3 (A centralizer that is not connected)
Let $s = \operatorname{diag}(-1, -1, 1) \in SO(3)$, the turn by $180^\circ$ about the $z$-axis. A rotation commutes with $s$ exactly if it keeps the eigenspaces of $s$, the plane $z = 0$ and the $z$-axis. So $Z_G(s)$ is the group $N(T)$ of @ex:mtor-weyl-su2. It is isomorphic to $O(2)$ and has two components. In the theorem $S$ is a torus, and the group $\{I, s\}$ is none.
:::

## Conjugate elements of the torus

::: proposition prop:mtor-conjugate-in-t (Conjugation inside a maximal torus) {lean="none: the proof needs the conjugacy of maximal tori, which this library has not stated yet"}
Let $s, t \in T$ be conjugate in $G$. Then there is a $w \in W$ with $t = ws$.
:::

::: proof
Let $t = gsg^{-1}$. The torus $T$ contains $s$, so $T \subseteq Z_G(s)$. For $u \in T$ the element $g^{-1}ug$ commutes with $g^{-1}tg = s$. So $g^{-1}Tg \subseteq Z_G(s)$ too. Let $K$ be the identity component of $Z_G(s)$. It is a compact connected Lie group. Both tori are connected, so both lie in $K$. They are maximal in $G$, so they are maximal in $K$. By @thm:mtor-conjugacy for the group $K$ there is an $h \in K$ with
$$ h(g^{-1}Tg)h^{-1} = T . $$ {#eq:mtor-two-tori}
Put $n = gh^{-1}$. From @eq:mtor-two-tori we get $nTn^{-1} = g(h^{-1}Th)g^{-1} = g(g^{-1}Tg)g^{-1} = T$, so $n \in N(T)$. As $h$ commutes with $s$, we have $nsn^{-1} = gsg^{-1} = t$.
:::

The proof works for a set $M \subseteq T$ in the place of $s$: if $gMg^{-1} \subseteq T$, then some $n \in N(T)$ has $nmn^{-1} = gmg^{-1}$ for all $m \in M$. Here $K$ is the identity component of $Z_G(M)$.

::: corollary cor:mtor-classes (The space of the conjugacy classes) {lean="none: the proof needs the conjugacy of maximal tori, which this library has not stated yet"}
Each conjugacy class of $G$ meets $T$ in one orbit of $W$. The map that takes the orbit $Wt$ to the class of $t$ is a homeomorphism from $T/W$ onto the space of the [[conjugacy-class|conjugacy classes]] of $G$.
:::

::: proof
The first statement is @thm:mtor-conjugacy together with @prop:mtor-conjugate-in-t. So the map is a bijection. Both spaces have the quotient topology. The inclusion of $T$ in $G$ is continuous, so the map is continuous. Let $F \subseteq T$ be closed and invariant under $W$. The union of the classes that meet $F$ is the image of the compact set $G \times F$ under $(g, t) \mapsto gtg^{-1}$. So it is compact, and it is closed in $G$. Hence the map takes closed sets to closed sets, and its inverse is continuous.
:::

So a function on $G$ that is constant on the conjugacy classes is the same as a function on $T$ that $W$ keeps. For $SO(3)$ the space $T/W$ is the segment $0 \le \theta \le \pi$ of the angles. Its left end is the central element $e$. Its right end is the class of the turns by $180^\circ$, which are not central.

::: example ex:mtor-su3-triangle (The triangle of $SU(3)$)
Let $t = \operatorname{diag}(e^{i\theta_1}, e^{i\theta_2}, e^{i\theta_3}) \in SU(3)$. The Weyl group permutes the three entries. We claim that each class has exactly one description by angles with
$$ \theta_1 \ge \theta_2 \ge \theta_3 \ge \theta_1 - 2\pi , \qquad \theta_1 + \theta_2 + \theta_3 = 0 . $$ {#eq:mtor-alcove}
Write all real numbers $\theta$ for which $e^{i\theta}$ is an entry of $t$ into one non-increasing sequence $(\theta_i)_{i \in \mathbb{Z}}$, each as often as the entry occurs. Then $\theta_{i+3} = \theta_i - 2\pi$. The triples that satisfy the inequalities are three consecutive terms of this sequence. If we go one place to the right, $\theta_i$ is replaced by $\theta_i - 2\pi$, so the sum decreases by $2\pi$. The sum is a multiple of $2\pi$, because $\det t = 1$. So exactly one of these triples has the sum $0$.

The conditions @eq:mtor-alcove describe a triangle in the plane $\theta_1 + \theta_2 + \theta_3 = 0$. At a corner two of the three inequalities are equalities. The corners are
$$ (0, 0, 0) , \qquad \big( \tfrac{2\pi}3, \tfrac{2\pi}3, -\tfrac{4\pi}3 \big) , \qquad \big( \tfrac{4\pi}3, -\tfrac{2\pi}3, -\tfrac{2\pi}3 \big) . $$ {#eq:mtor-corners}
With $\omega = e^{2\pi i/3}$ they belong to $I$, $\omega I$ and $\omega^2I$. So for $SU(3)$ the corners are the elements of the center (@fig:mtor-su3). The example of $SO(3)$ shows that this is not a rule for all groups.
:::

::: figure fig:mtor-su3 {fig=g12-mtor-su3 width=0.95}
The space $T/W$ of $SU(3)$ in the plane of the angles with the sum $0$. Up to its boundary, the hexagon has one point for each element of $T$. It consists of six images of the shaded triangle, one for each element of $W$. On the right is the triangle with its three corners. The dot in the middle is the class of $\operatorname{diag}(\omega, 1, \omega^2)$, and on the edges two eigenvalues are equal.
:::

::: check chk:mtor-centralizers
1. Find the centralizer of the torus $S = \{ \operatorname{diag}(z, z, 1) \}$ in $U(3)$.
2. Which point of the triangle of @eq:mtor-alcove is the class of the elements of $SU(3)$ with trace $0$?
3. Are $\operatorname{diag}(i, 1)$ and $\operatorname{diag}(1, i)$ conjugate in $U(2)$? In a group $G = T$ that is a torus, when are two elements conjugate?
:::
