---
title: Incidence varieties
---

## Two projections

How large is the set of all lines in $\mathbb{P}^3$ that meet a given curve? A line has four parameters. To find the lines through a point of the curve, we first choose the point, with one parameter, and then a line through it, with two parameters. That makes three. But this chooses pairs, a point *and* a line, and not lines. A line that meets the curve in two points is counted twice.

So we study the pairs themselves. First take all pairs of a point and a line through it:
$$ I = \{ (x, L) \in \mathbb{P}^3 \times \mathrm{Gr}(2, 4) : x \in L \} . $$
It has two projections (@fig:grsm-incidence). Over a point $x$ lies the plane $\Pi_x$ of all lines through $x$. Over a line $L$ lies the line itself. Both ways of counting give the same dimension: $3 + 2 = 5$ and $4 + 1 = 5$.

::: figure fig:grsm-incidence {fig=g7-grsm-incidence width=0.85}
The incidence variety of the points and lines in space, with its two projections. Each number is a dimension. The dimension above is the sum of the dimension below and the dimension of the fibre, on both sides.
:::

An **incidence variety** is a closed subset of a product of varieties whose points are the pairs of objects in a given position to each other. Examples of positions are "$x$ lies in $W$" and "$W$ lies in $X$". One projection often has fibres that are easy to understand, and the other one answers the question. The tools are @thm:vdim-irreducible for the first projection and @thm:vdim-fibres for the second, as in @ex:vdim-incidence.

For $d \ge 1$ let $S_d$ be the space of the forms of degree $d$ in $S = k[x_0, \dots, x_{n - 1}]$. The hypersurfaces of degree $d$ in $\mathbb{P}^{n - 1}$ are given by the points $[F]$ of the projective space $\mathbb{P}(S_d)$ of dimension $\binom{n - 1 + d}{d} - 1$. We allow all nonzero forms, also those with multiple factors.

::: proposition prop:grsm-incidence (Two incidence varieties)
Let $0 < r < n$ and $d \ge 1$.

1. The set $\{ (x, W) \in \mathbb{P}^{n - 1} \times \mathrm{Gr}(r, n) : x \in W \}$ is closed and irreducible, of dimension $r(n - r) + r - 1$.
2. The set $\{ (W, [F]) \in \mathrm{Gr}(r, n) \times \mathbb{P}(S_d) : F = 0 \text{ on } W \}$ is closed and irreducible, of dimension
$$ r(n - r) + \dim \mathbb{P}(S_d) - \binom{r - 1 + d}{d} . $$ {#eq:grsm-incidence-dim}
:::

::: proof
We prove part 1. Part 2 is @exr:grsm-incidence.

Let $x = [w]$, and let $\omega$ be the wedge of a basis of $W$. Then $w \in W$ if and only if $w \wedge \omega = 0$ (@cor:wedge-span). The coordinates of $w \wedge \omega$ are bihomogeneous of degree $(1, 1)$ in the coordinates of $w$ and the $p_I(W)$. So the set is closed (@prop:mrat-product). It is a projective variety.

Now take the projection to $\mathrm{Gr}(r, n)$. The fibre over $W$ is the linear subspace $\mathbb{P}(W)$ of $\mathbb{P}^{n - 1}$. It is irreducible of dimension $r - 1$, and it is never empty. The variety $\mathrm{Gr}(r, n)$ is irreducible of dimension $r(n - r)$ by @prop:grsm-charts. So @thm:vdim-irreducible gives the claim.
:::

In part 2 the number $\binom{r - 1 + d}{d}$ is the number of conditions: this is the dimension of the space of the forms of degree $d$ on $W$. For $r = 1$ there is one condition, "$F$ is $0$ at the point $W$". For a line there are $d + 1$ conditions. This is natural, since a form of degree $d$ in two variables with $d + 1$ zeros is $0$.

## Lines that meet a variety

::: proposition prop:grsm-meeting (Lines that meet a variety)
Let $X \subsetneq \mathbb{P}^{n - 1}$ be an irreducible projective variety of dimension $m$, with $n \ge 3$. The set of the lines that meet $X$ is a closed irreducible subset of $\mathrm{Gr}(2, n)$ of dimension $m + n - 2$.
:::

::: proof
Let $I_X$ be the set of the pairs $(x, L)$ with $x \in X \cap L$. By part 1 of @prop:grsm-incidence it is a projective variety. The fibre over a point $x = [w]$ of $X$ is the set of all lines through $x$. These are the points $[w \wedge v]$, and they form a linear subspace of the Plücker space, of dimension $n - 2$. So $I_X$ is irreducible of dimension $m + n - 2$ by @thm:vdim-irreducible.

The set in question is the image $Z$ of $I_X$ in $\mathrm{Gr}(2, n)$. So it is closed (@cor:mrat-image) and irreducible. For its dimension choose a point $q \notin X$, a point $x \in X$ and the line $L$ through $q$ and $x$. The set $X \cap L$ is a closed subset of $L$. It is not $L$ and not empty, so it is finite. Hence the fibre of $I_X \to Z$ over $L$ has dimension $0$. By part 1 of @thm:vdim-fibres, $0 \ge \dim I_X - \dim Z$. Since $\dim Z \le \dim I_X$, the two dimensions are equal.
:::

For a point in $\mathbb{P}^3$ we get the plane $\Pi_x$, of dimension $2$. For a line in $\mathbb{P}^3$ we get dimension $3$, in agreement with the hyperplane section of @sec:grsm-klein. For a curve the dimension is $3$ too, so it was right to expect one condition. @exr:grsm-chow shows that there is one equation, and its degree is the number of points in which a general plane meets the curve. All lines meet a surface in $\mathbb{P}^3$: the dimension is $2 + 2 = 4$.

## Flags

A point on a line in a plane is a *flag* in $\mathbb{P}^3$. In A2 a flag has a subspace of every dimension, and we call this a *full flag*. Here a flag is a chain of subspaces of any given dimensions.

::: definition def:grsm-flag (Flag variety)
Let $0 < r_1 < r_2 < \dots < r_m < n$. The **flag variety** $\mathrm{Fl}(r_1, \dots, r_m; n)$ is the set of the chains
$$ W_1 \subset W_2 \subset \dots \subset W_m \subset k^n , \qquad \dim W_i = r_i , $$
as a subset of $\mathrm{Gr}(r_1, n) \times \dots \times \mathrm{Gr}(r_m, n)$.
:::

This set is closed, so it is a projective variety. To see it, let $\omega$ be the wedge of a basis of $W_2$. The condition $W_1 \subset W_2$ says that $w \wedge \omega = 0$ for the basis vectors $w$ of $W_1$. On a chart $G_I$ of $\mathrm{Gr}(r_1, n)$ these vectors are the rows of the matrix $X$ of @prop:grsm-charts. So the condition is given by polynomials in the coordinates of the chart and in $\omega$, linear in $\omega$. By @prop:mrat-product this is a closed set over each chart. The charts are an open cover, so the condition is closed. The conditions for the other steps are the same.

::: example ex:grsm-flags (A point, a line and a plane)
The incidence variety $I$ of @fig:grsm-incidence is $\mathrm{Fl}(1, 2; 4)$. The variety $\mathrm{Fl}(1, 2, 3; 4)$ of all full flags in $\mathbb{P}^3$ maps to $\mathbb{P}^3$ by the point. The lines through this point form a $\mathbb{P}^2$, and the planes that contain a given line form a $\mathbb{P}^1$. So the dimension is $3 + 2 + 1 = 6$.

Over the field $\mathbb{F}_2$ there are $15$ points, $7$ lines through each point and $3$ planes through each line. This gives $15 \cdot 7 \cdot 3 = 315$ flags. If we count from the lines, there are $3$ points on each line and $3$ planes through it. So the number of the lines is $315/9 = 35$.
:::

@exr:grsm-full-flags treats full flags in $k^n$.

::: check chk:grsm-incidence
1. What is the dimension of the variety of the pairs $(x, h)$ of a point $x$ and a plane $h$ in $\mathbb{P}^3$ with $x \in h$? Compute it with both projections.
2. How many conditions is it for a surface of degree $d$ in $\mathbb{P}^3$ to contain a given plane? Compare with the dimension of the space of the forms of degree $d - 1$.
3. Let $C$ and $C'$ be two disjoint curves in $\mathbb{P}^3$. Which dimension do you expect for the set of the lines that meet both? Prove it for two skew lines.
:::
