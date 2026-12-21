---
title: Trace forms and invariance
---

In this section $k$ is any field. A module $V$ over a Lie algebra $L$ is given by a homomorphism $\rho \colon L \to \mathfrak{gl}(V)$, and we write $x_V$ for the map $\rho(x)$.

## The trace form of a module

::: definition def:kill-trace-form (Trace form)
Let $V$ be a module over a Lie algebra $L$. The **trace form** of $V$ is the bilinear form (@def:form-bilinear) on $L$ with
$$ \beta_V(x, y) = \operatorname{tr}(x_V y_V) . $$
:::

It is symmetric, since $\operatorname{tr}(ab) = \operatorname{tr}(ba)$. For an algebra of matrices $L \subseteq \mathfrak{gl}_n$ and the natural module $k^n$, it is $\operatorname{tr}(xy)$. Choose a basis of $V \oplus W$ from bases of $V$ and $W$. Then $x_{V \oplus W}$ has two diagonal blocks, so $\beta_{V \oplus W} = \beta_V + \beta_W$.

::: definition def:kill-killing-form (Killing form)
The **Killing form** of a Lie algebra $L$ is the trace form of the adjoint module:
$$ \kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) \qquad (x, y \in L) . $$
We write $\kappa_L$ when more than one Lie algebra is in play.
:::

So Section 4.1 computed $\kappa$ on $\mathfrak{sl}_2$, $\mathfrak{b}_2$ and $\mathfrak{n}_3$. On $\mathfrak{sl}_2$ the module $k^2$ has the trace form $\operatorname{tr}(xy)$, and the adjoint module has $4\operatorname{tr}(xy)$.

## Invariance

::: definition def:kill-invariant (Invariant bilinear form)
A bilinear form $(\ ,\ )$ on a Lie algebra $L$ is an **invariant bilinear form** when
$$ ([x, y], z) = (x, [y, z]) \qquad \text{for all } x, y, z \in L . $$
:::

Write $[x, y] = -[y, x]$ on the left side. Then the rule reads
$$ (\operatorname{ad} y \, x, z) + (x, \operatorname{ad} y \, z) = 0 . $$ {#eq:kill-skew}
So the form is invariant exactly when every map $\operatorname{ad} y$ is skew for it. On $\mathbb{R}^3$ with the cross product, the dot product is invariant: the rule is $(u \times v) \cdot w = u \cdot (v \times w)$, and both sides are the determinant of $u$, $v$, $w$.

::: proposition prop:kill-invariant (Trace forms are invariant)
For every module $V$ over $L$, the trace form $\beta_V$ is a symmetric invariant bilinear form. In particular the Killing form is invariant.
:::

::: proof
Write $a = x_V$, $b = y_V$ and $c = z_V$. Since $\rho$ is a homomorphism, $[x, y]_V = ab - ba$ and $[y, z]_V = bc - cb$. So
$$ \beta_V([x, y], z) = \operatorname{tr}(abc) - \operatorname{tr}(bac), \qquad \beta_V(x, [y, z]) = \operatorname{tr}(abc) - \operatorname{tr}(acb) . $$
Move the factor $b$ from the front of $bac$ to the end: $\operatorname{tr}(bac) = \operatorname{tr}(acb)$. So the two sides are equal. The symmetry was shown above.
:::

::: example ex:kill-invariance-use (Invariance finds zeros)
Invariance gives values of $\kappa$ on $\mathfrak{sl}_2$ without traces, when $k$ has characteristic $0$. From @eq:kill-skew with $y = h$, $\kappa([h, e], e) + \kappa(e, [h, e]) = 4\kappa(e, e) = 0$. In the same way $2\kappa(e, h) = \kappa([h, e], h) = -\kappa(e, [h, h]) = 0$. Also $\kappa(h, h) = \kappa([e, f], h) = \kappa(e, [f, h]) = 2\kappa(e, f)$. So all values follow from the one number $\kappa(e, f) = 4$. @exr:kill-invariant uses this for every invariant form on $\mathfrak{sl}_2$.
:::

## The orthogonal space of an ideal

Let $(\ ,\ )$ be a symmetric bilinear form on $L$. For a subspace $U$ of $L$ we write
$$ U^{\perp} = \{x \in L : (x, u) = 0 \text{ for all } u \in U\} . $$
It is a subspace, and $L^{\perp}$ is the radical of the form. For $\kappa$ we write $\operatorname{rad} \kappa$ for $L^{\perp}$. Keep it apart from $\operatorname{Rad} L$, the largest solvable ideal.

::: proposition prop:kill-perp-ideal (The orthogonal space of an ideal)
Let $(\ ,\ )$ be a symmetric invariant bilinear form on $L$, and let $I$ be an ideal of $L$. Then $I^{\perp}$ is an ideal of $L$. In particular the radical of the form is an ideal.
:::

::: proof
Let $x \in I^{\perp}$, $y \in L$ and $u \in I$. Then $([x, y], u) = (x, [y, u]) = 0$, since $[y, u] \in I$. So $[x, y] \in I^{\perp}$. For $I = L$ this is the claim on the radical.
:::

A subspace and its orthogonal space can meet, and they can even be equal. For $\kappa$ on $\mathfrak{b}_2$, the ideal $I = \operatorname{rad} \kappa$ has $I^{\perp} = \mathfrak{b}_2 \supseteq I$. @fig:kill-perp shows an ideal of $\mathfrak{gl}_2$ that does not meet its orthogonal space.

::: figure fig:kill-perp {fig=a9-kill-perp width=0.85}
The invariant form $\operatorname{tr}(xy)$ on the diagonal matrices $\operatorname{diag}(a, b)$ in $\mathfrak{gl}_2$ over $\mathbb{R}$, drawn as the plane with coordinates $a$ and $b$. The line $a = b$ is the ideal $\mathbb{R}I$. The line $a + b = 0$ is the diagonal part of $(\mathbb{R}I)^{\perp} = \mathfrak{sl}_2$, and it contains $h$. The marked points are $I$ and $h$.
:::

## Restriction to an ideal

::: proposition prop:kill-ideal-restriction (The Killing form of an ideal)
Let $I$ be an ideal of $L$. Then $\kappa_I(x, y) = \kappa_L(x, y)$ for all $x, y \in I$.
:::

::: proof
Take a basis of $I$ and extend it to a basis of $L$. For $x, y \in I$, the map $\varphi = \operatorname{ad}_L x \operatorname{ad}_L y$ sends $L$ into $I$, since $[x, L] \subseteq I$. So the matrix of $\varphi$ has zero rows below the rows of $I$, and its trace is the trace of the restriction $\varphi|_I$. That restriction is $\operatorname{ad}_I x \operatorname{ad}_I y$, whose trace is $\kappa_I(x, y)$.
:::

::: pitfall
The proposition fails for a subalgebra that is not an ideal. In $\mathfrak{sl}_2$ let $B$ be the span of $h$ and $e$. On $B$ the map $\operatorname{ad} h$ has the eigenvalues $0$ and $2$, so $\kappa_B(h, h) = 4$. But $\kappa(h, h) = 8$ on $\mathfrak{sl}_2$, since $f$ adds the eigenvalue $-2$.
:::

::: check chk:kill-trace-forms
1. Let $V$ be a module of dimension $1$ over $L$. Show that $\beta_V$ vanishes when one of its two entries lies in $[L, L]$.
2. Show that the center $Z(L)$ lies in $\operatorname{rad} \kappa$.
3. Is every subspace that contains $[L, L]$ an ideal? Use this to give an ideal of $\mathfrak{b}_2$ of dimension $2$ other than $\operatorname{rad} \kappa$.
:::
