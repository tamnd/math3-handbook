---
title: The flat torus theorem
---

One isometry with an axis gives a line. We show that $n$ commuting isometries give a flat space of dimension $n$ (@fig:catz-torus). In this section $A$ is a group that is isomorphic to $\mathbb{Z}^n$ with $n \geq 1$.

We need only a weak form of the second property in @def:qiso-geometric-action. An action on $X$ is proper if each $x \in X$ has a ball $B = B(x, r)$ with $r > 0$ such that $gB \cap B \neq \emptyset$ for only finitely many $g$. A geometric action is proper in this sense, and so is its restriction to a subgroup.

::: theorem thm:catz-flat-torus (The flat torus theorem)
Let $A \cong \mathbb{Z}^n$ act properly by semisimple isometries on a complete CAT(0) space $X$, and let $M = \bigcap_{a \in A} \operatorname{Min}(a)$.

1. $M$ is not empty and is isometric to $Y \times E^n$ with a complete CAT(0) space $Y$.
2. Each $a \in A$ acts on $M$ by $a(y, w) = (y, w + \tau(a))$, where $\tau \colon A \to \mathbb{R}^n$ is an injective homomorphism.
3. The image $\tau(A)$ is a lattice, that is $\tau(A) = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n$ for a basis $v_1, \dots, v_n$ of $\mathbb{R}^n$. So the quotient of each $\{y\} \times E^n$ by $A$ is an $n$-dimensional torus.
:::

::: figure fig:catz-torus {fig=g17-catz-torus width=1.0}
(a) A part of the tree $T$ of the free group on $a, b$, with the axes of $a$ and of $b$. (b) A part of $T \times \mathbb{R}$. The planes over the two axes meet in the line over the vertex $1$. (c) On the plane over the axis of $a$ the group $\langle a \rangle \times \mathbb{Z}$ acts as the lattice $\mathbb{Z}^2$.
:::

::: proof
Let $a_1, \dots, a_n$ be a basis of $A$. We construct sets $M_0 = X \supseteq M_1 \supseteq \dots \supseteq M_n$, one generator at a time.

*Claim.* The set $M_k = \operatorname{Min}(a_1) \cap \dots \cap \operatorname{Min}(a_k)$ is not empty, closed and convex, and $aM_k = M_k$ for all $a \in A$. There are a complete CAT(0) space $Y_k$, a number $m \leq k$ and an isometry $M_k \cong Y_k \times E^m$ such that each $a \in A$ acts by
$$ a(y, w) = (a'(y), w + \tau(a)) , $$ {#eq:catz-split}
with an isometry $a'$ of $Y_k$ and $\tau(a) \in \mathbb{R}^m$. For $a = a_1, \dots, a_k$ we have $a' = \mathrm{id}$.

For $k = 0$ take $Y_0 = X$ and $m = 0$. Suppose that the claim holds for $k < n$, and let $b = a_{k+1}$. By @lem:catz-invariant $b$ is semisimple on $M_k$, with the same translation length. By @eq:catz-split
$$ d((y, w), b(y, w))^2 = d(y, b'(y))^2 + |\tau(b)|^2 . $$
So $b'$ is a semisimple isometry of $Y_k$, and $M_{k+1} = \operatorname{Min}(b) \cap M_k = \operatorname{Min}(b') \times E^m$. The isometries $a'$ commute with each other, since $A$ is abelian. So they map $\operatorname{Min}(b')$ to itself.

If $b'$ has a fixed point, let $Y_{k+1} = \operatorname{Min}(b')$ and keep $m$. On this set $b'$ is the identity. If $b'$ is hyperbolic, then @cor:catz-min gives $\operatorname{Min}(b') = Y_{k+1} \times \mathbb{R}$. There each $a'$ acts as an isometry of $Y_{k+1}$ and a translation of $\mathbb{R}$, and $b'$ is only a translation of $\mathbb{R}$. So $M_{k+1} = Y_{k+1} \times E^{m+1}$, and @eq:catz-split holds again. In both cases $a_1, \dots, a_k$ still fix each point of $Y_{k+1}$. This proves the claim.

*The lattice.* Now $M_n \cong Y \times E^m$ with $m \leq n$, and $a(y, w) = (y, w + \tau(a))$ for all $a \in A$, with a homomorphism $\tau \colon A \to \mathbb{R}^m$. Take a point $x = (y, 0)$ and a number $r$ for it as in the definition of a proper action. If $|\tau(a)| \leq r$, then $ax \in aB \cap B$. So only finitely many $a \in A$ satisfy $|\tau(a)| \leq r$. In particular the kernel of $\tau$ is finite. As $A$ has no torsion, $\tau$ is injective. A ball of radius $\frac r2$ contains only finitely many vectors of $L = \tau(A)$, since the differences of two of them have a length of at most $r$. So each bounded set contains only finitely many.

Choose linearly independent vectors $v_1, \dots, v_k \in L$ with $k$ as large as possible, and let $L' = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_k$. Each class of $L$ modulo $L'$ contains a vector $\sum t_i v_i$ with $0 \leq t_i < 1$, so $L/L'$ is finite. Hence $L \cong \mathbb{Z}^n$ and $L' \cong \mathbb{Z}^k$ have the same rank (@thm:fab-structure), and $n = k \leq m \leq n$. So $m = n$, and $L$ spans $\mathbb{R}^n$. A basis of the group $L$ is then a basis of $\mathbb{R}^n$.

*The set $M$.* We have $M \subseteq M_n$. Conversely each $a \neq 1$ moves the points of $M_n$ along lines by $|\tau(a)| > 0$. By part 2 of @prop:catz-axis $M_n \subseteq \operatorname{Min}(a)$. So $M_n = M$.
:::

This is the **flat torus theorem**. Gromoll and Wolf, and independently Lawson and Yau, proved it for manifolds with $K \leq 0$. Two of the assumptions are needed for these reasons:

- *Semisimple.* $\mathbb{Z}$ acts properly on $\mathbb{H}^2$ by $z \mapsto z + n$, but it keeps no line.
- *Proper.* $\mathbb{Z}^2$ acts on $E^1$ by $x \mapsto x + k + l\sqrt2$. Each element is semisimple, but $E^1$ contains no plane.

The proof uses the completeness of $X$ for the projections to the sets $M_k$.

::: corollary cor:catz-flat-planes (Flat spaces in a geometric action)
Let a group $G$ act geometrically on a CAT(0) space $X$. If $G$ has a subgroup $A \cong \mathbb{Z}^n$, then $X$ contains a subset isometric to $E^n$ on which $A$ acts with a compact quotient.
:::

::: proof
The space $X$ is complete by @lem:catz-proper, each $a \in A$ is semisimple by @prop:catz-geometric, and the action of $A$ is proper. Apply @thm:catz-flat-torus.
:::

::: example ex:catz-screw (A screw motion)
Let $G \cong \mathbb{Z}^2 \rtimes \mathbb{Z}$ be the group of motions of $E^3$ generated by the translations $a$ and $b$ by $1$ along the $x$-axis and the $y$-axis and by $t(x, y, z) = (-y, x, z + 1)$. It acts geometrically, but not as a lattice: $\operatorname{Min}(t)$ is only the $z$-axis. The power $t^4$ is a translation, and the subgroup $\langle a, b, t^4 \rangle \cong \mathbb{Z}^3$ of index $4$ acts on $E^3$ as a lattice.
:::

::: example ex:catz-tree-line (Free group times $\mathbb{Z}$)
Let $F$ be free on $a, b$ and $T$ the tree of its Cayley graph. $F \times \mathbb{Z}$ acts geometrically on $T \times \mathbb{R}$. For $w \in F$ with $w \neq 1$ the group $\langle w \rangle \times \mathbb{Z}$ keeps the plane $c_w \times \mathbb{R}$, where $c_w$ is the axis of $w$. The quotient is a torus made of a rectangle with the sides $\ell(w)$ and $1$. The planes for $a$ and $b$ meet in one line (@fig:catz-torus).
:::

::: check chk:catz-torus
1. Where does the proof use that $A$ has no torsion?
2. Why does $\pi_1(M_g)$ with $g \geq 2$ have no subgroup isomorphic to $\mathbb{Z}^2$?
3. Let $\mathbb{Z}^n$ act properly by semisimple isometries on $E^m$. What do you know about $n$ and $m$?
:::
