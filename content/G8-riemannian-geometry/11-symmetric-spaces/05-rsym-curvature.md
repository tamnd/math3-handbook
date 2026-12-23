---
title: Curvature by brackets
---

In this section $(G, K)$ is a symmetric pair, and $M = G/K$ has a metric that $G$ keeps. We identify $T_oM$ with $\mathfrak{p}$. Each $X \in \mathfrak{g}$ gives the Killing field $X^*$ of $M$ with $X^*_x = \frac{d}{dt}|_{t = 0} \exp(tX)x$. The value $X^*_o$ is the part of $X$ in $\mathfrak{p}$. It is $\pi$-related to the right-invariant field of $X$ on $G$. So these fields reverse the bracket: $[X^*, Y^*] = -[X, Y]^*$ (@exr:lgp-right-invariant). We write $\operatorname{ad} X$ for the map $Z \mapsto [X, Z]$. Then $\mathrm{Ad}(\exp tX) = e^{t \operatorname{ad} X}$, because the derivative of $\mathrm{Ad}(\exp tX)$ at $t = 0$ is $\operatorname{ad} X$.

::: theorem thm:rsym-curvature (Geodesics and curvature)
Let $X, Y, Z \in \mathfrak{p}$.

1. If $X \ne 0$, then $\gamma(t) = \exp(tX)o$ is a geodesic, and $\exp(tX)$ acts on $M$ as the transvection $\tau_t$ along $\gamma$.
2. At the point $o$
$$ R(X, Y)Z = -[[X, Y], Z] . $$ {#eq:rsym-curvature}
:::

The formula is the same for all metrics that $G$ keeps. The sectional curvature still depends on the metric, through the inner product: for orthonormal $X, Y$ it is $-\langle [[X, Y], Y], X \rangle$.

::: proof
*Part 1.* We have $s_o(\exp(tX)x) = \exp(-tX)s_o(x)$, so $s_o$ takes the field $X^*$ to $-X^*$. It keeps $\nabla$ and is $-1$ at $o$. So for $v \in T_oM$ the vector $\nabla_v X^*$ goes to $\nabla_{-v}(-X^*) = \nabla_v X^*$ and also to $-\nabla_v X^*$. Hence
$$ \nabla X^* = 0 \quad \text{at } o, \text{ for } X \in \mathfrak{p} . $$ {#eq:rsym-parallel}
Let $c$ be the geodesic with $c'(0) = X$, and let $X'$ be the velocity field of the transvections along $c$. Both $X^*$ and $X'$ are Killing fields with the value $X$ and the derivative $0$ at $o$ (@prop:rsym-transvection). Along each geodesic from $o$ they are Jacobi fields with the same data at $o$ (@prop:jac-killing). So $X^* = X'$, and the flows agree: $\exp(tX) = \tau_t$ on $M$. In particular $\exp(tX)o = \tau_t(o) = c(t)$.

*Part 2.* Let $W$ be a vector field near $o$ and $X \in \mathfrak{p}$. Since $\nabla$ has no torsion, @eq:rsym-parallel gives $\nabla_{X^*}W = [X^*, W]$ at $o$. The flow of $Y^*$ keeps $\nabla$, so for all fields $V, W$
$$ [Y^*, \nabla_V W] = \nabla_{[Y^*, V]}W + \nabla_V [Y^*, W] $$
by @prop:vff-lie-derivative. We use both at $o$, where $[X^*, Y^*] = \nabla_{X^*}Y^* - \nabla_{Y^*}X^* = 0$:
$$ \nabla_{X^*} \nabla_{Y^*} Z^* = [X^*, \nabla_{Y^*} Z^*] = \nabla_{[X^*, Y^*]}Z^* + \nabla_{Y^*}[X^*, Z^*] = [Y^*, [X^*, Z^*]] . $$
The two sign changes of the brackets cancel, so this is $[Y, [X, Z]]^*$. Exchange $X$ and $Y$ and subtract. The term $\nabla_{[X^*, Y^*]}Z^*$ is $0$ at $o$, so
$$ R(X, Y)Z = [Y, [X, Z]] - [X, [Y, Z]] = -[[X, Y], Z] $$
by the identity of Jacobi. It lies in $\mathfrak{p}$ by @eq:rsym-brackets.
:::

::: example ex:rsym-signs (The sign on $S^2$ and $\mathbb{H}^2$)
Let $E_1, E_2, E_3$ be the basis of $\mathfrak{so}(3)$ with $[E_1, E_2] = E_3$ and its cyclic forms. For the stabilizer of a point, with the Lie algebra $\mathbb{R}E_3$, we have $\mathfrak{p} = \mathbb{R}E_1 + \mathbb{R}E_2$. For the unit sphere $E_1, E_2$ are orthonormal, and
$$ R(E_1, E_2)E_2 = -[E_3, E_2] = E_1 , \qquad K = 1 . $$
For $\mathbb{H}^2$ let $\mathrm{SL}(2, \mathbb{R})$ act on the upper half plane, with $K = \mathrm{SO}(2)$ and $o = i$. Here $\sigma(g) = (g^{\mathsf{T}})^{-1}$, so $\mathfrak{p}$ consists of the symmetric matrices of trace $0$. Let $X = \frac{1}{2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ and $Y = \frac{1}{2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. The curve $\exp(tX)i = e^t i$ has speed $1$, and $X, Y$ are orthonormal. We get $[X, Y] = \frac{1}{2}\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ and $[[X, Y], Y] = X$. So $R(X, Y)Y = -X$ and $K = -1$.
:::

::: example ex:rsym-group-curvature (Groups again)
In @ex:rsym-group-pair the element $(X, -X)$ of $\mathfrak{p}$ is the tangent vector $x = 2X$ of $U$ at $1$. For three such elements $-[[(X, -X), (Y, -Y)], (Z, -Z)]$ is $(W, -W)$ with $W = -[[X, Y], Z]$. In terms of $x, y, z$ this is
$$ R(x, y)z = -\tfrac{1}{4}[[x, y], z] , \qquad \langle R(x, y)y, x \rangle = \tfrac{1}{4}|[x, y]|^2 , $$
the formula of @exr:lcc-lie-group. The factor $\frac{1}{4}$ comes from $x = 2X$.
:::

## Totally geodesic subspaces

Which subspaces of $\mathfrak{p}$ are tangent to a totally geodesic submanifold? The curvature gives the answer.

::: definition def:rsym-triple (Lie triple system)
A subspace $\mathfrak{s} \subseteq \mathfrak{p}$ is a **Lie triple system** if $[[X, Y], Z] \in \mathfrak{s}$ for all $X, Y, Z \in \mathfrak{s}$.
:::

::: proposition prop:rsym-triple (Totally geodesic submanifolds)
1. If $N \subseteq M$ is a totally geodesic submanifold with $o \in N$, then $T_oN$ is a Lie triple system.
2. Let $\mathfrak{s}$ be a Lie triple system, and let $\exp_o$ be a diffeomorphism from $B_\rho(0)$ onto a normal ball. Then $S = \exp_o(\mathfrak{s} \cap B_\rho(0))$ is a totally geodesic submanifold with $T_oS = \mathfrak{s}$.
:::

::: proof
*Part 1.* If $\mathrm{II} = 0$, @eq:rcur-codazzi shows that $R(X, Y)Z$ is tangent to $N$ for $X, Y, Z \in T_oN$.

*Part 2.* Let $\mathfrak{h} = \mathfrak{s} + [\mathfrak{s}, \mathfrak{s}]$. By the identity of Jacobi $[[\mathfrak{s}, \mathfrak{s}], [\mathfrak{s}, \mathfrak{s}]] \subseteq [\mathfrak{s}, \mathfrak{s}]$, so $\mathfrak{h}$ is a Lie subalgebra. Let $x = ao \in S$ with $a = \exp X$, $X \in \mathfrak{s}$.

*$T_xS = da(\mathfrak{s})$.* By @prop:jac-dexp the vectors of $T_xS$ are $J(1)$ for the Jacobi fields $J$ along $\exp(tX)o$ with $J(0) = 0$ and $J'(0) \in \mathfrak{s}$. Write $J(t) = d(\exp tX)j(t)$ with $j(t) \in \mathfrak{p}$. The derivative of $\exp tX$ is the parallel transport, and it keeps $R$. So $j'' = -R(j, X)X = [[j, X], X]$. This equation maps $\mathfrak{s}$ to itself, so $j$ stays in $\mathfrak{s}$. The dimensions are equal.

*Tangent fields.* Let $Z \in \mathfrak{h}$. Then $Z^*_x = da\big((\mathrm{Ad}(a^{-1})Z)^*_o\big)$, and $\mathrm{Ad}(a^{-1})Z = e^{-\operatorname{ad} X}Z \in \mathfrak{h}$. The part in $\mathfrak{p}$ of an element of $\mathfrak{h}$ lies in $\mathfrak{s}$, because $[\mathfrak{s}, \mathfrak{s}] \subseteq \mathfrak{k}$. So $Z^*$ is tangent to $S$ at each point $x$ of $S$.

*Geodesics.* A geodesic of $M$ that is tangent to $S$ at $x$ is $a\exp(tY)o = \exp(t \, \mathrm{Ad}(a)Y)x$ with $Y \in \mathfrak{s}$. It is the integral curve through $x$ of $(\mathrm{Ad}(a)Y)^*$. This field is tangent to $S$, so the geodesic stays in $S$ for small $|t|$. Hence $S$ is totally geodesic.
:::

The proof also shows how $S$ goes on. The geodesics from $o$ in the directions of $\mathfrak{s}$ run for all times, and the pieces $aS$ fit together. The result need not be a closed subset of $M$. In the flat torus $\mathbb{R}^2/\mathbb{Z}^2$ each line in $\mathfrak{p} = \mathbb{R}^2$ is a Lie triple system, and a line with irrational slope is dense.

::: check chk:rsym-curvature
1. The metric on $\mathfrak{p}$ is multiplied by $c > 0$. What happens to $R(X, Y)Z$, and to $K$?
2. Is $\mathfrak{p}$ a Lie algebra? When is a Lie triple system a Lie subalgebra?
3. Find a plane in $\mathfrak{p}$ for $\mathbb{CP}^2$ that is not a Lie triple system. Use @eq:rcur-cpn.
:::
