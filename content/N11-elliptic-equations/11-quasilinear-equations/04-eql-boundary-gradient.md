---
title: The gradient at the boundary
---

## Two planes at each point

Let $u$ be a film over $U$ with the wire $g$, and let $x_0 \in \partial U$. Suppose that a plane goes through the point $(x_0, g(x_0))$ and that the whole wire lies on or below it. The plane is a film too. So by comparison the film $u$ is below the plane. If a second plane through this point is below the wire, then $u$ is caught between the two (@fig:eql-slope).

::: figure fig:eql-slope {fig=n11-eql-slope width=0.95}
Two planes at a boundary point $x_0$ of the unit disc, for the wire $g = x_1^2$. (a) A cut through the disc from $x_0 = (1, 0)$ along the $x_1$-axis, with the solution $u$ of $\Delta u = 0$ between the graphs of $l^-$ and $l^+$. (b) The wire over the circle, unrolled, for $x_0$ at the angle $\theta_0 = \frac\pi3$. Both functions $l^\pm$ touch $g$ at $\theta_0$.
:::

::: definition def:eql-bounded-slope (Bounded slope condition)
A function $g \colon \partial U \to \mathbb{R}$ satisfies the **bounded slope condition** with the constant $K$ if for each $x_0 \in \partial U$ there are affine functions $l^-$ and $l^+$ with
$$ l^\pm(x_0) = g(x_0) , \qquad l^- \le g \le l^+ \ \text{ on } \partial U , \qquad |\nabla l^\pm| \le K . $$ {#eq:eql-bounded-slope}
:::

::: proposition prop:eql-boundary-gradient (Boundary gradient estimate)
Let $g$ satisfy the bounded slope condition with the constant $K$. Let $u \in C^2(U) \cap C(\bar U)$ with $Qu = 0$ in $U$ and $u = g$ on $\partial U$, for some $Q$ as in @def:eql-quasilinear. Then
$$ |u(x) - u(x_0)| \le K \, |x - x_0| \qquad \text{for all } x \in \bar U , \ x_0 \in \partial U . $$ {#eq:eql-boundary-gradient}
:::

::: proof
Affine functions solve the equation. By @thm:eql-comparison $l^- \le u \le l^+$ in $\bar U$, and all three are equal at $x_0$. So $|u(x) - u(x_0)| \le K |x - x_0|$.
:::

An inequality of this kind is a **boundary gradient estimate**. It is the only step in which the domain matters. The constant $K$ is the same for every equation $Q$, since planes solve all of them.

## Domains that are curved outward

When does a function satisfy the condition? Let $x_0$ and two other boundary points lie on one line, for example on a side of a square. On this side $l^- \le g \le l^+$, with equality at the inner point $x_0$. Two affine functions on a segment that are ordered and meet at an inner point are equal. So $g$ must be affine on the side. Hence the boundary must not contain segments. It must also not be curved inward: if $x_0$ is a mean value $\sum t_i x_i$ of other boundary points with $t_i > 0$, then $g(x_0) = \sum t_i \, g(x_i)$. The next condition excludes both, with a number.

::: definition def:eql-uniformly-convex (Uniformly convex domains)
A bounded open convex set $U \subset \mathbb{R}^n$ is a **uniformly convex domain** with the radius $R$ if for each $x_0 \in \partial U$ there is a ball of radius $R$ that contains $U$ and has $x_0$ on its boundary.
:::

If $x_0 - R \nu$ is the center of the ball, with a unit vector $\nu$, then $|x - x_0 + R \nu|^2 \le R^2$ for $x \in \bar U$. This means
$$ |x - x_0|^2 \le 2R \, (x_0 - x) \cdot \nu \qquad \text{for all } x \in \bar U . $$ {#eq:eql-ball}
So $U$ lies on one side of the plane through $x_0$ orthogonal to $\nu$, and it moves away from this plane at least like a parabola. A ball of radius $R$ is uniformly convex with this $R$. An ellipse with the half-axes $a \ge b$ has the radius $\frac{a^2}{b}$, its largest radius of curvature: in the plane a smooth curve whose curvature is at least $\frac1R$ bounds such a domain (@exr:eql-curvature).

::: lemma lem:eql-bounded-slope (Smooth functions on uniformly convex domains)
Let $U$ be uniformly convex with the radius $R$ and let $g \in C^2(\bar U)$. Then $g$ satisfies the bounded slope condition with
$$ K = \sup_U |\nabla g| + R \, \sup_U |D^2 g| . $$ {#eq:eql-slope-constant}
:::

::: proof
Let $x_0 \in \partial U$, let $\nu$ be as in @eq:eql-ball, and let $k = R \sup |D^2 g|$. Define
$$ l^\pm(x) = g(x_0) + \nabla g(x_0) \cdot (x - x_0) \pm k \, (x_0 - x) \cdot \nu . $$
Let $x \in \bar U$. The segment from $x_0$ to $x$ lies in $\bar U$. By Taylor's formula and @eq:eql-ball
$$ \big| g(x) - g(x_0) - \nabla g(x_0) \cdot (x - x_0) \big| \le \tfrac12 \sup |D^2 g| \, |x - x_0|^2 \le k \, (x_0 - x) \cdot \nu . $$
This is $l^- \le g \le l^+$. The slopes of $l^\pm$ are at most $|\nabla g(x_0)| + k$.
:::

::: example ex:eql-disc-slope (The wire $x_1^2$ over the disc)
Let $U$ be the unit disc and $g(x) = x_1^2$. In @eq:eql-slope-constant $R = 1$, $\sup |\nabla g| = 2$ and $\sup |D^2 g| = 2$. So $K = 4$. Now let us find the best planes. Let $x_0 = (\cos \theta_0, \sin \theta_0)$ and let $x$ be the point of the circle with the angle $\theta_0 + s$. The slope of $l^\pm$ along the circle at $x_0$ must be that of $g$, which is $-\sin 2\theta_0$. So
$$ l^+(x) = \cos^2 \theta_0 - \sin 2\theta_0 \, \sin s + k \, (1 - \cos s) $$
with a number $k$, and $1 - \cos s = (x_0 - x) \cdot x_0$. From $g(x) - g(x_0) = - \cos 2\theta_0 \sin^2 s - \sin 2\theta_0 \sin s \cos s$ we see that $l^+ \ge g$ on the circle if and only if $k \ge - \cos 2\theta_0 - \cos (2 \theta_0 + s)$ for all $s \ne 0$. The least such number is $k = 1 - \cos 2\theta_0$. Then
$$ |\nabla l^+|^2 = \sin^2 2\theta_0 + (1 - \cos 2\theta_0)^2 = 4 \sin^2 \theta_0 , $$
and in the same way the best $l^-$ has the slope $2 |\cos \theta_0|$. So the condition holds with $K = 2$, and no smaller number will do. The lemma is not sharp, but its constant needs no computation.
:::

::: pitfall
The boundary gradient estimate bounds $u(x) - u(x_0)$ for *boundary* points $x_0$. It does not say that $|\nabla u| \le K$ inside. For harmonic functions this follows from the maximum principle, because each $\partial_k u$ is harmonic. Here $\partial_k u$ solves a linear equation too, but one whose ellipticity depends on the bound that we want. The next section finds a way without this equation.
:::

::: check chk:eql-boundary-gradient
1. Let $g$ be affine. Which $K$ does the bounded slope condition need, on any domain?
2. Is a square a uniformly convex domain? Is the half-disc?
3. Let $U$ be uniformly convex with the radius $R$. Show that it is contained in a ball of radius $R$, and that it is uniformly convex with each larger radius.
4. Does the function $g = |x_1|$ on the unit circle satisfy the bounded slope condition?
:::
