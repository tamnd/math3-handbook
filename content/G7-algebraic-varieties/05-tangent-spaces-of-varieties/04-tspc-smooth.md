---
title: Smooth points
---

## The definition

By @eq:tspc-dim-bound the tangent space at $p$ has at least the dimension of $X$ at $p$. The good points are those with equality.

::: definition def:tspc-smooth (Smooth point)
Let $X$ be a quasi-projective variety. A point $p \in X$ is a **smooth point of a variety** $X$ if $\dim T_pX = \dim_p X$. Otherwise $p$ is *singular*. The set of the singular points is the **singular locus** $\operatorname{Sing} X$. If it is empty, $X$ is a **smooth variety**.
:::

::: lean def:tspc-smooth
:::

Here $\dim_p X$ is the largest dimension of a component through $p$. For a plane together with a line that does not meet it, the points of the line are smooth, since $\dim_p X = 1$ there.

By @thm:tspc-cotangent, $p$ is smooth exactly when $\operatorname{edim} \mathcal{O}_{X,p} = \dim \mathcal{O}_{X,p}$. This says that $\mathcal{O}_{X,p}$ is a [[regular-local-ring|regular local ring]] (A7, @def:rlr-regular-local). For $X \subseteq \mathbb{A}^n$ and generators $f_1, \dots, f_m$ of $I(X)$, @eq:tspc-kernel gives the Jacobian criterion again:
$$ p \text{ is smooth} \iff \operatorname{rank} J(p) = n - \dim_p X . $$ {#eq:tspc-smooth-rank}

The rank is never larger than $n - \dim_p X$. So for smoothness it is enough to find $n - \dim_p X$ polynomials in $I(X)$ with independent linear parts at $p$. These need not generate $I(X)$.

::: example ex:tspc-threefold (One singular point)
Let $X = V(f) \subseteq \mathbb{A}^4$ with $f = xy - z^2 - w^3$. As a polynomial in $x$, $f$ has degree $1$, and its coefficients $y$ and $-z^2 - w^3$ have no common factor. So $f$ is irreducible, $I(X) = (f)$, and $\dim X = 3$. The partial derivatives are
$$ \frac{\partial f}{\partial x} = y , \quad \frac{\partial f}{\partial y} = x , \quad \frac{\partial f}{\partial z} = -2z , \quad \frac{\partial f}{\partial w} = -3w^2 . $$
A singular point has $x = y = 0$. If $\operatorname{char} k \ne 2, 3$, we also get $z = w = 0$. In characteristic $2$ the third derivative is $0$. We get $w = 0$, and the equation $f = 0$ then gives $z^2 = 0$. In characteristic $3$ the fourth derivative is $0$. We get $z = 0$, and $f = 0$ gives $w^3 = 0$. So in every characteristic the origin is the only singular point.
:::

The last two cases show a rule: a singular point must satisfy the equation too, not only the derivatives.

Surfaces can have curves of singular points (@fig:tspc-singular).

::: figure fig:tspc-singular {fig=g7-tspc-singular width=0.95}
Three surfaces and their singular loci: the vertex of the cone $xz = y^2$, the common line of the planes $xy = 0$, and the line $x = y = 0$ of the umbrella $x^2 = y^2z$. In a real picture the part $z < 0$ of the last line is a thin handle outside the sheets.
:::

At a point where two components cross, there are too many directions. This is a theorem (@fig:tspc-singular, middle).

::: proposition prop:tspc-one-component (One component) {lean="none: Mathlib has no regular local rings of varieties at points and no components through a point, so this statement is not there"}
A smooth point of $X$ lies on only one component of $X$.
:::

::: proof
If $p$ is smooth, $\mathcal{O}_{X,p}$ is a regular local ring, so it is an integral domain (A7, @thm:rlr-domain). Then it has only one minimal prime ideal, namely $0$. The minimal primes of $\mathcal{O}_{X,p}$ belong to the components of $X$ through $p$.
:::

The converse fails. The cusp $y^2 = x^3$ is irreducible, and its origin is singular.

## Most points are smooth

::: theorem thm:tspc-smooth-dense (Smooth points are dense) {lean="none: Mathlib has no Jacobian criterion over a variety, so the openness and density of the smooth points have no statement there"}
Let $X$ be a nonempty quasi-projective variety. The set of the smooth points of $X$ is open and dense in $X$. In particular $\operatorname{Sing} X$ is a closed set.
:::

::: proof
*Irreducible $X$: closed.* Let $r = \dim X$. Then $\dim_p X = r$ for every $p$. Cover $X$ by finitely many affine open sets. In each of them, embedded in some $\mathbb{A}^n$, a point is singular exactly when $\operatorname{rank} J(p) \le n - r - 1$. This is given by the minors of $J$ of size $n - r$, so it is a closed condition.

*Irreducible $X$: not all points.* By @thm:vdim-hypersurface-model $X$ is birational to an irreducible hypersurface $Y = V(G) \subseteq \mathbb{A}^{r + 1}$. So nonempty open sets $U \subseteq X$ and $U' \subseteq Y$ are isomorphic (@cor:mrat-birational). Smoothness depends only on the local ring, and nonempty open subsets of $Y$ meet each other. So it is enough to find one smooth point on $Y$, since the smooth points of $Y$ form an open set.

Suppose that all points of $Y$ are singular. Then every $\partial G/\partial x_i$ vanishes on $Y$, so it is a multiple of $G$. Its degree is smaller than that of $G$, so $\partial G/\partial x_i = 0$ for all $i$. In characteristic $0$ this makes $G$ constant. In characteristic $p$ it means that only $p$-th powers of the variables occur in $G$. The coefficients are $p$-th powers too, since $k$ is algebraically closed. So $G$ is the $p$-th power of a polynomial. Both contradict that $G$ is irreducible.

*General $X$.* Let $X_1, \dots, X_l$ be the components. If $p$ lies on only one of them, say on $X_i$, then $X$ and $X_i$ agree near $p$, so $p$ is smooth on $X$ exactly when it is smooth on $X_i$. If $p$ lies on two components, it is singular by @prop:tspc-one-component. Hence
$$ \operatorname{Sing} X = \bigcup_i \operatorname{Sing} X_i \ \cup \ \bigcup_{i < j} (X_i \cap X_j) . $$ {#eq:tspc-sing-union}
This is a finite union of closed sets, and it contains no $X_i$: the closed sets $\operatorname{Sing} X_i$ and $X_i \cap X_j$ with $j \ne i$ are proper subsets of the irreducible set $X_i$. So the smooth points of $X$ meet every $X_i$ in a nonempty open set of $X_i$, which is dense in $X_i$.
:::

Sometimes one smooth point is enough for all points. In a group given by polynomials, multiplication moves each point to each other point, so all points are smooth (@exr:tspc-group). So $\mathrm{SL}_n(k)$ is a smooth variety of dimension $n^2 - 1$.

::: pitfall pit:tspc-real-picture (A smooth picture is not a proof)
Over $\mathbb{R}$ the curve $y^3 = x^4$ is the graph of $y = x^{4/3}$, a function with a continuous derivative. The picture shows no corner at the origin. But the partial derivatives of $y^3 - x^4$ vanish there, so the origin is singular. Over $\mathbb{C}$ three small values of $y$ belong to each small $x \ne 0$. The real picture shows one of them.
:::

::: check chk:tspc-smooth
1. Find the singular points of $y^2 = x^3 + x$ in $\mathbb{A}^2$ in every characteristic.
2. Let $X \subseteq \mathbb{A}^4$ be the union of the planes $x = y = 0$ and $z = w = 0$. Find $\operatorname{Sing} X$ and the dimension of the tangent space there.
3. Let $X$ and $Y$ be nonempty varieties. Show that $(p, q)$ is a smooth point of $X \times Y$ exactly when $p$ and $q$ are smooth points.
:::
