---
title: Groups and submersions
---

## Bi-invariant metrics

::: proposition prop:rcur-biinvariant (Curvature of a bi-invariant metric)
Let $G$ be a Lie group with a bi-invariant metric. For orthonormal $X, Y$ in its Lie algebra
$$ K(X, Y) = \tfrac{1}{4} \, |[X, Y]|^2 . $$ {#eq:rcur-biinvariant}
:::

::: proof
By @exr:lcc-lie-group we have $R(X, Y)Y = -\frac{1}{4} [[X, Y], Y] = \frac{1}{4} [Y, [X, Y]]$. The metric is bi-invariant, so $\langle [Y, Z], X \rangle = -\langle Z, [Y, X] \rangle$, as in the proof of @prop:lcc-biinvariant. With $Z = [X, Y]$ this gives $\langle R(X, Y) Y, X \rangle = -\frac{1}{4} \langle [X, Y], [Y, X] \rangle = \frac{1}{4} |[X, Y]|^2$.
:::

So $K \ge 0$, and $K(X, Y) = 0$ exactly if $X$ and $Y$ commute. On $SU(2)$ with the metric of @ex:rmet-su2, which is the unit sphere, $K = 1$. So $|[X, Y]| = 2$ for each orthonormal pair.

## O'Neill's formula

Let $\pi \colon M \to N$ be a [[riemannian-submersion|Riemannian submersion]], and write $v = v^H + v^V$ for the horizontal and the vertical part of a vector of $M$. For a field $X$ on $N$ let $\bar{X}$ be its horizontal lift.

::: lemma lem:rcur-lifts (Lifts of fields)
Let $X, Y$ be fields on $N$, and let $V$ be a vertical field.

1. The field $[\bar{X}, V]$ is vertical.
2. $\nabla_{\bar{X}} \bar{Y} = \overline{\nabla_X Y} + \frac{1}{2} [\bar{X}, \bar{Y}]^V$.
3. The value of $[\bar{X}, \bar{Y}]^V$ at a point depends only on the values of $\bar{X}$ and $\bar{Y}$ there.
:::

::: proof
The field $\bar{X}$ is $\pi$-related to $X$, and $V$ to $0$ (@def:vff-related). So $[\bar{X}, V]$ is $\pi$-related to $[X, 0] = 0$, and $[\bar{X}, \bar{Y}]$ to $[X, Y]$. This is 1, and it shows $[\bar{X}, \bar{Y}]^H = \overline{[X, Y]}$.

For 2 use the formula of Koszul (@eq:lcc-koszul). For a third lift $\bar{Z}$ all its terms are the terms for $X, Y, Z$ on $N$, because $\langle \bar{X}, \bar{Y} \rangle = \langle X, Y \rangle \circ \pi$. So $\langle \nabla_{\bar{X}} \bar{Y}, \bar{Z} \rangle = \langle \nabla_X Y, Z \rangle \circ \pi$. For a vertical $V$ the function $\langle \bar{X}, \bar{Y} \rangle$ is constant along the fibres, and the brackets with $V$ are vertical. Only $2 \langle \nabla_{\bar{X}} \bar{Y}, V \rangle = \langle [\bar{X}, \bar{Y}], V \rangle$ remains.

For 3 let $\varphi$ be a function on $M$. Then $[\bar{X}, \varphi \bar{Y}]^V = \varphi [\bar{X}, \bar{Y}]^V + (\bar{X}\varphi) \bar{Y}^V$, and $\bar{Y}^V = 0$. So the vertical part of the bracket is linear over functions on horizontal fields.
:::

By 3 we may write $[u, v]^V$ for two horizontal vectors at a point.

::: theorem thm:rcur-oneill (O'Neill's formula)
Let $x, y$ be orthonormal vectors at a point of $N$ with the horizontal lifts $\bar{x}, \bar{y}$ to a point of $M$. Then
$$ K_N(x, y) = K_M(\bar{x}, \bar{y}) + \tfrac{3}{4} \, \big| [\bar{x}, \bar{y}]^V \big|^2 . $$ {#eq:rcur-oneill}
:::

::: proof
Extend $x, y$ to commuting fields $X, Y$ near the point. Then $A = [\bar{X}, \bar{Y}]$ is vertical. In
$$ \langle R(\bar{X}, \bar{Y}) \bar{Y}, \bar{X} \rangle = \langle \nabla_{\bar{X}} \nabla_{\bar{Y}} \bar{Y}, \bar{X} \rangle - \langle \nabla_{\bar{Y}} \nabla_{\bar{X}} \bar{Y}, \bar{X} \rangle - \langle \nabla_A \bar{Y}, \bar{X} \rangle $$
we use the lemma. The first term is $\langle \nabla_X \nabla_Y Y, X \rangle$, since $[\bar{Y}, \bar{Y}] = 0$. In the second term $\nabla_{\bar{X}} \bar{Y} = \overline{\nabla_X Y} + \frac{1}{2} A$, and $\langle \nabla_{\bar{Y}} A, \bar{X} \rangle = -\langle A, \nabla_{\bar{Y}} \bar{X} \rangle = \frac{1}{2} |A|^2$. So the second term is $-\langle \nabla_Y \nabla_X Y, X \rangle - \frac{1}{4} |A|^2$. In the third term $\nabla_A \bar{Y} = \nabla_{\bar{Y}} A + [A, \bar{Y}]$, and the bracket is vertical. So this term is $-\frac{1}{2} |A|^2$. The sum is $K_M(\bar{x}, \bar{y}) = K_N(x, y) - \frac{3}{4} |A|^2$.
:::

This is **O'Neill's formula** [@oneill1966]. A Riemannian submersion never lowers the curvature of a horizontal plane. In particular, let $G$ be a compact Lie group with a bi-invariant metric, and let $G \to N$ be a surjective Riemannian submersion. Then $N$ has $K \ge 0$ by @prop:rcur-biinvariant. Chapter 11 has many such quotients.

## Complex projective space

::: corollary cor:rcur-cpn (The curvature of $\mathbb{C}P^n$)
Give $\mathbb{C}P^n$ the metric of @def:rmet-fubini-study. Let $u, v$ be orthonormal horizontal vectors at $z \in S^{2n+1}$, and let $\langle \cdot, \cdot \rangle$ be the real inner product. The plane of their images has
$$ K = 1 + 3 \langle iu, v \rangle^2 . $$ {#eq:rcur-cpn}
For $n = 1$ this is $4$. For $n \ge 2$ it takes all values from $1$ to $4$. The metric is Einstein with $\operatorname{Ric} = 2(n+1) \, g$.
:::

::: proof
The vertical space is spanned by the unit vector $iz$. Extend $u, v$ to horizontal fields $U, V$. The derivative of $z \mapsto iz$ along $U$ is $iU$, and $\langle V, iz \rangle = 0$. So
$$ \langle [U, V], iz \rangle = \langle \bar{\nabla}_U V - \bar{\nabla}_V U, iz \rangle = -\langle V, iU \rangle + \langle U, iV \rangle = -2 \langle iU, V \rangle , $$
where $\bar{\nabla}$ is the derivative in $\mathbb{C}^{n+1}$. The sphere has $K = 1$, so @eq:rcur-oneill gives $1 + \frac{3}{4} \cdot 4 \langle iu, v \rangle^2$.

The vector $iu$ is horizontal and orthogonal to $u$. For $n = 1$ the horizontal space has dimension $2$, so $v = \pm iu$. For $n \ge 2$ there is a unit horizontal vector $w$ orthogonal to $u$ and $iu$, and $v = \cos t \, iu + \sin t \, w$ gives $1 + 3 \cos^2 t$. For the Ricci curvature take an orthonormal basis $u, iu, w_1, \dots, w_{2n-2}$. The sum of the curvatures is $4 + (2n - 2)$.
:::

A complex line has $K = 4$. A real plane, with $\langle iu, v \rangle = 0$, has $K = 1$.

## The Berger spheres

::: example ex:rcur-berger (Berger spheres)
On $S^3 = SU(2)$ there are left-invariant orthonormal $1$-forms with $d\sigma^1 = -2 \sigma^2 \wedge \sigma^3$ and its cyclic copies, and $\sigma^3$ is dual to the unit field along the Hopf fibres. For $\varepsilon > 0$ let $\theta^1 = \sigma^1$, $\theta^2 = \sigma^2$, $\theta^3 = \varepsilon \sigma^3$. The metric $g_\varepsilon = \sum_i (\theta^i)^2$ multiplies the lengths of the fibres by $\varepsilon$. You can check the first structure equation for
$$ \omega^1_2 = \big( \varepsilon - \tfrac{2}{\varepsilon} \big) \theta^3 , \qquad \omega^2_3 = -\varepsilon \, \theta^1 , \qquad \omega^3_1 = -\varepsilon \, \theta^2 . $$
Then $\Omega^1_2 = (4 - 3\varepsilon^2) \, \theta^1 \wedge \theta^2$, $\Omega^2_3 = \varepsilon^2 \, \theta^2 \wedge \theta^3$ and $\Omega^3_1 = \varepsilon^2 \, \theta^3 \wedge \theta^1$. So the planes that contain the fibre direction have $K = \varepsilon^2$, and the horizontal plane has $K = 4 - 3\varepsilon^2$ (@fig:rcur-berger). For $\varepsilon < 1$ all planes have a value between these two, since a plane with the unit normal vector $\nu$ has the mean of the three values with the weights $\nu_i^2$. The base is always $S^2(\frac{1}{2})$ with $K = 4$. This agrees with @eq:rcur-oneill: $|[e_1, e_2]^V| = 2\varepsilon$, and $4 - 3\varepsilon^2 + \frac{3}{4} (2\varepsilon)^2 = 4$.
:::

::: figure fig:rcur-berger {fig=g8-rcur-berger width=1.0}
The Berger spheres. (a) The curvature $\varepsilon^2$ of the planes that contain the fibre direction, and $4 - 3\varepsilon^2$ of the horizontal plane. The band contains all sectional curvatures. (b) The scalar curvature $8 - 2\varepsilon^2$, with values from the program (dots), and the volume $2\pi^2 \varepsilon$.
:::

For $\varepsilon \to 0$ the volume goes to $0$, but all curvatures stay between $0$ and $4$.

::: check chk:rcur-groups
1. Which left-invariant planes of $SU(2) \times SU(2)$, with a bi-invariant product metric, are flat?
2. Let $\pi \colon M \to N$ be a Riemannian submersion with $K_N \le 0$. What do you know about $K_M$ on horizontal planes?
3. For which $\varepsilon$ is $\operatorname{Ric} > 0$ for $g_\varepsilon$?
:::
