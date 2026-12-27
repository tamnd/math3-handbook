---
title: Finite maps
---

Let $F : X \to Y$ be a holomorphic map of complex spaces and $\mathcal{F}$ a sheaf of $\mathcal{O}_X$-modules. The [[direct-image-sheaf|direct image]] $F_\ast\mathcal{F}$ has the sections $\mathcal{F}(F^{-1}(V))$ over $V \subseteq Y$ (@def:shv-images). It is a sheaf of $\mathcal{O}_Y$-modules: a function $g$ on $V$ acts by $F^{\#}(g)$. For $X = \mathbb{C}$ and $Y$ a point, $F_\ast\mathcal{O}_X$ is the vector space $\mathcal{O}(\mathbb{C})$ of infinite dimension, so it is not coherent. For finite maps this cannot happen.

As in @def:aset-finite a holomorphic map of complex spaces is *finite* if it is [[proper-map|proper]] and has finite fibers.

::: theorem thm:ochr-finite (Finite maps) {lean="none: rests on lem:ochr-projection"}
Let $F : X \to Y$ be a finite holomorphic map of complex spaces.

1. For each sheaf $\mathcal{F}$ of $\mathcal{O}_X$-modules and each $y \in Y$ the germs give an isomorphism
$$ (F_\ast\mathcal{F})_y \cong \prod_{x \in F^{-1}(y)} \mathcal{F}_x . $$ {#eq:ochr-finite-stalk}
So $F_\ast$ takes exact sequences to exact sequences.
2. If $\mathcal{F}$ is a coherent sheaf on $X$, then $F_\ast\mathcal{F}$ is a coherent sheaf on $Y$.
:::

The main case is a projection along one variable, where $\mathcal{F}$ lives on the zeros of a polynomial. We prove part 1 first, then this case, and then we reduce part 2 to it.

::: proof
*Part 1.* Let $F^{-1}(y) = \{x_1, \dots, x_s\}$, and let $U_1, \dots, U_s$ be disjoint open neighborhoods of these points. Let $K$ be a compact neighborhood of $y$. Then $F^{-1}(K)$ is compact, and so is $L = F^{-1}(K) \setminus \bigcup_i U_i$. The compact set $F(L)$ does not contain $y$. So there is an open neighborhood $V$ of $y$ with

$$ F^{-1}(V) \subseteq U_1 \cup \dots \cup U_s . $$ {#eq:ochr-tube}

Hence for small $V$ a section of $\mathcal{F}$ over $F^{-1}(V)$ is a tuple of sections over the disjoint sets $F^{-1}(V) \cap U_i$. By @eq:ochr-tube these sets form a basis of the neighborhoods of $x_i$ if $V$ and $U_i$ vary. So the germs at $y$ are the tuples of germs at the $x_i$. A sequence of sheaves is exact if it is exact on the stalks, and a product of exact sequences is exact.
:::

For part 2 we need two facts on projections. We write $(y, t) \in E \times D$ with an open set $E \subseteq \mathbb{C}^m$ and $p(y, t) = y$.

::: lemma lem:ochr-projection (Projections) {lean="none: rests on prop:wprp-free and part 1 of thm:ochr-finite"}
1. Let $D$ be a disc in $\mathbb{C}$ or $D = \mathbb{C}$. Let $W \in \mathcal{O}(E)[t]$ be monic of degree $k$ such that for all $y \in E$ all zeros of $W(y, \cdot)$ are in $D$. Let $\mathcal{Q} = \mathcal{O}/(W)$ on $E \times D$. Then the zero set of $W$ is finite over $E$, and $p_\ast\mathcal{Q}$ is a free sheaf of $\mathcal{O}_E$-modules with the basis $1, t, \dots, t^{k - 1}$.
2. Let $\mathcal{G}$ be a coherent sheaf near $0$ in $\mathbb{C}^m \times \mathbb{C}^n$, with coordinates $(y, x)$, such that $(0, 0)$ is the only point $(0, x)$ near $0$ in the support of $\mathcal{G}$, or no point is. Then there are polydiscs $E \subseteq \mathbb{C}^m$ and $B \subseteq \mathbb{C}^n$ with center $0$, as small as we like, such that $p_\ast(\mathcal{G}|_{E \times B})$ is coherent on $E$, where $p(y, x) = y$.
:::

::: proof
*1.* Let $K \subseteq E$ be compact. The zeros of $W(y, \cdot)$ with $y \in K$ are bounded, since the coefficients of $W$ are bounded on $K$. So the set $\{(y, t) : y \in K, \; W(y, t) = 0\}$ is compact, and it is in $K \times D$. Hence $\{W = 0\} \to E$ is proper, with at most $k$ points in each fiber.

The sums $\sum_{j < k} b_jt^j$ give a homomorphism $\theta : \mathcal{O}_E^k \to p_\ast\mathcal{Q}$. Let $c \in E$, and let $t_1, \dots, t_l$ be the different zeros of $W(c, \cdot)$, with the orders $k_1, \dots, k_l$. Then $k_1 + \dots + k_l = k$. By @eq:ochr-finite-stalk

$$ (p_\ast\mathcal{Q})_c = \prod_{i = 1}^{l} \mathcal{O}_{(c, t_i)}/(W) . $$ {#eq:ochr-fiber-product}

By @prop:wprp-free the factor with the number $i$ is a free module of rank $k_i$ over $R = \mathcal{O}_{E, c}$. So $\theta_c$ is a homomorphism between free modules of the same rank $k$. It is an isomorphism exactly if its determinant is a unit in $R$, that is, if $\theta_c$ is an isomorphism modulo $\mathfrak{m}_c$. Modulo $\mathfrak{m}_c$ it is the map

$$ \{\text{polynomials in } t \text{ of degree} < k\} \to \prod_{i = 1}^{l} \mathbb{C}\{t - t_i\}/(t - t_i)^{k_i} . $$ {#eq:ochr-chinese}

A polynomial in the kernel is divisible by $\prod_i (t - t_i)^{k_i}$, which has degree $k$. So it is $0$. Both sides have dimension $k$, and the map is bijective.

*2. One variable.* Let $n = 1$ and write $t$ for $x$. By @prop:ochr-support the support is the set of the common zeros of the functions in $\operatorname{Ann} \mathcal{G}$. If all germs $h \in (\operatorname{Ann} \mathcal{G})_0$ had $h(0, t) = 0$ for all small $t$, then finitely many generators of $\operatorname{Ann} \mathcal{G}$ near $0$ would vanish at $(0, t)$ for all small $t$. These points would be in the support, against the hypothesis. So some $h \in (\operatorname{Ann} \mathcal{G})_0$ is regular in $t$. Let $W$ be its Weierstrass polynomial, of degree $k \ge 0$. Then $W \in (\operatorname{Ann} \mathcal{G})_0$ too.

We choose a small polydisc $E \times B$, good for $W$, on which $W \cdot \mathcal{G} = 0$. Let $\mathcal{Q} = \mathcal{O}/(W)$ there. Then $\mathcal{G}$ is a sheaf of $\mathcal{Q}$-modules. By @lem:ochr-quotient it is coherent over $\mathcal{Q}$. So for small $E \times B$ there is an exact sequence as in @eq:ochr-presentation:

$$ \mathcal{Q}^r \longrightarrow \mathcal{Q}^s \longrightarrow \mathcal{G} \longrightarrow 0 . $$ {#eq:ochr-q-presentation}

All three sheaves live on the set $\{W = 0\}$, which is finite over $E$. By part 1 of @thm:ochr-finite the direct images form an exact sequence $p_\ast\mathcal{Q}^r \to p_\ast\mathcal{Q}^s \to p_\ast\mathcal{G} \to 0$. By part 1 of the lemma the first two sheaves are $\mathcal{O}_E^{kr}$ and $\mathcal{O}_E^{ks}$. So $p_\ast\mathcal{G}$ is coherent by @cor:ochr-calculus.

*More variables.* Let $n > 1$, and let the statement hold for $n - 1$ and all $m$. We write $x = (x', t)$ with $t = x_n$, and we project first along $t$, with the parameters $(y, x')$. By the case of one variable there are small polydiscs $E_1 \subseteq \mathbb{C}^{m + n - 1}$ and $D$ such that $\mathcal{G}_1 = p_{1\ast}(\mathcal{G}|_{E_1 \times D})$ is coherent on $E_1$. If $(0, x')$ is in the support of $\mathcal{G}_1$, then some $(0, x', t)$ is in the support of $\mathcal{G}$, by the first part of the proof of @thm:ochr-finite. So $x' = 0$. By the induction there are polydiscs $E \times B' \subseteq E_1$ such that the direct image of $\mathcal{G}_1|_{E \times B'}$ under $p_2(y, x') = y$ is coherent. For $B = B' \times D$ this direct image is $p_\ast(\mathcal{G}|_{E \times B})$, since $p = p_2 \circ p_1$.
:::

::: proof
*Part 2 of @thm:ochr-finite.* The statement is local on $Y$. So let $y \in Y$ and let $Y$ be a local model in an open set $U' \subseteq \mathbb{C}^m$ with $y = 0$. By @lem:ochr-quotient a sheaf of $\mathcal{O}_Y$-modules is coherent exactly if its extension by zero is coherent over $\mathcal{O}_{U'}$. So we replace $Y$ by $U'$, and $F$ by its composition with $Y \to U'$. It is still finite.

*One point.* Let $F^{-1}(0) = \{x_1, \dots, x_s\}$, and take disjoint open neighborhoods $U_i$ of $x_i$ that are isomorphic to local models. For a small $V$ in @eq:ochr-tube $F_\ast\mathcal{F}$ is on $V$ the direct sum of the direct images of $\mathcal{F}|_{X_i}$ with $X_i = F^{-1}(V) \cap U_i$. The set $X_i$ is closed in $F^{-1}(V)$, so $X_i \to V$ is finite too. For $s = 0$ we have $F_\ast\mathcal{F} = 0$ on $V$. So it is enough to treat the following case: $X$ is a local model in an open set $U \subseteq \mathbb{C}^n$, $F : X \to V$ is finite, and $F^{-1}(0)$ is the point $0 \in U$. By @lem:ochr-ambient we can choose $U$ so small that $F$ comes from a holomorphic map $\tilde F : U \to V$.

*The graph.* We regard $\mathcal{F}$ as a coherent sheaf on $U$ with the support in $X$. Let $\gamma : U \to V \times U$, $\gamma(x) = (\tilde F(x), x)$, and $\mathcal{G} = \gamma_\ast\mathcal{F}$. A function $h(y, x)$ acts on $\mathcal{G}$ by $h(\tilde F(x), x)$. The biholomorphic map $(y, x) \mapsto (y - \tilde F(x), x)$ takes the graph of $\tilde F$ to the set $y = 0$. There $\mathcal{O}/(y_1, \dots, y_m)$ is the sheaf $\mathcal{O}_U$. So $\mathcal{G}$ is a coherent sheaf over $\mathcal{O}_{V \times U}$ by @lem:ochr-quotient. For the projection $p(y, x) = y$ we have $p_\ast\mathcal{G} = F_\ast\mathcal{F}$: a function $g(y)$ acts on both sides by $g \circ \tilde F$.

*The projection.* A point $(0, x)$ in the support of $\mathcal{G}$ has $x \in X$ and $F(x) = 0$, so $x = 0$. Let $E \times B$ be as in part 2 of @lem:ochr-projection. By @eq:ochr-tube there is an open neighborhood $E' \subseteq E$ of $0$ with $F^{-1}(E') \subseteq B$. Over $E'$ the direct image of $\mathcal{G}$ is the direct image of $\mathcal{G}|_{E' \times B}$, and this is coherent. So $F_\ast\mathcal{F}$ is coherent near $0$.
:::

Since $1 \ne 0$ in $\mathcal{O}_{X, x}$, the stalk $(F_\ast\mathcal{O}_X)_y$ is $0$ exactly if the fiber over $y$ is empty. For a complex manifold $Y$ the image $F(X)$ is so the support of a coherent sheaf, and it is analytic by @prop:ochr-support. This is a second proof that the image of a finite map is an analytic set. The proof of @thm:aset-finite used resultants, and here we used linear algebra over $\mathcal{O}_E$.

## The numbers of the fibers

::: proposition prop:ochr-count (The number of a fiber) {lean="none: rests on thm:ochr-finite"}
Let $F : X \to Y$ be a finite holomorphic map from a complex space to a connected complex manifold. For $y \in Y$ let
$$ \nu(y) = \sum_{x \in F^{-1}(y)} \dim_{\mathbb{C}} \mathcal{O}_{X, x}/\mathfrak{m}_y\mathcal{O}_{X, x} . $$ {#eq:ochr-count}

1. $\nu(y) = \dim (F_\ast\mathcal{O}_X)(y) < \infty$, and the sets $\{y : \nu(y) \ge s\}$ are analytic in $Y$.
2. Let $r$ be the least value of $\nu$. Then $\nu = r$ off an analytic set without interior points.
3. $\nu$ is constant exactly if $F_\ast\mathcal{O}_X$ is locally free.
:::

::: proof
By @eq:ochr-finite-stalk the stalk of $F_\ast\mathcal{O}_X$ at $y$ is the product of the rings $\mathcal{O}_{X, x}$ with $x \in F^{-1}(y)$. We divide by $\mathfrak{m}_y$ and get $\nu(y) = \dim (F_\ast\mathcal{O}_X)(y)$. The sheaf is coherent by @thm:ochr-finite. The rest is @prop:ochr-support and @prop:ochr-free.
:::

::: example ex:ochr-fibers (Three finite maps)
*The square.* For $F(z) = z^2$ the graph is the set $W = t^2 - y = 0$. By part 1 of @lem:ochr-projection with $D = \mathbb{C}$
$$ F_\ast\mathcal{O} = \mathcal{O} \oplus z\mathcal{O} , \qquad f(z) = g(z^2) + z \, h(z^2) , $$ {#eq:ochr-square}
the parts of $f$ of even and odd degree. For $F(z, w) = (z^2, w^2)$ we use this twice, first for $z$ and then for $w$. The direct image is free with the basis $1, z, w, zw$. So $\nu = 4$ at each point. Over $(0, 0)$ there is one point with the ring $\mathbb{C}\{z, w\}/(z^2, w^2)$ of dimension 4.

*A map of degree 4.* Let $F(z, w) = (z^2 - w, w^2 - z) = (a, b)$. We eliminate $w = z^2 - a$ and get

$$ W(a, b, z) = z^4 - 2az^2 - z + a^2 - b = 0 . $$ {#eq:ochr-quartic}

The map $(z, w) \mapsto (a, b, z)$ is an isomorphism of $\mathbb{C}^2$ with the complex space $W = 0$ in $\mathbb{C}^3$. So $F$ is finite, $F_\ast\mathcal{O}$ is free with the basis $1, z, z^2, z^3$, and $\nu = 4$ everywhere. Over $(0, 0)$ we have $z^4 - z = 0$, with the four simple zeros $0, 1$ and $\frac12(-1 \pm i\sqrt{3})$. Over $(-\frac14, -\frac14)$ the polynomial is

$$ z^4 + \tfrac12 z^2 - z + \tfrac{5}{16} = (z - \tfrac12)^2 (z^2 + z + \tfrac54) . $$ {#eq:ochr-double-fiber}

So there are three points: $z = \frac12$ counts twice, and $z = -\frac12 \pm i$ count once. @fig:ochr-fiber shows the two fibers.

*A map with a jump.* Let $X \subseteq \mathbb{C}^4$ be the union of the planes $z = w = 0$ and $u = v = 0$, with the reduced structure, and $F(z, w, u, v) = (z + u, w + v)$. Each plane goes to $\mathbb{C}^2$ bijectively. So $F$ is finite, and $\nu(y) = 2$ for $y \ne 0$. At $0$ the ideal of $X$ is $(zu, zv, wu, wv)$: a power series vanishes on both planes exactly if each of its monomials contains one of $z, w$ and one of $u, v$. In the fiber $u = -z$ and $v = -w$, so its ring is $\mathbb{C}\{z, w\}/(z^2, zw, w^2)$ and $\nu(0) = 3$. A function on $X$ near $0$ is a pair of functions $f, g$ on the two planes with the same value at $0$:

$$ F_\ast\mathcal{O}_X = \{(f, g) \in \mathcal{O}^2 : f(0) = g(0)\} . $$ {#eq:ochr-two-planes}

This sheaf is not free at $0$, and it needs the three generators $(1, 1)$, $(y_1, 0)$ and $(y_2, 0)$.
:::

::: figure fig:ochr-fiber {fig=n15-ochr-fiber width=1.0 panels=2}
Fibers of $(z, w) \mapsto (z^2 - w, w^2 - z)$, drawn in the $z$-plane. Left: over $(0, 0)$ there are four simple points. Right: over $(-\frac14, -\frac14)$ one of the three points counts twice.
:::

The jump occurs although $F$ has two points over each $y \ne 0$ and the fiber over $0$ is one point. The number at $0$ is larger than the number of the points that come together there.

::: check chk:ochr-finite
1. Why is the inclusion of the disc $\Delta = \{|z| < 1\}$ into $\mathbb{C}$ not finite? Find the stalk of the direct image of $\mathcal{O}_\Delta$ at $1$ and show that it is not finitely generated.
2. Find $\nu(y)$ for $F : X \to \mathbb{C}$, $F(z, w) = z$, on $X = \{w^2 = z^3\}$ and on $X = \{zw = 0, \; w^2 = 0\}$.
:::
