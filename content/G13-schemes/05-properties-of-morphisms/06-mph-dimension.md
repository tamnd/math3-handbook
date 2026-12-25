---
title: Dimension
---

## Chains of closed sets

In the plane there are chains such as point, curve, plane. The number of steps is $2$. This works in any topological space.

::: definition def:mph-dimension (Dimension and codimension)
Let $X$ be a scheme. The **dimension of a scheme** $X$ is the supremum $\dim X$ of the numbers $n$ for which there is a chain $Z_0 \subsetneq Z_1 \subsetneq \dots \subsetneq Z_n$ of irreducible closed subsets of $X$. We put $\dim\varnothing = -\infty$.

Let $Z \subseteq X$ be an irreducible closed subset. The **codimension of a closed subset** $Z$ in $X$ is the supremum $\operatorname{codim}(Z, X)$ of the $n$ for which there is such a chain with $Z_0 = Z$.
:::

::: lean def:mph-dimension
:::

::: proposition prop:mph-dimension-local (Dimension and local rings) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme.

1. $\dim\operatorname{Spec} A = \dim A$, the Krull dimension of the ring.
2. If $X = \bigcup_i U_i$ is an open cover, then $\dim X = \sup_i \dim U_i$.
3. Let $Z = \overline{\{x\}}$. Then $\operatorname{codim}(Z, X) = \dim\mathcal{O}_{X,x}$. So $\dim X = \sup_{x \in X}\dim\mathcal{O}_{X,x}$.
:::

::: proof
1. The irreducible closed subsets of $\operatorname{Spec} A$ are the sets $V(\mathfrak{p})$ (@thm:prsp-irreducible), and larger primes give smaller sets.
2. Let $U$ be open in $X$. The map $Z \mapsto Z \cap U$ is a bijection from the irreducible closed subsets of $X$ that meet $U$ to the irreducible closed subsets of $U$. The inverse map takes the closure. So $\dim U \le \dim X$. If $Z_0 \subsetneq \dots \subsetneq Z_n$ is a chain in $X$, then some $U_i$ meets $Z_0$, and all $Z_j \cap U_i$ form a chain in $U_i$.
3. By the same bijection we may replace $X$ by an affine open set $\operatorname{Spec} A$ that contains $x$. Then $x$ is a prime $\mathfrak{p}$, and the chains above $V(\mathfrak{p})$ are the chains of primes that end at $\mathfrak{p}$. Their supremum is $\operatorname{ht}\mathfrak{p} = \dim A_{\mathfrak{p}}$ (@prop:lclz-height). The dimension of $X$ is the supremum over all $Z_0$.
:::

So $\dim\operatorname{Spec}\mathbb{Z} = 1$ and $\dim\mathbb{A}^1_{\mathbb{Z}} = 2$ (@prop:prsp-dim-zx). Nilpotent functions do not change the dimension: $\dim\operatorname{Spec} k[\varepsilon] = 0$. If $X \to Y$ is finite and surjective, then $\dim X = \dim Y$ by @cor:intx-dimension.

::: pitfall pit:mph-dense-open (A dense open set can have a smaller dimension)
The scheme $\operatorname{Spec}\mathbb{Z}_{(p)}$ has dimension $1$. Its generic point is a dense open subset of dimension $0$. This does not happen for schemes of finite type over a field, by the next proposition.
:::

## Schemes of finite type over a field

::: proposition prop:mph-dimension (Dimension over a field) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be an irreducible scheme of finite type over a field $k$, and let $K$ be the function field of $X_{\mathrm{red}}$.

1. For each nonempty open set $U$ we have $\dim U = \dim X = \operatorname{trdeg}_k K$. In particular $\dim X$ is finite.
2. For each point $x \in X$
$$ \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x) = \dim X . $$ {#eq:mph-dimension}
In particular $\dim\mathcal{O}_{X,x} = \dim X$ for a closed point $x$.
3. For each irreducible closed subset $Z$ we have $\dim Z + \operatorname{codim}(Z, X) = \dim X$.
:::

::: proof
All numbers depend on the space or on the rings modulo nilpotent elements, so let $X$ be reduced. Then $X$ is integral.

1. Let $U = \operatorname{Spec} A$ be a nonempty affine open set. Then $A$ is an affine domain with the field of fractions $K$ (@prop:schm-function-field), and $\dim A = \operatorname{trdeg}_k K$ by @thm:nlst-dimension. All nonempty affine open sets have the same dimension. Now use part 2 of @prop:mph-dimension-local.
2. Let $x$ be the prime $\mathfrak{p}$ of $A$, for an affine open set $U$ around $x$. By @prop:nlst-catenary we have $\operatorname{ht}\mathfrak{p} + \dim A/\mathfrak{p} = \dim A$. Here $\operatorname{ht}\mathfrak{p} = \dim\mathcal{O}_{X,x}$, and $\dim A/\mathfrak{p}$ is the transcendence degree of the field of fractions $\kappa(x)$ of $A/\mathfrak{p}$. For a closed point it is $0$ by @prop:mph-closed-points.
3. Let $x$ be the generic point of $Z$. With the reduced structure $Z$ is an integral scheme with the function field $\kappa(x)$. So $\dim Z = \operatorname{trdeg}_k\kappa(x)$ by part 1, and part 3 of @prop:mph-dimension-local gives the rest.
:::

A general scheme $X$ of finite type over $k$ is Noetherian, so it is a finite union of irreducible components $X_1, \dots, X_r$ (@thm:prsp-components). Its dimension is the largest $\dim X_i$. For a point $x$ we write
$$ \dim_x X = \max\{ \dim X_i : x \in X_i \} . $$ {#eq:mph-local-dimension}
For the union of the $x$-axis, the $y$-axis and the plane $z = 1$ in $\mathbb{A}^3_k$ this number is $1$ at the origin and $2$ on the plane. By @eq:mph-dimension we have
$$ \dim_x X = \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x) , $$ {#eq:mph-dimension-at-point}
because $\dim\mathcal{O}_{X,x}$ is the largest of the numbers $\dim\mathcal{O}_{X_i,x}$ with $x \in X_i$.

Part 2 needs the field. The scheme $\operatorname{Spec}\mathbb{Z}_{(p)}[x]$ has dimension $2$ and a closed point whose local ring has dimension $1$ (@exr:mph-dimension-closed-point).

## The dimension of the fibres

For a linear map between vector spaces, all nonempty fibres have the same dimension. For a morphism this holds over an open set only.

::: example ex:mph-blow-up (The blow-up of the plane at the origin)
Let $\beta : X \to \mathbb{A}^2_k$ be the [[blow-up-at-point|blow-up]] of the plane at the origin. It is glued from two planes. The first has the coordinates $x, t$ and the map $(x, t) \mapsto (x, xt)$, and this is the map of the opening. The second has the coordinates $s, y$ and the map $(s, y) \mapsto (sy, y)$. They are glued along $t \ne 0$ and $s \ne 0$ by $s = 1/t$ and $y = xt$. The fibre over a point different from the origin is one point. The fibre over the origin is the union of the $t$-line and the $s$-line, glued by $s = 1/t$, so it is $\mathbb{P}^1_k$. The fibres have the dimensions $0$ and $1$ (@fig:mph-semicontinuity). The points of $X$ that lie in a fibre of dimension $1$ form the closed set $\beta^{-1}(0)$.
:::

::: figure fig:mph-semicontinuity {fig=g13-mph-semicontinuity width=0.95}
The blow-up of the plane at the origin. Left: the surface $X$ with the curve $\beta^{-1}(0)$. Lines through the origin in different directions are separated. The highest and the lowest line are the same line of $X$. Right: the plane, with the dimension of the fibre at each point: $1$ at the origin and $0$ elsewhere.
:::

::: theorem thm:mph-fibre-dimension (The dimension of the fibres) {lean="none: the proof is long and is left to a later pass"}
Let $X$ and $Y$ be schemes of finite type over a field $k$ and $f : X \to Y$ a $k$-morphism. For $x \in X$ let $X_{f(x)}$ be the fibre through $x$, a scheme of finite type over $\kappa(f(x))$.

1. Let $X$ and $Y$ be integral, let $f(X)$ be dense in $Y$, and let $e = \dim X - \dim Y$. Then $\dim_x X_{f(x)} \ge e$ for all $x \in X$. There is a nonempty open set $V \subseteq Y$ with $\dim_x X_{f(x)} = e$ for all $x \in f^{-1}(V)$.
2. For all $X$, $Y$ and $n$ the set $\{ x \in X : \dim_x X_{f(x)} \ge n \}$ is closed in $X$.
:::

::: proof
1. *The lower bound.* Let $x \in X$ and $y = f(x)$. The local ring of $X_y$ at $x$ is $\mathcal{O}_{X,x}/\mathfrak{m}_y\mathcal{O}_{X,x}$. So @prop:kpit-fibre-dimension gives
$$ \dim\mathcal{O}_{X_y,x} \ge \dim\mathcal{O}_{X,x} - \dim\mathcal{O}_{Y,y} . $$ {#eq:mph-fibre-bound}
By @eq:mph-dimension the right side is $\dim X - \operatorname{trdeg}_k\kappa(x) - \dim Y + \operatorname{trdeg}_k\kappa(y)$. Transcendence degrees add in the tower $k \subseteq \kappa(y) \subseteq \kappa(x)$. So the right side is $e - \operatorname{trdeg}_{\kappa(y)}\kappa(x)$. Now @eq:mph-dimension-at-point for the scheme $X_y$ over $\kappa(y)$ gives $\dim_x X_y \ge e$.

   *The upper bound over an open set.* We may replace $Y$ by a nonempty affine open set $\operatorname{Spec} A$. Cover $X$ by finitely many nonempty affine open sets $U_i = \operatorname{Spec} B_i$. Since $f(U_i)$ is dense, $A \to B_i$ is injective. By @lem:mph-generic-structure there are a nonzero $a_i \in A$ and algebraically independent elements such that $(B_i)_{a_i}$ is finite over $A_{a_i}[t_1, \dots, t_{e_i}]$. The field of fractions of $B_i$ is $K(X)$. So $e_i$ is the transcendence degree of $K(X)$ over $K(Y)$, and this is $\dim X - \dim Y = e$. Let $a$ be the product of the $a_i$ and let $y \in V = D(a)$. The ring of the fibre $(U_i)_y$ is finite over a quotient of $\kappa(y)[t_1, \dots, t_e]$, so its dimension is at most $e$ by @cor:intx-dimension. The sets $(U_i)_y$ are an open cover of $X_y$. So $\dim_x X_y \le \dim X_y \le e$ for all $x$ over $y$.

2. Let $F_n(X/Y)$ be the set in the theorem. We use induction on $\dim Y$, for all $X$ and $n$. For $Y = \varnothing$ there is nothing to show. The number $\dim_x X_{f(x)}$ depends only on the spaces, so we may take reduced structures.

   *Irreducible schemes are enough.* Let $X_1, \dots, X_r$ be the components of $X$. The fibre $X_y$ is the union of the closed subsets $(X_i)_y$. So $\dim_x X_y$ is the largest of the numbers $\dim_x (X_i)_y$ with $x \in X_i$. Hence $F_n(X/Y)$ is the union of the $F_n(X_i/Y)$, and we may assume that $X$ is integral. Let $Y'$ be the closure of $f(X)$ with the reduced structure. Then $f$ factors through $Y'$, and the fibres stay the same. So we may assume that $Y$ is integral and that $f(X)$ is dense.

   *The step.* If $n \le e$, then $F_n(X/Y) = X$ by part 1. If $n > e$, take $V$ as in part 1. All points of $F_n(X/Y)$ lie over $Y'' = Y \setminus V$. So $F_n(X/Y) = F_n(f^{-1}(Y'')/Y'')$. By part 3 of @prop:mph-dimension $\dim Y'' < \dim Y$. By induction this set is closed in $f^{-1}(Y'')$, which is closed in $X$.
:::

We say that the function $x \mapsto \dim_x X_{f(x)}$ is *upper semicontinuous*: it can jump up on a closed set. For varieties over an algebraically closed field this is @cor:vdim-semicontinuous. Part 2 holds for every morphism that is locally of finite type, without a field and without finiteness of $Y$ [@grothendieck1966, Theorem 13.1.3]. We do not prove this general form. Part 1 needs the field: the inclusion of the generic point $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}_{(p)}$ is of finite type with $e = -1$, and its fibre has dimension $0$.

::: pitfall pit:mph-semicontinuity-target (The jump is in the source, not in the target)
The theorem speaks about a closed subset of $X$. The set of the points $y \in Y$ with $\dim X_y \ge n$ need not be closed. Let $X$ be the disjoint union of $D(t) \times_k \mathbb{A}^1_k$ and one point, with the projection to the $t$-line that sends the extra point to $0$. The fibre is a line for $t \ne 0$ and a point for $t = 0$. If $f$ is a closed map, then the set is closed, as the image of $F_n(X/Y)$.
:::

::: check chk:mph-dimension
1. Find the dimension of $\operatorname{Spec}\mathbb{Z}[x, y]/(xy - 5)$ and of its fibres over $\operatorname{Spec}\mathbb{Z}$.
2. Let $X = \mathbb{A}^3_k$ and $Z$ a line in it. Find $\operatorname{codim}(Z, X)$ and a chain that shows it.
3. Find the dimensions of all fibres of $(x, y, z) \mapsto (xz, yz)$. Where is the fibre dimension at $(x, y, z)$ at least $2$?
4. Let $X$ and $Y$ be schemes of finite type over $k$ and $f : X \to Y$ a surjective $k$-morphism. Show that $\dim X \ge \dim Y$.
:::
