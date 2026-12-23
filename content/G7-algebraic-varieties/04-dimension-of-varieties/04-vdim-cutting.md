---
title: Cutting with a hypersurface
---

## One equation

Cut the sphere $x^2 + y^2 + z^2 = 1$ with a plane, with a surface of degree $2$ and with one of degree $3$. Each time we get curves (@fig:vdim-cut). The degree changes the shape and the number of the curves, but not the dimension.

::: figure fig:vdim-cut {fig=g7-vdim-cut width=0.95}
The sphere $x^2 + y^2 + z^2 = 1$ cut by surfaces of degree $1$, $2$ and $3$: $z = \tfrac{3}{10}$, $z^2 = \tfrac14$ and $4z^3 - 3z = \tfrac12(4x^3 - 3x)$. In a real picture the plane $z = 2$ misses the sphere. Over $\mathbb{C}$ it cuts the curve $x^2 + y^2 = -3$ out of it.
:::

::: theorem thm:vdim-hypersurface (Cutting with a hypersurface) {lean="none: Mathlib has Krull's principal ideal theorem, but not its form for the components of V(f) in an irreducible variety with their dimension r - 1"}
1. Let $X$ be an irreducible quasi-projective variety of dimension $r$ and $f \in \mathcal{O}_X(X)$ with $f \ne 0$. Then each component of $V(f) = \{ p \in X : f(p) = 0 \}$ has dimension $r - 1$. If $X$ is affine, then $V(f)$ is empty only if $f$ is a unit of $k[X]$.
2. Let $X \subseteq \mathbb{P}^n$ be an irreducible projective variety of dimension $r$, and let $F$ be a form of degree at least $1$ that does not vanish on all of $X$. If $r \ge 1$, then $X \cap V(F)$ is not empty and has pure dimension $r - 1$. If $r = 0$, then it is empty.
:::

::: proof
*Part 1.* Let $W$ be a component of $V(f)$, and choose an affine open set $U$ that meets $W$. Then $W \cap U$ is a component of $V(f) \cap U$ by @eq:vdim-open-chains, and it has the same dimension as $W$. Since $U$ is dense in $X$, the function $f$ is not $0$ on $U$ (@lem:mrat-continuous). So let $X = U$ be affine. The component $W$ belongs to a prime ideal $\mathfrak{p}$ of the domain $k[X]$ that is minimal over $(f)$. Here $f$ is neither $0$ nor a unit. By Krull's principal ideal theorem the height of $\mathfrak{p}$ is $1$ (A7, @prop:kpit-principal-prime). Now $\operatorname{ht} \mathfrak{p} + \dim k[X]/\mathfrak{p} = \dim k[X]$ (A7, @prop:nlst-catenary), so $\dim W = r - 1$. The last claim is the Nullstellensatz: if $V(f) = \emptyset$, then $f$ lies in no maximal ideal.

*Part 2, the dimension.* Let $W$ be a component of $X \cap V(F)$ and $x_j$ a coordinate that is not $0$ on all of $W$. On $X \setminus V(x_j)$ the function $F/x_j^{\deg F}$ is regular and not $0$, and its zero set is $(X \cap V(F)) \setminus V(x_j)$. By part 1 we get $\dim W = r - 1$.

*Part 2, not empty.* The cone $C(X) \subseteq \mathbb{A}^{n + 1}$ is irreducible, and its dimension is $r + 1$ (@lem:vdim-cone). The polynomial $F$ is a function on $C(X)$ that vanishes at the origin, but not everywhere. Let $W$ be a component of its zero set that contains the origin. By part 1 its dimension is $r$. If $r \ge 1$, then $W$ has a point other than the origin, and this gives a point of $X \cap V(F)$. If $r = 0$, then $X$ is one point, and $F$ is not $0$ there.
:::

The proof of part 1 needs that all maximal chains of primes in $k[X]$ have the same length. The principal ideal theorem says that $W$ is as *large* as possible below $X$. Only the equal length of the chains turns this into the number $\dim W$.

::: corollary cor:vdim-many-equations (Several equations) {lean="none: Mathlib has the height bound of Krull, but not its form for the components of V(f_1, ..., f_m) in an irreducible variety"}
Let $X$ be irreducible of dimension $r$.

1. If $X$ is quasi-projective and $f_1, \dots, f_m \in \mathcal{O}_X(X)$, then every component of $V(f_1, \dots, f_m) \subseteq X$ has dimension at least $r - m$.
2. If $X \subseteq \mathbb{P}^n$ is projective and $F_1, \dots, F_m$ are forms of degree at least $1$, then every component of $X \cap V(F_1, \dots, F_m)$ has dimension at least $r - m$. If $m \le r$, then this set is not empty.
:::

::: proof
Induction on $m$, with nothing to prove for $m = 0$. Let $W$ be a component of the common zero set of $m$ equations. It lies in a component $W'$ of the zero set of the first $m - 1$ equations, and $\dim W' \ge r - m + 1$. Now $W$ is a component of the zero set of the last equation on $W'$. So $W = W'$, or $\dim W = \dim W' - 1$ by @thm:vdim-hypersurface. This is the bound in both parts. If $X$ is projective and $m \le r$, then there is a $W'$ by induction, and $\dim W' \ge 1$. So the last form has a zero on $W'$.
:::

For $X = \mathbb{P}^n$ this says that $n$ forms of positive degree in $n + 1$ variables always have a common zero other than $0$. For example, two curves $V(F)$ and $V(G)$ in $\mathbb{P}^2$ always meet. It also gives a lower bound for the number of equations: a curve in $\mathbb{P}^3$ or in $\mathbb{A}^3$ needs at least two.

## Two subvarieties

In linear algebra two subspaces of dimensions $r$ and $s$ in $k^n$ meet in dimension at least $r + s - n$. For varieties the same bound holds. A trick replaces the pair $X$, $Y$ by one variety: the intersection $X \cap Y$ is the same as the intersection of $X \times Y$ with the diagonal. @fig:vdim-diagonal shows this for finite sets on a line.

::: figure fig:vdim-diagonal {fig=g7-vdim-diagonal width=0.55}
Two finite subsets of a line, drawn as subsets $X$ and $Y$ of the two axes. The points of $X \times Y$ on the diagonal belong to the points of $X \cap Y$.
:::

::: theorem thm:vdim-intersection (Dimension of an intersection) {lean="none: Mathlib has no reduction to the diagonal for varieties and no dimension of a product, so the dimension of an intersection has no statement there"}
Let $X$ and $Y$ be irreducible closed subsets of $\mathbb{A}^n$, or of $\mathbb{P}^n$, with $\dim X = r$ and $\dim Y = s$.

1. Every component of $X \cap Y$ has dimension at least $r + s - n$.
2. In $\mathbb{P}^n$, if $r + s \ge n$, then $X \cap Y$ is not empty.
:::

::: proof
*Part 1 in $\mathbb{A}^n$.* The map $p \mapsto (p, p)$ is an isomorphism from $X \cap Y$ to the subset of $X \times Y \subseteq \mathbb{A}^{2n}$ with the $n$ equations $x_1 - y_1 = 0, \dots, x_n - y_n = 0$. By @prop:vdim-product the variety $X \times Y$ is irreducible of dimension $r + s$. So the claim is @cor:vdim-many-equations.

*Part 1 in $\mathbb{P}^n$.* A component $W$ of $X \cap Y$ meets some $U_j \cong \mathbb{A}^n$. There $W \cap U_j$ is a component of the intersection of $X \cap U_j$ and $Y \cap U_j$. These two sets are irreducible and closed in $U_j$, of dimensions $r$ and $s$.

*Part 2.* The cones $C(X)$ and $C(Y)$ in $\mathbb{A}^{n + 1}$ are irreducible of dimensions $r + 1$ and $s + 1$, and both contain the origin. By part 1 a component of $C(X) \cap C(Y)$ that contains the origin has dimension at least $(r + 1) + (s + 1) - (n + 1) \ge 1$. So it contains another point, and this gives a point of $X \cap Y$.
:::

::: pitfall pit:vdim-ambient (The space around matters)
Part 2 fails in $\mathbb{A}^n$: think of parallel lines. It also fails if we replace $\mathbb{P}^2$ by the surface $\mathbb{P}^1 \times \mathbb{P}^1$, where the lines $\{ p \} \times \mathbb{P}^1$ and $\{ q \} \times \mathbb{P}^1$ are disjoint for $p \ne q$. So $\mathbb{P}^1 \times \mathbb{P}^1$ is not isomorphic to $\mathbb{P}^2$. Even part 1 can fail in a variety with a bad point (@exr:vdim-two-surfaces).
:::

The bound is not always an equality. The two planes $z = 0$ and $w = 0$ in $\mathbb{P}^3$ meet in a line, as the bound says. If $Y = X$, then the dimension of $X \cap Y$ is $r$, and the bound gives only $2r - n$.

::: check chk:vdim-cutting
1. Let $X = V(xy) \subseteq \mathbb{A}^2$ and $f = x$. What is the dimension of $V(f) \subseteq X$? Which hypothesis of @thm:vdim-hypersurface fails?
2. Let $X$ be irreducible, projective and of dimension $2$, and let $F$ and $G$ be forms of positive degree. Can $X \cap V(F, G)$ be empty? Can it be a curve?
3. Two irreducible surfaces in $\mathbb{P}^4$ have a common point. Can this be their only common point? Can two irreducible surfaces in $\mathbb{P}^3$ have only one?
:::
