---
title: Simplicity
---

A normal subgroup $N$ of $G$ cuts $G$ into the smaller groups $N$ and $G/N$. Groups with no such cut are the building blocks of all finite groups, in a sense that Chapter 9 makes precise. This section proves that $A_n$ is one of them for $n \geq 5$.

::: definition def:alt-simple-group (Simple group)
A group $G \neq \{e\}$ is **simple** if its only normal subgroups are $\{e\}$ and $G$.
:::

::: lean def:alt-simple-group
:::

A group of prime order is simple, since by Lagrange's theorem its only subgroups are $\{e\}$ and the whole group. Conversely, in an abelian group every subgroup is normal. So an abelian simple group has no subgroups except $\{e\}$ and itself, and it is cyclic of prime order. The groups $A_2 = \{e\}$, $A_3$ and $A_4$ are not counterexamples to the theorem below: $A_2$ is trivial, $A_3$ is cyclic of order 3 and simple, and $A_4$ has the normal subgroup $V$ of order 4 (@ex:alt-classes-a4).

## The group $A_5$

A normal subgroup is a union of conjugacy classes: if $x \in N$, then $gxg^{-1} \in N$ for all $g$. This gives a quick proof for $A_5$.

::: theorem thm:alt-a5-simple ($A_5$ is simple)
The alternating group $A_5$ of order 60 is simple.
:::

::: proof
Let $N$ be a normal subgroup of $A_5$. It is a union of classes of $A_5$, and it contains the class $\{e\}$. By @eq:alt-a5-classes, $|N|$ is 1 plus a sum of some of the numbers $15$, $20$, $12$, $12$. The possible sums are
$$ 1,\ 13,\ 16,\ 21,\ 25,\ 28,\ 33,\ 36,\ 40,\ 45,\ 48,\ 60 . $$
By Lagrange's theorem $|N|$ divides 60. The divisors of 60 are $1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60$. The two lists have only $1$ and $60$ in common (@fig:alt-a5-class-sums). So $N = \{e\}$ or $N = A_5$.
:::

::: lean thm:alt-a5-simple
:::

::: figure fig:alt-a5-class-sums {fig=a3-alt-a5-class-sums width=1.0}
The order of a normal subgroup of $A_5$. Above the line: the divisors of 60. Below the line: the sums of $1$ and some of the class sizes $15, 20, 12, 12$. Only $1$ and $60$ are in both rows.
:::

The rotation group $I$ of the regular icosahedron is simple by the same count. The icosahedron has 12 vertices, 30 edges and 20 faces, and $I$ moves any vertex to any vertex. The stabilizer of a vertex is the group of 5 turns about the axis through it, so $|I| = 12 \cdot 5 = 60$ by @thm:act-orbit-stabilizer. @fig:alt-icosahedron-classes sorts the 59 rotations other than the identity by their axes. There are 6 axes through opposite vertices, 10 through the centres of opposite faces and 15 through the midpoints of opposite edges.

::: figure fig:alt-icosahedron-classes {fig=a3-alt-icosahedron-classes width=1.0}
The rotations of the icosahedron. Left: one axis of each kind, through two opposite vertices (order 5), through the centres of two opposite faces (order 3) and through the midpoints of two opposite edges (order 2). Right: the 60 rotations by kind, $1 + 15 + 20 + 12 + 12 = 60$.
:::

If $r$ is the rotation by the angle $\theta$ about an axis, and $g \in I$, then $grg^{-1}$ is the rotation by $\theta$ about the axis $g$ applied to it, with the orientations carried along. As a matrix, $grg^{-1}$ is similar to $r$, so it has the same trace $1 + 2\cos\theta$. So the classes of $I$ are as follows.

1. The identity.
2. The 15 half turns about the edge axes. $I$ moves any edge to any edge, so they are conjugate.
3. The 20 turns by a third of a turn about the face axes. The turn by $2\pi/3$ about one direction of an axis is the turn by $-2\pi/3$ about the other direction. $I$ moves any face to any face, so these 20 turns are conjugate.
4. The 12 turns by $\pm 2\pi/5$ about the vertex axes, conjugate by the same argument with vertices.
5. The 12 turns by $\pm 4\pi/5$. Their trace $1 + 2\cos(4\pi/5)$ differs from the trace $1 + 2\cos(2\pi/5)$ of the class before, so the two classes are different.

The sizes are $1, 15, 20, 12, 12$, the sizes of @eq:alt-a5-classes, and the proof of @thm:alt-a5-simple applies word for word. In fact $I \cong A_5$ (@exr:alt-icosahedron-a5).

## The groups $A_n$ for $n \geq 5$

For larger $n$ the class sizes are less helpful, and we argue with 3-cycles instead. The first step is to show that all 3-cycles are conjugate in $A_n$.

::: lemma lem:alt-three-cycles-conjugate (Three-cycles are conjugate)
Let $n \geq 5$. Any two 3-cycles are conjugate in $A_n$.
:::

::: proof
Let $\tau$ and $\rho$ be 3-cycles. By @thm:alt-conjugacy there is $\sigma \in S_n$ with $\sigma\tau\sigma^{-1} = \rho$. If $\sigma$ is even, we are done. If $\sigma$ is odd, choose two points $d, e$ outside the support of $\tau$; this is possible because $n \geq 5$. The transposition $(d\ e)$ commutes with $\tau$, so $\sigma' = \sigma(d\ e)$ is even and $\sigma'\tau\sigma'^{-1} = \sigma\tau\sigma^{-1} = \rho$.
:::

::: lean lem:alt-three-cycles-conjugate
:::

::: theorem thm:alt-an-simple ($A_n$ is simple)
For $n \geq 5$, the alternating group $A_n$ is simple.
:::

::: proof
Let $N \neq \{e\}$ be a normal subgroup of $A_n$. We show that $N$ contains a 3-cycle. Then $N$ contains all 3-cycles by @lem:alt-three-cycles-conjugate, and $N = A_n$ by @prop:alt-three-cycles-generate.

We use one tool. If $\sigma \in N$ and $\rho \in A_n$, then $\rho\sigma\rho^{-1} \in N$, so the commutator $\rho\sigma\rho^{-1}\sigma^{-1}$ is in $N$. Choose $\sigma \neq e$ in $N$, and number the points so that the cycles of $\sigma$ start with $1, 2, 3, \dots$, longest cycle first. Each case below follows the points from right to left.

1. *A cycle of length at least 4.* Then $\sigma = (1\ 2\ 3\ 4\ \dots)\cdots$. With $\rho = (1\ 2\ 3)$, the commutator is $\rho\sigma\rho^{-1}\sigma^{-1} = (1\ 2\ 4)$, a 3-cycle.
2. *At least two cycles of length 3, and none longer.* Then $\sigma = (1\ 2\ 3)(4\ 5\ 6)\cdots$. With $\rho = (1\ 2\ 4)$, the commutator is the 5-cycle $(1\ 2\ 5\ 3\ 4)$. It lies in $N$, and case 1 applied to it gives a 3-cycle.
3. *One cycle of length 3, and the others of length at most 2.* Then $\sigma = (1\ 2\ 3)\tau$, where $\tau$ is a product of disjoint transpositions that commutes with $(1\ 2\ 3)$. As $\tau^2 = e$, we get $\sigma^2 = (1\ 2\ 3)^2 = (1\ 3\ 2)$, a 3-cycle.
4. *Only cycles of length 2.* As $\sigma$ is even, it has at least two of them: $\sigma = (1\ 2)(3\ 4)\cdots$. With $\rho = (1\ 2\ 3)$, the commutator is $\xi = (1\ 3)(2\ 4)$. With $\eta = (1\ 3\ 5)$, which needs $n \geq 5$, the commutator $\eta\xi\eta^{-1}\xi^{-1}$ is $(1\ 5\ 3)$.

In all cases $N$ contains a 3-cycle.
:::

::: lean thm:alt-an-simple
:::

The cases 1 and 4 are short computations. In case 1, write $\sigma = (1\ 2\ 3\ 4\ a_5 \dots a_k)\tau$, where the other cycles $\tau$ do not meet the points $1, 2, 3, 4$. Then $\rho\sigma\rho^{-1} = (2\ 3\ 1\ 4\ a_5 \dots a_k)\tau$ by @eq:alt-relabel, and the product with $\sigma^{-1}$ fixes every point except $1, 2, 4$. @exr:alt-compute asks you to check all four cases by a program.

The theorem also gives the normal subgroups of $S_n$.

::: corollary cor:alt-normal-sn (Normal subgroups of $S_n$)
For $n \geq 5$, the only normal subgroups of $S_n$ are $\{e\}$, $A_n$ and $S_n$.
:::

::: proof
Let $N$ be normal in $S_n$. Then $N \cap A_n$ is normal in $A_n$, so it is $\{e\}$ or $A_n$. If $N \cap A_n = A_n$, then $A_n \subseteq N$, and as $A_n$ has index 2, $N = A_n$ or $N = S_n$.

If $N \cap A_n = \{e\}$, the sign is one to one on $N$, so $|N| \leq 2$. Suppose $N = \{e, t\}$. Then the class of $t$ is $\{t\}$, so $t$ is in the center of $S_n$. But the center of $S_n$ is trivial for $n \geq 3$. If $\sigma \neq e$, choose $a$ with $b = \sigma(a) \neq a$, and a third point $c \neq a, b$. Then $(b\ c)\sigma(b\ c)^{-1}$ sends $a$ to $c$, by @eq:alt-relabel, so it is not $\sigma$. So $N = \{e\}$.
:::

::: lean cor:alt-normal-sn
:::

::: check chk:alt-simplicity
1. Why is a normal subgroup of $A_5$ of order 20 impossible?
2. Let $N$ be normal in $A_6$ and contain $(1\ 2)(3\ 4)$. Which 3-cycle does case 4 of the proof produce?
3. Is $S_4$ a counterexample to @cor:alt-normal-sn? Name a normal subgroup of $S_4$ other than $\{e\}$, $A_4$ and $S_4$.
:::
