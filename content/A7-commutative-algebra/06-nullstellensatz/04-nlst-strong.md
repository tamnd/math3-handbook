---
title: The strong Nullstellensatz
---

Which polynomials vanish on $V(J)$? As in A4, $I(X)$ is the ideal of the polynomials that vanish at every point of $X \subseteq k^n$. In this section $P = k[x_1, \dots, x_n]$, and $V(J)$ is a set of points of $k^n$, not of primes.

If $f^N \in J$ for some $N \geq 1$, then $f(a)^N = 0$ at each $a \in V(J)$, so $f(a) = 0$. Hence
$$ \operatorname{rad}(J) \subseteq I(V(J)) $$ {#eq:nlst-easy-inclusion}
over every field. For example, let $J = (x^2 + y^2 - 1, y - 1)$, a circle and a tangent line. Then
$$ x^2 = (x^2 + y^2 - 1) - (y + 1)(y - 1) \in J , $$
so $x \in \operatorname{rad}(J)$. The two curves meet only at $(0, 1)$, where $x$ vanishes. But $x \notin J$, since $J = (x^2, y - 1)$. The double contact of the line and the circle is recorded in $J$ and lost in $V(J)$.

## One more variable

To decide whether $f$ lies in $\operatorname{rad}(J)$, there is a method due to Rabinowitsch [@rabinowitsch1930]. Add a new variable $t$ and the equation $tf = 1$. At a point $a \in V(J)$ with $f(a) \neq 0$ this equation has the solution $t = 1/f(a)$. If $f$ vanishes on $V(J)$, the enlarged system has no solution. The passage from $J$ to the ideal $(J, 1 - tf)$ of $P[t]$ is the **Rabinowitsch trick**.

::: lemma lem:nlst-rabinowitsch (Radical membership)
Let $k$ be any field, $J$ an ideal of $P$ and $f \in P$. Then $f \in \operatorname{rad}(J)$ exactly when $1$ lies in the ideal $(J, 1 - tf)$ of $P[t]$.
:::

::: proof
If $f^N \in J$, then
$$ 1 = t^N f^N + (1 - t^N f^N) , $$
and $1 - tf$ divides $1 - (tf)^N$. So $1 \in (J, 1 - tf)$.

Conversely, let $1 = \sum_i g_i f_i + h\,(1 - tf)$ with $f_i \in J$ and $g_i, h \in P[t]$. If $f = 0$, then $f \in \operatorname{rad}(J)$. Let $f \neq 0$. Substitute $t = 1/f$, which is a homomorphism from $P[t]$ to $P[1/f] \subseteq k(x_1, \dots, x_n)$. The last term becomes $0$, and
$$ 1 = \sum_i g_i(x_1, \dots, x_n, 1/f)\, f_i . $$
Let $N$ be at least the degree in $t$ of every $g_i$. Multiplying by $f^N$ clears the denominators. So $f^N = \sum_i G_i f_i$ with $G_i = f^N g_i(x_1, \dots, x_n, 1/f) \in P$, and $f^N \in J$.
:::

::: lean lem:nlst-rabinowitsch
:::

In algebra the surface $tf = 1$ of @fig:nlst-rabinowitsch is the isomorphism $P[t]/(1 - tf) \cong P[1/f]$ of @prop:lclz-away-quotient.

::: figure fig:nlst-rabinowitsch {fig=a7-nlst-rabinowitsch width=0.75}
The Rabinowitsch trick for $f = x$ on the plane with coordinates $x$ and $y$. Over each point with $f \neq 0$ there is one point of the surface $t f = 1$, at the height $t = 1/f$. The surface has no point over the line $f = 0$, and it climbs or falls without bound as this line is approached.
:::

## The theorem

::: theorem thm:nlst-strong (Strong Nullstellensatz)
Let $k$ be an algebraically closed field and $J$ an ideal of $P = k[x_1, \dots, x_n]$. Then
$$ I(V(J)) = \operatorname{rad}(J) . $$
In other words, if $f$ vanishes at every common zero of $J$, then $f^N \in J$ for some $N \geq 1$.
:::

::: proof
One inclusion is @eq:nlst-easy-inclusion. Let $f \in I(V(J))$. Suppose that $(a, c) \in k^n \times k$ is a zero of the ideal $(J, 1 - tf)$ of $P[t]$. Then $a \in V(J)$, so $f(a) = 0$, and $1 - c f(a) = 1 \neq 0$, a contradiction. So this ideal has no zero in $k^{n+1}$. By part 2 of @thm:nlst-weak it contains $1$. By @lem:nlst-rabinowitsch, $f \in \operatorname{rad}(J)$.
:::

::: lean thm:nlst-strong
:::

The theorem fails over $\mathbb{R}$, for example for $J = (x^2 + y^2 + 1)$, where $V(J) = \emptyset$. For any field $k$ it holds in a changed form. If $f \in P$ vanishes at every zero of $J$ in $\overline{k}^n$, then $f \in \operatorname{rad}(J)$. The proof is the same, with part 2 of @cor:nlst-any-field in place of @thm:nlst-weak.

By @cor:prsp-radical-primes, $\operatorname{rad}(J)$ is the intersection of all primes that contain $J$. Here the maximal ideals $\mathfrak{m}_a$ with $a \in V(J)$ are enough.

## Ideals and varieties

::: proposition prop:nlst-varieties (Radical ideals and affine varieties)
Let $k$ be an algebraically closed field and $P = k[x_1, \dots, x_n]$. The maps $X \mapsto I(X)$ and $J \mapsto V(J)$ are inverse bijections between the affine varieties $X \subseteq k^n$ and the radical ideals $J$ of $P$. They reverse inclusions. Under these bijections:

1. irreducible varieties correspond to prime ideals;
2. points correspond to maximal ideals.
:::

::: proof
Let $X = V(S)$. Then $S \subseteq I(X)$, so $V(I(X)) \subseteq V(S) = X$, and $X \subseteq V(I(X))$ holds by definition. The ideal $I(X)$ is radical, since $f(a)^N = 0$ implies $f(a) = 0$ in $k$. If $J$ is a radical ideal, then $I(V(J)) = \operatorname{rad}(J) = J$ by @thm:nlst-strong. So the maps are inverse to each other. Both reverse inclusions, by their definitions.

1. Let $X$ be irreducible. Then $X \neq \emptyset$, so $1 \notin I(X)$. Let $fg \in I(X)$. Then $X$ is the union of the varieties $X \cap V(f)$ and $X \cap V(g)$, so one of them is $X$. Hence $f \in I(X)$ or $g \in I(X)$, and $I(X)$ is prime. Conversely, let $I(X)$ be prime. Then $X \neq \emptyset$. Suppose that $X = W_1 \cup W_2$ with varieties $W_1, W_2 \neq X$. Then $I(W_i) \neq I(X)$, so there is $f_i \in I(W_i)$ outside $I(X)$. The product $f_1 f_2$ vanishes on $W_1$ and on $W_2$, so $f_1 f_2 \in I(X)$, which contradicts that $I(X)$ is prime.
2. This is part 1 of @thm:nlst-weak. A maximal ideal is prime, so it is radical.
:::

::: lean prop:nlst-varieties
:::

Over every field, $X \mapsto I(X)$ is injective, and $X$ is irreducible exactly when $I(X)$ is prime, by the same argument. @fig:nlst-dictionary shows four pairs of the dictionary.

::: figure fig:nlst-dictionary {fig=a7-nlst-dictionary width=0.85}
Four radical ideals of $k[x, y]$ and their varieties, for $k$ algebraically closed. On the left the ideals grow from bottom to top. On the right the varieties shrink from the plane to the empty set. The first three ideals are prime and their varieties are irreducible. The third is maximal, and its variety is a point.
:::

A4 wrote each variety as a finite union of irreducible varieties (A4, @prop:noeth-components). For $X = V(J)$ the proposition turns its components into the primes that are minimal over $J$, the isolated primes of @prop:pdec-isolated-minimal, and $\operatorname{rad}(J)$ is their intersection. This matches @cor:prsp-minimal-components. An embedded prime of $J$ (@def:pdec-embedded-prime) gives no component.

## The coordinate ring

::: definition def:nlst-coordinate-ring (Coordinate ring)
Let $k$ be a field and $X \subseteq k^n$ an affine variety. The **coordinate ring** of $X$ is
$$ k[X] = k[x_1, \dots, x_n]/I(X) . $$
:::

::: lean def:nlst-coordinate-ring
:::

Two polynomials have the same class in $k[X]$ exactly when they take the same values on $X$. So $k[X]$ is the ring of the functions $X \to k$ that are given by polynomials. The classes of $x_1, \dots, x_n$ are the coordinate functions, and they generate it. The ring $k[X]$ is a reduced affine algebra, and it is a domain exactly when $X$ is irreducible.

Now let $k$ be algebraically closed. Every reduced affine algebra $A$ is a coordinate ring. Indeed $A \cong P/J$ with $J$ radical, and $J = I(V(J))$, so $A \cong k[V(J)]$. The maximal ideals of $k[X]$ are the images of the maximal ideals $\mathfrak{m}_a \supseteq I(X)$, that is, of those with $a \in X$. So the points of $X$ are the maximal ideals of $k[X]$.

::: example ex:nlst-coordinate-rings
Let $k$ be algebraically closed.

1. The parabola $y = x^2$ has the coordinate ring $k[x, y]/(y - x^2) \cong k[x]$, the same as a line.
2. The hyperbola $xy = 1$ has the coordinate ring $k[x, y]/(xy - 1) \cong k[x, 1/x]$. It is not isomorphic to $k[x]$ as a $k$-algebra, since it has units that are not constants.
3. The cusp $y^2 = x^3$ has the coordinate ring $k[x, y]/(y^2 - x^3) \cong k[t^2, t^3]$, by @exr:intx-cusp-curve. It is a domain, so the cusp is irreducible.
4. The two axes $xy = 0$ have the coordinate ring $k[x, y]/(xy)$, which is not a domain.

In each case the ideal is generated by a polynomial without a repeated factor. In the unique factorization domain $k[x, y]$ such an ideal is radical, so it is $I(X)$ by the strong Nullstellensatz.
:::

A homomorphism $\varphi : k[Y] \to k[X]$ of $k$-algebras gives a map $X \to Y$ in the other direction, $\mathfrak{n} \mapsto \varphi^{-1}(\mathfrak{n})$, by part 2 of @prop:nlst-residue-fields. If $Y \subseteq k^r$ and $\varphi$ sends the class of $y_j$ to $p_j$, it is the map $a \mapsto (p_1(a), \dots, p_r(a))$. The next section uses this for $Y = k^r$.

::: check chk:nlst-strong
1. Find $I(V(J))$ for $J = (x^2 y^3)$ in $\mathbb{C}[x, y]$.
2. Use the identity $1 = t^2 x^2 + (1 + tx)(1 - tx)$ to show that $x$ lies in the radical of $J = (x^2 + y^2 - 1, y - 1)$. Where does the exponent $2$ come from?
3. Let $k$ be algebraically closed, and let $f, g \in k[x, y]$ be irreducible with $V(f) = V(g)$. Show that $g = cf$ for a constant $c \neq 0$.
:::
