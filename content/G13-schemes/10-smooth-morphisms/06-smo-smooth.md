---
title: Smooth morphisms
---

## The standard form

Let $f = (f_1, \dots, f_r)$ be $r$ functions of $n$ variables. In analysis the set $f = c$ is a manifold of dimension $n - r$ where the matrix of the derivatives has the rank $r$. We turn this into a definition. The matrix has the rank $r$ if some $r \times r$ minor is not $0$. We order the variables such that this minor is the first one.

::: definition def:smo-smooth (Smooth morphism)
An algebra $B$ over $A$ is *standard smooth* if it is isomorphic to
$$ A[x_1, \dots, x_n]/(f_1, \dots, f_r) \quad\text{with}\quad 0 \le r \le n \quad\text{and}\quad \det\Bigl(\frac{\partial f_i}{\partial x_j}\Bigr)_{1 \le i, j \le r} \in B^\times . $$ {#eq:smo-standard}
A morphism $f : X \to S$ of schemes is *smooth* at $x \in X$ if there are affine open sets $U = \operatorname{Spec} B \ni x$ and $V = \operatorname{Spec} A$ with $f(U) \subseteq V$ such that $B$ is standard smooth over $A$. The number $n - r$ is the **relative dimension** of $f$ at $x$. It is a **smooth morphism of schemes** if it is smooth at each point, and *smooth of relative dimension $d$* if in addition $n - r = d$ at each point.
:::

::: lean def:smo-smooth
:::

The set of points at which $f$ is smooth is open. The next proposition shows that $n - r$ does not depend on the presentation. The definition in [@grothendieck1967] is different: $f$ is locally of finite presentation and has the lifting property of @sec:smo-lifting. An equivalent form there is "flat, locally of finite presentation, with geometrically regular fibres". That smooth morphisms are flat is @thm:flm-smooth in Chapter 11, and we do not use it before.

::: proposition prop:smo-locally-free (Differentials of a smooth morphism)
1. Let $B$ be standard smooth over $A$ as in @eq:smo-standard. Then $\Omega_{B/A}$ is free with the basis $dx_{r + 1}, \dots, dx_n$. So if $f : X \to S$ is smooth at $x$, then $\Omega_{X/S}$ is free near $x$, and its rank is the relative dimension at $x$.
2. Let $f : X \to Y$ be a smooth morphism of schemes over $S$. Then
$$ 0 \to f^\ast\Omega_{Y/S} \to \Omega_{X/S} \to \Omega_{X/Y} \to 0 $$ {#eq:smo-smooth-sequence}
is exact, and it splits on small open sets.
:::

::: proof
1. By @prop:smo-jacobian the relations are $\sum_j (\partial f_i/\partial x_j)dx_j = 0$ for $i = 1, \dots, r$. The first $r$ columns of this system form an invertible matrix (A6, @prop:talg-det-unit). So we can solve for $dx_1, \dots, dx_r$, and no relation is left for the other $dx_j$. The fibre of $\Omega_{X/S}$ at $x$ has the dimension $n - r$, for each presentation.
2. The question is local. So by @def:smo-smooth we may take $S = \operatorname{Spec} A$, $Y = \operatorname{Spec} B$ and $X = \operatorname{Spec} C$, with $C = B[x_1, \dots, x_n]/(f_1, \dots, f_r)$ standard smooth over $B$. Let $D : B \to M$ be an $A$-derivation into a $C$-module. For $D(x_{r + 1}) = \dots = D(x_n) = 0$ the elements $D(x_1), \dots, D(x_r)$ must solve
$$ f_i^D(x) + \sum_{j = 1}^{r} \frac{\partial f_i}{\partial x_j}\,D(x_j) = 0 \qquad (i = 1, \dots, r), $$
where $f_i^D$ has the coefficients of $f_i$ after applying $D$. The matrix is invertible over $C$, so there is a solution, and $D$ extends to $C$. By @thm:smo-sequences the first map is injective and splits.
:::

::: lean prop:smo-locally-free
:::

A minor that is not $0$ at one point is enough, since we can invert it.

::: lemma lem:smo-minor (One minor at one point) {lean="none: the proof is long and is left to a later pass"}
Let $B = A[x_1, \dots, x_n]/(f_1, \dots, f_r)$ and $x \in \operatorname{Spec} B$. Suppose that some $r \times r$ minor of the matrix $(\partial f_i/\partial x_j)$ is not $0$ in $\kappa(x)$. Then $\operatorname{Spec} B \to \operatorname{Spec} A$ is smooth at $x$ of relative dimension $n - r$. If $B$ is standard smooth over $A$ and $b \in B$, then $B_b$ is standard smooth over $A$.
:::

::: proof
Order the variables such that the minor is $h = \det(\partial f_i/\partial x_j)_{i, j \le r}$. For any $b \in B$ with a lift $g \in A[x_1, \dots, x_n]$ we have
$$ B_b = A[y, x_1, \dots, x_n]/(gy - 1, f_1, \dots, f_r) . $$
The minor of this presentation for the variables $y, x_1, \dots, x_r$ is $g \cdot h$, because $y$ does not occur in the $f_i$. In the first claim take $b = h$. In the second claim $h$ is a unit in $B$. In both cases $gh$ is a unit in $B_b$, and the relative dimension is $(n + 1) - (r + 1)$.
:::

## Examples

The spaces $\mathbb{A}^n_S$ and $\mathbb{P}^n_S$ are smooth over $S$ of relative dimension $n$, with $r = 0$. Open immersions are smooth of relative dimension $0$.

::: example ex:smo-circles (Circles)
Let $q : \mathbb{A}^2_k \to \mathbb{A}^1_k$ be $(x, y) \mapsto x^2 + y^2$, and let the characteristic of $k$ be different from $2$. With the coordinate $c$ on the target, the source is $\operatorname{Spec} k[c][x, y]/(x^2 + y^2 - c)$. The derivatives are $2x$ and $2y$. So $q$ is smooth of relative dimension $1$ at each point except the origin (@fig:smo-standard). At the origin the fibre of $\Omega_{\mathbb{A}^2/\mathbb{A}^1}$ has the dimension $2$, and nearby it has the dimension $1$. So this sheaf is not free near the origin, and $q$ is not smooth there. In characteristic $2$ the sheaf is free of rank $2$, but the fibres of $q$ are curves. By @thm:smo-regular $q$ is smooth nowhere.
:::

::: figure fig:smo-standard {fig=g13-smo-standard width=0.65}
Real points of some fibres of $(x, y) \mapsto x^2 + y^2$. At each point except the origin the vector $(2x, 2y)$ of the derivatives has the rank $1$. The fibre is smooth there, and its tangent is orthogonal to the vector. The vectors are drawn at one quarter of their length.
:::

::: example ex:smo-good-reduction (A curve over $\mathbb{Z}[1/2]$)
Let $B = \mathbb{Z}[x, y]/(y^2 - x^3 + x)$ and $X = \operatorname{Spec} B$. The computation of @ex:smo-tangent-line works in each residue field. The two derivatives $2y$ and $1 - 3x^2$ have a common zero on $X$ only at points of characteristic $2$. So $X$ is smooth of relative dimension $1$ over $\mathbb{Z}[1/2]$, by @lem:smo-minor. The fibre over $2$ is the curve $y^2 = x^3 - x$ over $\mathbb{F}_2$. Its derivatives are $0$ and $(1 + x)^2$. So $X \to \operatorname{Spec}\mathbb{Z}$ is smooth at each point except $z = (2, x - 1, y)$. At $z$ the fibre of $\Omega_{X/\mathbb{Z}}$ has the dimension $2$. If $X$ were smooth at $z$, then the relative dimension would be $2$ near $z$. But it is $1$ at the other points, and each neighbourhood of $z$ contains some of them.
:::

## Base change and composition

::: proposition prop:smo-permanence (Base change and composition)
1. If $X \to S$ is smooth of relative dimension $d$ and $S' \to S$ is any morphism, then $X \times_S S' \to S'$ is smooth of relative dimension $d$. In particular the fibres $X_s$ are smooth over the fields $\kappa(s)$.
2. If $f : X \to Y$ is smooth at $x$ and $g : Y \to S$ is smooth at $f(x)$, then $g \circ f$ is smooth at $x$. The relative dimensions add up.
:::

::: lean prop:smo-permanence
:::

The proof of part 1 is short: a presentation @eq:smo-standard of $B$ over $A$ is a presentation of $B \otimes_A A'$ over $A'$, and a homomorphism of rings sends units to units. The proof of part 2 is @exr:smo-composition.

Smooth fibres are not enough for a smooth morphism. The closed immersion of the origin in $\mathbb{A}^1_k$ has the fibres $\operatorname{Spec} k$ and $\varnothing$, which are smooth. But the morphism is not smooth. Otherwise the identity of $\operatorname{Spec} k$ would lift to a morphism $\operatorname{Spec} k[t]/(t^2) \to \operatorname{Spec} k$ over the line, by @thm:smo-lifting. Then $t = 0$ in $k[t]/(t^2)$, which is false. The missing property is flatness (Chapter 11).

::: check chk:smo-smooth
1. For which rings $A$ is $\operatorname{Spec} A[x]/(x^2 - 2)$ smooth over $\operatorname{Spec} A$? Test $A = \mathbb{Z}$, $\mathbb{Z}[1/2]$ and $\mathbb{F}_2$.
2. Show that $\mathbb{G}_{m, S}$ is smooth over $S$. Which presentation do you use?
3. Where is the projection of the node $xy = 0$ to the $x$-axis smooth? Use the dimension of the fibres of $\Omega$.
4. Let $X \to S$ be smooth of relative dimension $d$ and $S' \to S$ a morphism. Can $X \times_S S'$ be empty? What is its relative dimension then?
:::
