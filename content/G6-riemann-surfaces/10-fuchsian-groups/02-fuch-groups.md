---
title: Fuchsian groups
---

The group of a covering $\mathbb{D} \to X$ acts without fixed points. The groups of tilings may also contain rotations of a tile, so we now allow fixed points. We work with $H$ and write
$$ \operatorname{PSL}(2, \mathbb{R}) = \operatorname{SL}(2, \mathbb{R}) / \{ \pm I \} \cong \operatorname{Aut}(H) , $$
where $\pm M$ stands for the map $z \mapsto \frac{az + b}{cz + d}$ (@prop:conf-half-plane-automorphisms). For $z = x + iy$ we shall often use
$$ \operatorname{Im}(Mz) = \frac{\operatorname{Im} z}{|cz + d|^2} . $$ {#eq:fuch-imaginary-part}

## Three types of automorphisms

By @thm:conf-types a Möbius map is parabolic, elliptic, hyperbolic or loxodromic, according to its trace. The matrices here are real, so the last type does not occur.

::: proposition prop:fuch-trace-types (Types in $H$) {lean="none: Lean proves only that the trace sorts the matrices into the elliptic, parabolic and hyperbolic types of Mathlib; the fixed points, the rotation and the normal forms are missing"}
Let $T \neq 1$ in $\operatorname{PSL}(2, \mathbb{R})$ have the trace $\pm \tau$.

1. If $|\tau| < 2$, then $T$ is elliptic. It has exactly one fixed point $p$ in $H$, and in a disc coordinate $w$ with $w(p) = 0$ it is a rotation $w \mapsto e^{i \theta} w$.
2. If $|\tau| = 2$, then $T$ is parabolic. It has exactly one fixed point at infinity and none in $H$, and it is conjugate in $\operatorname{PSL}(2, \mathbb{R})$ to $z \mapsto z + 1$ or to $z \mapsto z - 1$.
3. If $|\tau| > 2$, then $T$ is hyperbolic. It has exactly two fixed points at infinity and none in $H$, and it is conjugate to $z \mapsto \lambda z$ with $\lambda > 1$ and $\sqrt{\lambda} + 1/\sqrt{\lambda} = |\tau|$.
:::

::: proof
The fixed points are the solutions of $cz^2 + (d - a) z - b = 0$, with $z = \infty$ a solution if $c = 0$. The discriminant is $(d - a)^2 + 4bc = \tau^2 - 4$. So there are two conjugate fixed points, one real or infinite one, or two such.

In the first case let $w = \frac{z - p}{z - \bar{p}}$. Then $T$ becomes an automorphism of $\mathbb{D}$ that fixes $0$, so it is a rotation (@thm:conf-disc-automorphisms). In the second case an element of $\operatorname{PSL}(2, \mathbb{R})$ moves the fixed point to $\infty$. Then $T(z) = \lambda z + b$, and $\lambda = 1$, since $\infty$ is the only fixed point. A map $z \mapsto \mu z$ with $\mu > 0$ makes $b = \pm 1$. In the third case we move the fixed points to $0$ and $\infty$, exchanged by $- 1/z$ if necessary. Then $T(z) = \lambda z$ with $\lambda > 1$, and its matrix has the entries $\sqrt{\lambda}$ and $1/\sqrt{\lambda}$.
:::

For example, $z \mapsto 2z$ is hyperbolic, $z \mapsto z + 1$ is parabolic and $z \mapsto - 1/z$ is elliptic with the fixed point $i$ and $\theta = \pi$. @fig:fuch-types shows how the points move.

::: figure fig:fuch-types {fig=g6-fuch-types width=1.0}
The points $T^n(z)$ for one point $z$ in $H$. (a) Elliptic: the points are on a hyperbolic circle round the fixed point, here with $T^6 = 1$. (b) Parabolic: $T(z) = z + 1$ moves along the horizontal lines. (c) Hyperbolic: $T(z) = \frac{3}{2} z$ moves along the rays from $0$, away from $0$ and towards $\infty$.
:::

## Discrete groups

::: definition def:fuch-fuchsian (Fuchsian group)
A **Fuchsian group** is a subgroup $\Gamma$ of $\operatorname{PSL}(2, \mathbb{R})$ that is discrete: there is a neighbourhood $W$ of $\{ I, - I \}$ in $\operatorname{SL}(2, \mathbb{R}) \subset \mathbb{R}^4$ such that no $\pm M \neq 1$ in $\Gamma$ has a matrix in $W$. The fixed point in $H$ of an elliptic element of $\Gamma$ is an **elliptic point of the Fuchsian group** $\Gamma$. The number of elements of its stabilizer $\Gamma_p$ is its *order*.
:::

::: lean def:fuch-fuchsian
:::

By $C(z) = \frac{z - i}{z + i}$ the same words apply to groups of automorphisms of $\mathbb{D}$.

::: theorem thm:fuch-discrete (Discrete groups act properly discontinuously) {lean="none: Lean proves only that a discrete group acts properly discontinuously; the converse and the statements on stabilizers and discs are missing"}
Let $\Gamma$ be a subgroup of $\operatorname{PSL}(2, \mathbb{R})$. Then $\Gamma$ is discrete if and only if for each compact $K \subset H$ there are only finitely many $g \in \Gamma$ with $gK \cap K \neq \varnothing$. In this case:

1. each stabilizer $\Gamma_p$ with $p \in H$ is a finite cyclic group;
2. each $p \in H$ has arbitrarily small open discs $U$ with $gU = U$ for $g \in \Gamma_p$ and $gU \cap U = \varnothing$ for the other $g \in \Gamma$.
:::

::: proof
Let $K$ be compact, with $|z| \leq R$ and $\operatorname{Im} z \geq \varepsilon > 0$ on $K$. Let $M$ be a matrix with $z \in K$ and $Mz \in K$. By @eq:fuch-imaginary-part $|cz + d|^2 \leq R/\varepsilon$, and $|az + b| = |Mz| \, |cz + d|$ is bounded too. The imaginary parts $c \operatorname{Im} z$ and $a \operatorname{Im} z$ are bounded, so $a$ and $c$ are, and then $b$ and $d$. So all these $M$ lie in a bounded set of $\mathbb{R}^4$.

Let $\Gamma$ be discrete, and assume that infinitely many $g$ satisfy $gK \cap K \neq \varnothing$. Their matrices have a convergent sequence $M_n \to M$ with distinct $\pm M_n$, and $\det M = 1$. So $M_n^{-1} M_{n+1} \to I$, and these elements are not $1$. This is a contradiction.

Let $\Gamma$ satisfy the condition on compact sets. If $\Gamma$ is not discrete, there are infinitely many distinct $g_n \in \Gamma$ with matrices $M_n \to I$. Then $g_n i \to i$. So $g_n K$ meets $K$ for a closed disc $K$ round $i$ and all large $n$, which is a contradiction.

1. With $K = \{ p \}$ we see that $\Gamma_p$ is finite. In a disc coordinate $w$ at $p$ it is a finite group of rotations $w \mapsto \zeta w$. If it has $m$ elements, the numbers $\zeta$ are the $m$th roots of unity.
2. Let $K$ be a closed hyperbolic disc round $p$. Only finitely many $g \notin \Gamma_p$ satisfy $gK \cap K \neq \varnothing$. Take a radius $r$ below that of $K$ with $2r < d(p, gp)$ for these $g$. The open disc $U$ with this radius satisfies $gU \cap U = \varnothing$ for all $g \notin \Gamma_p$, and $\Gamma_p$ keeps it.
:::

So the elliptic points have no limit point in $H$, and each orbit is a closed set without limit points in $H$. The orbits need not be discrete at infinity. If $\Gamma$ has no elliptic elements, then part 2 says that $\Gamma$ acts by a covering space action (@def:covr-action). Conversely, let $\Gamma$ act on $H$ by a covering space action, and let $V$ be a neighbourhood of $i$ whose images are disjoint. If $\Gamma$ were not discrete, then $g_n i \in V$ for some $g_n \neq 1$. So by @thm:unfm-quotients each hyperbolic Riemann surface is a quotient $H/\Gamma$ by a Fuchsian group without elliptic elements. Section 10.6 shows that each such quotient is a Riemann surface.

## Examples

::: example ex:fuch-modular-groups (The modular group and its subgroups)
The matrices with integer entries form a discrete subset of $\mathbb{R}^4$. So the image $\Gamma(1) = \operatorname{PSL}(2, \mathbb{Z})$ of the modular group is Fuchsian, and so is each subgroup of it. For $N \geq 1$ let
$$ \Gamma_0(N) = \{ M \in \operatorname{SL}_2(\mathbb{Z}) : c \equiv 0 \bmod N \} , \qquad \Gamma(N) = \{ M \in \operatorname{SL}_2(\mathbb{Z}) : M \equiv I \bmod N \} . $$
They are groups of matrices. When they act on $H$ we use the same names for their images in $\operatorname{PSL}(2, \mathbb{Z})$. This matters for the index. The matrix $- I$ is in $\Gamma_0(N)$, so the index of $\Gamma_0(N)$ is the same for matrices and for maps. But $- I \notin \Gamma(N)$ for $N \geq 3$, so the index for maps is half of that for matrices. For a prime $p$ the group $\operatorname{SL}_2(\mathbb{F}_p)$ has $p (p^2 - 1)$ elements. It is generated by $\begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ t & 1 \end{pmatrix}$, so the reduction $\operatorname{SL}_2(\mathbb{Z}) \to \operatorname{SL}_2(\mathbb{F}_p)$ is onto. So $\Gamma(p)$ has the index $\frac{p(p^2 - 1)}{2}$ in $\operatorname{PSL}(2, \mathbb{Z})$ for $p \geq 3$, and
$$ \operatorname{PSL}(2, \mathbb{Z}) / \Gamma(7) \cong \operatorname{PSL}(2, \mathbb{F}_7) $$ {#eq:fuch-level-seven}
has $168$ elements. By @prop:fuch-trace-types an elliptic element of $\operatorname{PSL}(2, \mathbb{Z})$ has the trace $0$ or $\pm 1$. A matrix $M \equiv \pm I \bmod 7$ has the trace $\pm 2 \bmod 7$. So $\Gamma(7)$ has no elliptic elements.
:::

The octagon group of Section 10.1 is a second example. That it is discrete will follow from the tiling. In general it is hard to see from generators whether a group is discrete. For example, a rotation by an angle that is not a rational multiple of $2\pi$ generates a group that is not discrete.

::: check chk:fuch-groups
1. Which type is $z \mapsto \frac{2z + 1}{z + 1}$? Find its fixed points.
2. For which $\lambda > 0$ do $z \mapsto z + 1$ and $z \mapsto \lambda z$ generate a Fuchsian group?
3. Show that the abelian group $\{ z \mapsto z + b : b \in \mathbb{Q} \}$ is not Fuchsian.
:::
