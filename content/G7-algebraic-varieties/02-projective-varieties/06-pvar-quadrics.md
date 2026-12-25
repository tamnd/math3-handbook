---
title: Changes of coordinates and quadrics
---

## The projective linear group

An invertible matrix $A$ of size $n + 1$ carries lines through $0$ to lines through $0$. So it gives a bijection $[a] \mapsto [Aa]$ of $\mathbb{P}^n$, which we call a *projective map* or a *change of coordinates*.

::: lemma lem:pvar-pgl (Equal projective maps) {lean="none: Mathlib has the projective linear group as a quotient of GL by the scalars, but not the action of a matrix on Projectivization with this criterion"}
Two invertible matrices $A$ and $B$ give the same projective map of $\mathbb{P}^n$ exactly when $B = \lambda A$ for some $\lambda \ne 0$ in $k$.
:::

::: proof
If $B = \lambda A$, then $[Ba] = [Aa]$ for all $a$. Conversely let the maps be equal. Then $M = A^{-1}B$ fixes every point, so every nonzero vector is an eigenvector of $M$. For independent $u$ and $v$ let $Mu = \lambda u$, $Mv = \mu v$ and $M(u + v) = \nu(u + v)$. Comparing coefficients gives $\lambda = \nu = \mu$. So all eigenvalues are equal, $M = \lambda I$ and $B = \lambda A$.
:::

So the group of the projective maps is $\mathrm{PGL}_{n + 1}(k)$, the group $\mathrm{GL}_{n + 1}(k)$ modulo the nonzero multiples of the identity. A projective map $T : [a] \mapsto [Aa]$ carries the zero set of a form $F(x)$ to the zero set of $F(A^{-1}x)$, which is a form of the same degree. So $T$ is a homeomorphism, and it carries linear subspaces to linear subspaces of the same dimension. Two varieties are *projectively equivalent* if a projective map carries one to the other. A projective map can move any hyperplane to any other one, so the hyperplane at infinity plays no special part here.

::: example ex:pvar-swap (From the parabola to the hyperbola)
The projective map $[x : y : z] \mapsto [y : z : x]$ carries the curve $x^2 = yz$ to the curve $z^2 = xy$. In the piece $z = 1$ the first curve is the parabola $y = x^2$ and the second is the hyperbola $xy = 1$. In affine coordinates the map is $(x, y) \mapsto (y/x, \, 1/x)$. The line $x = 0$ goes to infinity.
:::

## Quadrics by rank

Let $\operatorname{char} k \ne 2$. A form $Q$ of degree $2$ in $x_0, \dots, x_n$ is $Q(x) = x^{\mathsf T}Mx$ for exactly one symmetric matrix $M$: the entry $m_{ii}$ is the coefficient of $x_i^2$, and $m_{ij}$ is half the coefficient of $x_ix_j$ (A2, @thm:form-polarization). The *rank* of $Q$ is the rank of $M$. A change of coordinates replaces $M$ by a [[congruent-matrices|congruent matrix]] $P^{\mathsf T}MP$, so it does not change the rank.

::: theorem thm:pvar-quadrics (Quadrics by rank) {lean="none: Mathlib has the diagonalization of quadratic forms, but not the normal form x_0^2 + ... + x_(r-1)^2 over an algebraically closed field with the classes of quadrics in P^n"}
Let $k$ be algebraically closed with $\operatorname{char} k \ne 2$. Let $n \ge 1$, and let $Q$ be a nonzero form of degree $2$ on $\mathbb{P}^n$, of rank $r$.

1. There is an invertible matrix $P$ with $Q(Px) = x_0^2 + x_1^2 + \dots + x_{r - 1}^2$.
2. Two quadrics $V(Q)$ and $V(Q')$ are projectively equivalent if and only if $Q$ and $Q'$ have the same rank. So there are $n + 1$ classes of quadrics in $\mathbb{P}^n$, for $r = 1, \dots, n + 1$.
3. $Q$ is a product of two linear forms if and only if $r \le 2$.
:::

::: proof
1. The matrix $M$ is congruent to a diagonal matrix $\operatorname{diag}(d_0, \dots, d_n)$ (A2, @thm:form-orthogonal-basis). Congruence keeps the rank, so exactly $r$ of the $d_i$ are not $0$, and after a permutation of the coordinates these are $d_0, \dots, d_{r - 1}$. The field contains $c_i$ with $c_i^2 = d_i$. Replace $x_i$ by $x_i/c_i$ for $i < r$.
2. If the ranks agree, part 1 gives a projective map from each quadric to the quadric $x_0^2 + \dots + x_{r - 1}^2 = 0$, so they are equivalent. Conversely let a projective map carry $V(Q)$ to $V(Q')$. Change coordinates in $Q'$, which keeps its rank, and assume $V(Q) = V(Q')$. By @thm:pvar-nullstellensatz, $\operatorname{rad}(Q) = \operatorname{rad}(Q')$, because $V(Q) \ne \emptyset$ by @prop:pvar-line-hypersurface. If $Q$ has no repeated factor, then $\operatorname{rad}(Q) = (Q)$, so $Q$ divides $Q'$. Both have degree $2$, so $Q' = cQ$ and the ranks agree. The same holds if $Q'$ has no repeated factor. If both have one, then each is a constant times the square of a linear form, and both have rank $1$.
3. If $r \le 2$, then by part 1 we may take $Q = x_0^2$ or $Q = x_0^2 + x_1^2 = (x_0 + ix_1)(x_0 - ix_1)$ with $i^2 = -1$. Conversely let $Q = \ell m$ with linear forms $\ell$ and $m$. Choose coordinates in which $\ell$ is $y_0$ and $m$ is $cy_0$ or $y_1$. The matrix of $Q$ in these coordinates is $0$ outside the upper left block of size $2$, so $r \le 2$.
:::

The kernel of $M$ has a geometric meaning. In the coordinates of part 1 it is the space $x_0 = \dots = x_{r - 1} = 0$, and the linear subspace $\mathbb{P}(\ker M)$ of dimension $n - r$ is the *vertex* of the quadric. For $n \ge 2$ a quadric of rank $r \le n$ is a cone: it is the union of the lines that join its points to a point $v$ of the vertex. Indeed $Q(sa + tv) = s^2Q(a)$ when $Mv = 0$. @fig:pvar-ranks shows the four cases in $\mathbb{P}^3$.

::: figure fig:pvar-ranks {fig=g7-pvar-ranks width=0.98}
The quadrics in $\mathbb{P}^3$ by rank, in one affine piece. (a) Rank $4$, the surface $x^2 + y^2 - z^2 = 1$ with two families of lines. (b) Rank $3$, a cone with a vertex. (c) Rank $2$, two planes. (d) Rank $1$, one plane counted twice. The pictures show real points only.
:::

Over $\mathbb{R}$ there are more classes: $x_0^2 + x_1^2 - x_2^2$ and $x_0^2 + x_1^2 + x_2^2$ have the same rank, and only the first has a real zero. For conics over $k$ there are three classes: a conic of rank $3$, a pair of lines, and a double line.

::: example ex:pvar-rank-example (Finding the rank)
Let $Q = x^2 + 2xy + 4yz - 4z^2$. Complete the square: $Q = (x + y)^2 - y^2 + 4yz - 4z^2 = (x + y)^2 - (y - 2z)^2$. So the rank is $2$, and $Q = (x + 2y - 2z)(x + 2z)$. The conic is a pair of lines, which meet in the vertex $[-2 : 2 : 1]$.
:::

## The conic of rank 3

By @thm:pvar-quadrics all conics of rank $3$ are projectively equivalent when $\operatorname{char} k \ne 2$. This answers the question of Section 1. The closures of an ellipse, a parabola and a hyperbola over $\mathbb{C}$ are one curve, seen in three pieces. A good equation for it is $xz = y^2$, because it comes with a list of all its points.

::: proposition prop:pvar-conic-line (The conic as a line) {lean="none: the bijection from P^1 to the conic xz = y^2 is a computation with representatives in Projectivization that Mathlib does not give as a short proof"}
The map $[s : t] \mapsto [s^2 : st : t^2]$ is a bijection from $\mathbb{P}^1$ to the conic $V(xz - y^2)$ in $\mathbb{P}^2$. This holds over every field.
:::

::: proof
The map is well defined: if we multiply $s$ and $t$ by $\lambda$, the three coordinates get the factor $\lambda^2$, and they are not all $0$. The image lies on the conic. Let $[a : b : c]$ satisfy $ac = b^2$. If $a \ne 0$, then we may take $a = 1$, so $c = b^2$ and the point is the image of $[1 : b]$. It is the image of no other point, since $s \ne 0$ and $t/s = b$ are determined. If $a = 0$, then $b = 0$, and the point is $[0 : 0 : 1]$, the image of $[0 : 1]$ only.
:::

With $s = 1$ this is the map $t \mapsto [1 : t : t^2]$ from $\mathbb{A}^1$ to the conic. It misses one point of the conic, the image of $t = \infty$. Chapter 3 shows that the conic and $\mathbb{P}^1$ are isomorphic varieties.

::: pitfall pit:pvar-char-two (Characteristic 2)
In characteristic $2$ a form of degree $2$ is in general not given by a symmetric matrix, because we cannot take half of a coefficient. A diagonal form $\sum_i d_ix_i^2$ is there the square of the linear form $\sum_i c_ix_i$ with $c_i^2 = d_i$. So $x^2 + yz$, which is not a square, has no diagonal form. @exr:pvar-char-two shows a property of this conic that no conic of rank $3$ has in another characteristic.
:::

::: check chk:pvar-quadrics
1. What is the rank of $x_0x_1 + x_2x_3$, and what is the rank of $x_0x_1$?
2. Which matrices give the identity map of $\mathbb{P}^n$?
3. A quadric in $\mathbb{P}^3$ of rank $3$: what is its vertex?
:::
