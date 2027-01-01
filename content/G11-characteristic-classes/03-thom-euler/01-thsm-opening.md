---
title: Zeros of vector fields
---

Each tangent vector field on the sphere $S^2$ has a zero. G5 proves this with the degree (@prop:cell-hairy-ball). G9 counts the zeros with signs: the indices of the zeros of a field on a closed manifold $M$ add up to the Euler characteristic $\chi(M)$ (@thm:oint-poincare-hopf). This chapter moves the count into cohomology. An oriented bundle $E$ of rank $k$ over a base $B$ gets a class $e(E) \in H^k(B; \mathbb{Z})$, the Euler class. The zeros of a generic section of $E$ form a submanifold whose dual class is $e(E)$, and for the tangent bundle the value of $e(TM)$ on $[M]$ is $\chi(M)$.

Here are three examples. Let $\mathbf{e}_3 = (0, 0, 1)$. The *height field* on $S^2$ is
$$ v(x) = \mathbf{e}_3 - x_3 \, x , $$ {#eq:thsm-height}
the part of $\mathbf{e}_3$ that is tangent to the sphere at $x$. It is $0$ only at the poles $N = \mathbf{e}_3$ and $S = -\mathbf{e}_3$. Near $N$ the point $x = (y_1, y_2, \sqrt{1 - |y|^2})$ has $v(x) = (-x_3 y_1, -x_3 y_2, 1 - x_3^2)$, so in the chart $y$ the field is $-y$ plus terms of order $2$. The derivative at the zero is $-I$, with determinant $1$. Near $S$ the field is $y$ plus terms of order $2$, with derivative $I$. So both zeros have the index $1$ by @lem:oint-index-diffeo, and the sum is $2 = \chi(S^2)$.

The second field has one zero only. Let $p \colon S^2 \setminus N \to \mathbb{R}^2$ be the stereographic projection, and let $w$ be the field on $S^2 \setminus N$ that $p$ carries to the constant field $\mathbf{e}_1$. Near $N$ we use the chart $z = p / |p|^2$, with $z = 0$ at $N$. In complex notation $z = 1 / \bar{p}$, and a short computation gives the field $w = -z^2$ in this chart. So $w$ extends by $0$ to a smooth field on $S^2$ with one zero, at $N$. The map $z \mapsto -z^2$ winds twice round $0$ on a small circle, so the index is $2$. Again the sum is $\chi(S^2) = 2$. @fig:thsm-fields shows both fields.

::: figure fig:thsm-fields {fig=g11-thsm-fields width=0.9}
Two tangent fields on $S^2$. (a) The height field $v$ of @eq:thsm-height flows up the meridians from the source $S$ to the sink $N$. Each zero has the index $1$. (b) The field $w$ near its only zero $N$, in the chart $z$. Its flow lines are the images of the horizontal lines of the plane, and they are circles through $N$. The zero has the index $2$.
:::

The third example is on $S^3$. Regard $S^3$ as the unit quaternions, and let $x \mapsto x i$, $x \mapsto x j$ and $x \mapsto x k$ be the right products. For a unit quaternion $x$ and a unit quaternion $q$ with real part $0$, the real part of $x q \bar{x}$ is $0$. So $x q$ is orthogonal to $x$, and the three fields are tangent. In the same way $x i$, $x j$ and $x k$ are orthogonal to each other at each point. So $TS^3$ is trivial, and $e(TS^3) = 0$, as $\chi(S^3) = 0$ requires. Stiefel proved that each closed orientable $3$-manifold is parallelizable. Milnor and Stasheff give a proof with the methods of this book [@milnorstasheff1974, Problem 12-B].

The Euler class comes from a finer class. The pair $(E, E_0)$, where $E_0$ is $E$ without its zero section, has a class $u_E \in H^k(E, E_0; \mathbb{Z})$ that restricts on each fibre to the orientation of that fibre. This is the Thom class. Its product with the classes of $B$ is an isomorphism $H^i(B) \cong H^{i+k}(E, E_0)$, the Thom isomorphism. The Euler class is the pullback of $u_E$ by the zero section.

Section 3.2 describes an orientation by cohomology classes of the fibres. Section 3.3 builds the Thom class, and Section 3.4 defines the Euler class and proves its rules. Section 3.5 derives the Gysin sequence of a sphere bundle. Section 3.6 shows that the Euler class is dual to the zeros of a section, and Section 3.7 does the same with coefficients in $\mathbb{Z}/2$. There the top Stiefel-Whitney class is the Euler class modulo $2$. Section 3.8 shows that the Euler class is the one obstruction to a section without zeros over a complex of dimension at most the rank. Section 3.9 collects computations. If you read on your own, take Sections 3.2 to 3.4 in order, and read the proof of @thm:thsm-thom once for its plan only.

::: check chk:thsm-opening

1. The field $-v$ has the same zeros as the height field $v$. What are their indices?
2. Is there a continuous tangent field on $S^2$ with exactly one zero, of index $1$?
3. Show that $x i$ and $x j$ are orthogonal for each unit quaternion $x$.
:::
