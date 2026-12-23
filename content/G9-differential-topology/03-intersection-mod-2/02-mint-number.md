---
title: The number
---

We count the points of a transverse map, and we prove that the parity depends only on the homotopy class of the map. All manifolds in this chapter are smooth. A manifold without the words "with boundary" has no boundary. The empty set is a manifold of each dimension.

## The definition

::: definition def:mint-intersection-number (Intersection number modulo 2) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$ and $N$ be manifolds without boundary, with $X$ compact. Let $Z \subseteq N$ be a submanifold without boundary that is a closed subset of $N$, and let $\dim X + \dim Z = \dim N$. Let $f \colon X \to N$ be continuous. Choose a smooth map $g$ that is homotopic to $f$ and transverse to $Z$. The **intersection number modulo 2** of $f$ and $Z$ is the number $I_2(f, Z) \in \{0, 1\}$ with
$$ I_2(f, Z) \equiv \# g^{-1}(Z) \pmod 2 . $$ {#eq:mint-number}
For a compact submanifold $S \subseteq N$ with $\dim S + \dim Z = \dim N$ and its inclusion $i$, we write $S \cdot Z = I_2(i, Z)$.
:::

*There is such a $g$, and the number is finite.* By @thm:trnv-whitney-approximation $f$ is homotopic to a smooth map, and by @thm:trnv-homotopy this one is homotopic to a transverse map $g$. By @thm:trnv-preimage-boundary the set $g^{-1}(Z)$ is a manifold of dimension $\dim X - \operatorname{codim} Z = 0$, and it is compact. A compact manifold of dimension $0$ is a finite set. That the parity does not depend on $g$ is @thm:mint-homotopy below.

*Counting with $f$ itself.* Let $f$ be smooth near $f^{-1}(Z)$ and transverse to $Z$ there. Then $I_2(f, Z) \equiv \# f^{-1}(Z)$. To see this, choose a closed neighbourhood $A$ of $f^{-1}(Z)$ such that $f$ is smooth near $A$. The compact set $f(X \setminus \operatorname{int} A)$ does not meet the closed set $Z$, so it has a positive distance from $Z$. By @thm:trnv-whitney-approximation $f$ is homotopic to a smooth map that equals $f$ on $A$ and differs from $f$ by less than this distance. It has the same points over $Z$ as $f$. In particular the number is $0$ if $f(X)$ does not meet $Z$.

*Small cases.* If $X$ or $Z$ is empty, the number is $0$. If $\dim X = 0$, then $X$ is a finite set and $Z$ has the dimension of $N$. So $Z$ is open and closed, a union of components of $N$. Every map is transverse to it, and $I_2(f, Z)$ is the parity of the number of points of $X$ in these components. If $\dim Z = 0$, then $Z$ is a closed set of isolated points, and @sec:mint-degree treats the case of one point.

## Homotopic maps

::: theorem thm:mint-homotopy (The number is a homotopy invariant) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$, $N$ and $Z$ be as in @def:mint-intersection-number.

1. If $g_0, g_1 \colon X \to N$ are smooth, homotopic and transverse to $Z$, then $\# g_0^{-1}(Z) \equiv \# g_1^{-1}(Z) \pmod 2$.
2. So $I_2(f, Z)$ is well defined, and homotopic continuous maps have the same number.
:::

::: proof
1. By @cor:trnv-smooth-homotopy there is a smooth map $G \colon X \times \mathbb{R} \to N$ with $G(x, t) = g_0(x)$ for $t \leq 0$ and $G(x, t) = g_1(x)$ for $t \geq 1$. Let $W = X \times [0, 1]$. Since $X$ has no boundary, $W$ has no corners. It is a compact manifold whose boundary consists of the two copies $X \times \{0\}$ and $X \times \{1\}$. On them $G$ is $g_0$ and $g_1$, so $\partial (G|_W) \pitchfork Z$. By @cor:trnv-fixed-boundary there is a smooth $H \colon W \to N$ with $H \pitchfork Z$ and $H = G$ near $\partial W$.

By @thm:trnv-preimage-boundary the set $L = H^{-1}(Z)$ is a compact manifold with boundary. Its dimension is $\dim X + 1 - \operatorname{codim} Z = 1$. Its boundary is $L \cap \partial W$, which consists of $g_0^{-1}(Z) \times \{0\}$ and $g_1^{-1}(Z) \times \{1\}$. By @prop:pou-one-manifolds a compact manifold of dimension $1$ has an even number of boundary points. So $\# g_0^{-1}(Z) + \# g_1^{-1}(Z)$ is even.

2. Two maps $g_0$ and $g_1$ that the definition allows for $f$ are both homotopic to $f$, so they are homotopic. By part 1 they give the same parity. If $f$ and $f'$ are homotopic, then a map $g$ for $f$ is also one for $f'$.
:::

@fig:mint-homotopy shows the curves of the proof. An arc may join two points of the same map. Then the two crossings can cancel in the homotopy.

::: figure fig:mint-homotopy {fig=g9-mint-homotopy width=0.9}
The set $L = H^{-1}(Z)$ in $X \times [0, 1]$ for a circle $X$, drawn as a segment whose ends are glued. The map $g_0$ has five points over $Z$ and $g_1$ has three. Three arcs go from one side to the other, one arc returns to its side, and one component is a circle. The arcs pair the eight end points.
:::

::: pitfall pit:mint-hypotheses (Points can escape)
Both kinds of compactness are needed.

*$X$ is not compact.* Let $X = N = \mathbb{R}$ and $Z = \{0\}$. The maps $x \mapsto x$ and $x \mapsto e^x$ are transverse to $Z$, and they are homotopic by $(1 - t)x + te^x$. The first one has one point over $Z$, and the second one has none. For $0 < t < 1$ the equation $(1 - t)x + te^x = 0$ has one solution, and it runs to $-\infty$ as $t \to 1$.

*$Z$ is not closed.* Let $Z = (0, \infty) \times \{0\}$ in $N = \mathbb{R}^2$, and let $X$ be the circle of radius $1$ around $(c, 0)$. For $c = 0$ it meets $Z$ in $(1, 0)$ only. For $c = -2$ it misses $Z$. For $c$ near $-1$ the crossing runs to the point $(0, 0)$, which is not in $Z$.
:::

::: lemma lem:mint-constant (Maps to a point) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$, $N$ and $Z$ be as in @def:mint-intersection-number, let $\dim X \geq 1$, and let $f$ be homotopic to a constant map. Then $I_2(f, Z) = 0$.
:::

::: proof
Let $f$ be homotopic to the constant map with the value $p$. The codimension of $Z$ is $\dim X \geq 1$, so $Z$ contains no nonempty open set of $N$. Hence each connected neighbourhood of $p$ contains a point $q \notin Z$. A path from $p$ to $q$ is a homotopy from one constant map to the other. The constant map with the value $q$ is transverse to $Z$, and it has no point over $Z$.
:::

## Straight curves on the torus

::: example ex:mint-torus (Six numbers)
Let $Z_{(c,d)}$ be the image in $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ of the line through $\mathbf{0}$ and $(c, d)$, for integers $c$ and $d$ without a common factor larger than $1$. It is a circle, and $s \mapsto s(c, d)$ runs through it once for $0 \leq s < 1$. Let $f \colon S^1 \to T^2$ be a loop of the class $(a, b)$. It is homotopic to $t \mapsto t(a, b)$, by a homotopy of straight segments in the plane.

If $\det \begin{pmatrix} a & c \\ b & d \end{pmatrix} = ad - bc \neq 0$, the straight loop is transverse to $Z_{(c,d)}$. The points over $Z_{(c, d)}$ are the solutions of $t(a, b) - s(c, d) \in \mathbb{Z}^2$ with $s$ and $t$ in $[0, 1)$. Let $A$ be the matrix with the columns $(a, b)$ and $-(c, d)$. The solutions are the elements of $A^{-1}\mathbb{Z}^2/\mathbb{Z}^2$, a group that is isomorphic to $\mathbb{Z}^2 / A\mathbb{Z}^2$. This group has $|\det A|$ elements. If $ad - bc = 0$, a translate of the straight loop misses $Z_{(c, d)}$. So in all cases
$$ I_2(f, Z_{(c, d)}) \equiv ad - bc \pmod 2 . $$ {#eq:mint-torus}
For the four classes $(1, 0)$, $(0, 1)$, $(1, 1)$ and $(2, 1)$ this gives six numbers.

| classes | $\lvert ad - bc \rvert$ | $I_2$ |
| --- | --- | --- |
| $(1, 0)$ and $(0, 1)$ | 1 | 1 |
| $(1, 0)$ and $(1, 1)$ | 1 | 1 |
| $(1, 0)$ and $(2, 1)$ | 1 | 1 |
| $(0, 1)$ and $(1, 1)$ | 1 | 1 |
| $(0, 1)$ and $(2, 1)$ | 2 | 0 |
| $(1, 1)$ and $(2, 1)$ | 1 | 1 |

The number of a pair of classes depends on the classes modulo $2$ only, and $(2, 1) \equiv (0, 1)$. The program of @sec:mint-computing counts the crossings of straight loops and finds the same six numbers. For bent loops it finds the same parities.
:::

In the example the roles of the two curves can be exchanged. This is a general fact, and its proof also gives a number for two maps.

::: proposition prop:mint-symmetry (Two maps) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $X$ and $Y$ be compact and $N$ a manifold, all without boundary, with $\dim X + \dim Y = \dim N$. Let $\Delta \subset N \times N$ be the diagonal. For continuous maps $f \colon X \to N$ and $g \colon Y \to N$ let
$$ I_2(f, g) = I_2(f \times g, \Delta) , \qquad (f \times g)(x, y) = (f(x), g(y)) . $$ {#eq:mint-two-maps}

1. $I_2(f, g) = I_2(g, f)$, and the number depends only on the homotopy classes of $f$ and $g$.
2. If $g$ is the inclusion of a compact submanifold $Z$, then $I_2(f, g) = I_2(f, Z)$. So $S \cdot Z = Z \cdot S$ for compact submanifolds $S$ and $Z$.
:::

::: proof
The dimensions fit, since $\Delta$ has the dimension $\dim N$ and is closed. For part 1 exchange the factors: the map $(p, q) \mapsto (q, p)$ of $N \times N$ sends $\Delta$ to itself. Homotopies of $f$ and $g$ give one of $f \times g$.

For part 2 let $f$ be smooth and transverse to $Z$, by a homotopy. The points $(x, z)$ with $f(x) = z$ correspond to the points $x \in f^{-1}(Z)$. At such a point let $V = T_zN$, $A = df_x(T_xX)$ and $B = T_zZ$. A pair $(u, w) \in V \times V$ is a sum of a pair $(a, b) \in A \times B$ and a pair $(v, v)$ exactly if $u - w = a - b$. So $f \times g$ is transverse to $\Delta$ at $(x, z)$ exactly if $A + B = V$, and this holds. So both numbers count the same points.
:::

::: proposition prop:mint-torus-loops (Two loops on the torus) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $f$ and $g$ be loops on $T^2$ of the classes $(a, b)$ and $(c, d)$, for any integers $a, b, c, d$. Then $I_2(f, g) \equiv ad - bc \pmod 2$.
:::

::: proof
By homotopies let $f(t) = t(a, b)$ and $g(s) = s(c, d)$. If $ad - bc \neq 0$, the pairs $(t, s)$ with $f(t) = g(s)$ form the group of @ex:mint-torus, which has $|ad - bc|$ elements for all such integers. The vectors $(a, b)$ and $(c, d)$ span the plane, so $f \times g$ is transverse to $\Delta$ at each pair, as in the last proof.

If $ad - bc = 0$, both vectors are multiples of one integer vector $\mathbf{e} \neq \mathbf{0}$. Choose $\mathbf{p} \in \mathbb{R}^2$ with $\det(\mathbf{e}, \mathbf{p}) = \frac12$. On $\mathbb{Z}^2 + \mathbb{R}\mathbf{e}$ the function $\det(\mathbf{e}, \cdot)$ has only integer values, so this set does not contain $\mathbf{p}$. Hence the translate $f + \mathbf{p}$, which is homotopic to $f$, does not meet $g$, and the number is $0$.
:::

## Maps that extend

::: theorem thm:mint-boundary (Maps that extend) {lean="none: Mathlib has no transversality of maps to a submanifold"}
Let $W$ be a compact manifold with boundary $X = \partial W$, let $N$ be a manifold without boundary, and let $Z \subseteq N$ be a submanifold without boundary that is a closed subset, with $\dim X + \dim Z = \dim N$. If $f \colon X \to N$ extends to a continuous map $F \colon W \to N$, then $I_2(f, Z) = 0$.
:::

::: proof
By @thm:trnv-whitney-approximation $F$ is homotopic to a smooth map, and by @thm:trnv-homotopy this one is homotopic to a smooth $H \colon W \to N$ with $H \pitchfork Z$ and $\partial H \pitchfork Z$. The restriction $\partial H$ is homotopic to $f$, so $I_2(f, Z) \equiv \# (\partial H)^{-1}(Z)$. By @thm:trnv-preimage-boundary $H^{-1}(Z)$ is a compact manifold of dimension $1$ with the boundary $(\partial H)^{-1}(Z)$. So the number is even by @prop:pou-one-manifolds.
:::

@fig:mint-boundary shows the theorem for a surface $W$ whose boundary has three circles. The number for one circle can be odd. The sum of the three numbers is even.

::: figure fig:mint-boundary {fig=g9-mint-boundary width=0.75}
A disc with two holes, $W$, and the arcs of $H^{-1}(Z)$ in it. The outer circle has three end points, the left hole one and the right hole two. The arcs pair all six.
:::

::: example ex:mint-plane-curves (Curves in the plane)
Let $f \colon S^1 \to \mathbb{R}^2$ be a closed curve, with or without crossings of itself, and let $Z \subset \mathbb{R}^2$ be a closed subset and a submanifold of dimension $1$, for example a circle or a line. The formula $F(r\mathbf{u}) = r f(\mathbf{u})$ extends $f$ to the disc $D^2$, so $I_2(f, Z) = 0$. The segments $r f(\mathbf{u})$ are the triangles of @sec:mint-opening for $\mathbf{o} = \mathbf{0}$. Two closed curves $f$ and $g$ with crossings of themselves have $I_2(f, g) = 0$ as well. For $f$ is homotopic to a constant map whose value is outside the compact set $g(S^1)$. For this map $f \times g$ misses $\Delta$, and part 1 of @prop:mint-symmetry gives the claim. In the same way a closed curve in $\mathbb{R}^3$ meets a closed surface in an even number of points, if they are transverse.
:::

::: check chk:mint-number
1. Compute the number modulo 2 of a loop of the class $(3, 5)$ on the torus with $Z_{(1, 2)}$. How many crossings do the straight loops have?
2. Let $f \colon S^1 \to S^1 \times \mathbb{R}$ be $f(\mathbf{u}) = (\mathbf{u}, 0)$ and let $Z = \{\mathbf{p}\} \times \mathbb{R}$. Find $I_2(f, Z)$. Does $f$ extend to the disc?
3. In the proof of @thm:mint-homotopy, why do we need $H = G$ on $\partial W$, and not only near it in the sense of the distance?
:::
