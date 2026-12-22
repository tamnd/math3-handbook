---
title: Symmetry
---

A sphere looks the same from each of its points, and in each direction. A cylinder looks the same from each point, but around it and along it are different directions.

::: definition def:rmet-homogeneous (Homogeneous and isotropic manifolds)
A Riemannian manifold $M$ is a **homogeneous Riemannian manifold** if for all $p, q \in M$ there is an isometry $\varphi$ of $M$ with $\varphi(p) = q$. It is an **isotropic Riemannian manifold** if for each $p \in M$ and all unit vectors $u, v \in T_pM$ there is an isometry $\varphi$ with $\varphi(p) = p$ and $d\varphi_p u = v$.
:::

On a homogeneous manifold it is enough to compute at one point.

::: proposition prop:rmet-models-symmetric (The models are homogeneous and isotropic)
Let $M$ be $\mathbb{R}^n$, $S^n$ or $\mathbb{H}^n$. For any two points $p, q \in M$ and any orthonormal bases $(u_i)$ of $T_pM$ and $(v_i)$ of $T_qM$ there is an isometry $\varphi$ with $\varphi(p) = q$ and $d\varphi_p u_i = v_i$ for each $i$.
:::

::: proof
It suffices to take one fixed point $p$ and one fixed basis $(u_i)$, since we can compose with an inverse. For $\mathbb{R}^n$ take $p = 0$ and the standard basis. The map $x \mapsto Ax + q$, where $A$ has the columns $v_i$, is an isometry.

For $S^n$ take $p = e_{n+1}$ and $u_i = e_i$. The matrix $A$ with the columns $v_1, \dots, v_n, q$ is orthogonal, since $T_qS^n = q^\perp$. So $x \mapsto Ax$ is an isometry of $S^n$.

For $\mathbb{H}^n$ take the same $p$, $u_i$ and $A$. The columns satisfy $\langle v_i, v_j \rangle_{\mathrm{L}} = \delta_{ij}$, $\langle v_i, q \rangle_{\mathrm{L}} = 0$ and $\langle q, q \rangle_{\mathrm{L}} = -1$. So $A$ keeps $\langle \cdot, \cdot \rangle_{\mathrm{L}}$ and maps the hyperboloid to itself. It maps the upper sheet, which is connected, into the sheet of $Ae_{n+1} = q$, the upper one. The same holds for $A^{-1}$. So $A$ gives an isometry of $\mathbb{H}^n$.
:::

::: example ex:rmet-hyperbolic-distance (The distance in hyperbolic space)
For $x, y \in \mathbb{H}^n$ we have $\cosh d(x, y) = -\langle x, y \rangle_{\mathrm{L}}$. The isometries $A$ of the last proof keep both sides, so we may take $x = e_{n+1}$. Then $y = (\sinh r \, \omega, \cosh r)$ with $r = d(x, y)$ by @eq:rmet-hyperbolic-polar, and $-\langle x, y \rangle_{\mathrm{L}} = \cosh r$.

Let $x$ and $y$ correspond to the points $a, b$ of the ball. By @eq:rmet-sigma-inverse,
$$ -\langle x, y \rangle_{\mathrm{L}} = \frac{(1 + |a|^2)(1 + |b|^2) - 4 a \cdot b}{(1 - |a|^2)(1 - |b|^2)} = 1 + \frac{2 |a - b|^2}{(1 - |a|^2)(1 - |b|^2)} . $$
Let $p = \kappa(a)$ and $q = \kappa(b)$. By squaring we see that $|\iota(z) - \iota(w)| = \frac{2|z - w|}{|z| |w|}$, so $|p - q| = \frac{2|a - b|}{|a + e| |b + e|}$. With the heights @eq:rmet-kappa-height we get in the half-space
$$ d(p, q) = \operatorname{arcosh} \Big( 1 + \frac{|p - q|^2}{2 p_n q_n} \Big) . $$ {#eq:rmet-half-space-distance}
For $p = (-1, 1)$ and $q = (1, 1)$ this is $\operatorname{arcosh} 3 = 1.76275$.
:::

A flat torus $\mathbb{R}^n/\Lambda$ with $n \ge 2$ is homogeneous, by the translations, but not isotropic. An isometry that fixes $q(0)$ has there the differential $A \in O(n)$ with $A\Lambda = \Lambda$, by the proof of @prop:rmet-flat-tori. Only finitely many such $A$ exist, since $\Lambda$ has only finitely many vectors as long as the $v_i$.

## Metrics on Lie groups

Let $G$ be a Lie group with the unit $e$. A metric on $G$ is left-invariant if all left translations $L_g$ are isometries. Each inner product $\langle \cdot, \cdot \rangle_e$ on $T_eG$ gives exactly one, with $\langle X, Y \rangle_g = \langle d(L_{g^{-1}})_g X, d(L_{g^{-1}})_g Y \rangle_e$ for $X, Y \in T_gG$. It is smooth, since its components in a frame of left-invariant fields (@prop:lgp-orientable) are constants. With such a metric $G$ is homogeneous.

::: definition def:rmet-biinvariant (Bi-invariant metric)
A **bi-invariant metric** on a Lie group is a Riemannian metric for which all left translations and all right translations are isometries.
:::

For $h \in G$ let $\operatorname{Ad}(h)$ be the differential at $e$ of the map $x \mapsto hxh^{-1}$. It is a linear map of $T_eG$, smooth in $h$, and $\operatorname{Ad}(gh) = \operatorname{Ad}(g)\operatorname{Ad}(h)$. Since $R_h(x) = xh = h(h^{-1}xh)$, we have $d(R_h)_e = d(L_h)_e \circ \operatorname{Ad}(h^{-1})$. Right translations commute with left translations. So for a left-invariant metric all $R_h$ are isometries exactly if they are isometries at the point $e$, that is, if
$$ \langle \operatorname{Ad}(h)X, \operatorname{Ad}(h)Y \rangle_e = \langle X, Y \rangle_e \qquad \text{for all } h \in G, \ X, Y \in T_eG . $$ {#eq:rmet-ad-invariant}

::: proposition prop:rmet-biinvariant (Compact groups have a bi-invariant metric)
Each compact Lie group $G$ has a bi-invariant metric.
:::

::: proof
First we need an integral that right translations keep. Let $v_1, \dots, v_n$ be a basis of $T_eG$, and let $F_k(g) = d(R_g)_e v_k$. As in @prop:lgp-orientable, these fields are a smooth frame, and $d(R_h) F_k(g) = F_k(gh)$. Let $\mu$ be the $n$-form with $\mu(F_1, \dots, F_n) = 1$. Then $R_h^*\mu = \mu$. Orient $G$ by $\mu$, so that $R_h$ preserves the orientation. For a smooth function $u$ the integral $\int_G u \, \mu$ of @def:stk-integral exists, since $G$ is compact, and by @thm:stk-integral-well-defined
$$ \int_G (u \circ R_h) \, \mu = \int_G R_h^*(u\mu) = \int_G u \, \mu . $$ {#eq:rmet-group-integral}

Now take the mean of any inner product $\langle \cdot, \cdot \rangle_0$ on $T_eG$ over the group:
$$ \langle X, Y \rangle_e = \int_G u_{X, Y} \, \mu , \qquad u_{X, Y}(g) = \langle \operatorname{Ad}(g)X, \operatorname{Ad}(g)Y \rangle_0 . $$
This is bilinear and symmetric. For $X \ne 0$ the function $u_{X, X}$ is positive, since $\operatorname{Ad}(g)$ is invertible, so $\langle X, X \rangle_e > 0$. For $h \in G$ we have $u_{\operatorname{Ad}(h)X, \operatorname{Ad}(h)Y}(g) = u_{X, Y}(gh)$, because $\operatorname{Ad}(g)\operatorname{Ad}(h) = \operatorname{Ad}(gh)$. By @eq:rmet-group-integral this gives @eq:rmet-ad-invariant. So the left-invariant metric with the value $\langle \cdot, \cdot \rangle_e$ at $e$ is bi-invariant.
:::

A group that is not compact can fail to have such a metric (@exr:rmet-sl2).

::: example ex:rmet-su2 (SU(2) is the unit sphere)
On the space of the complex $2 \times 2$ matrices take the inner product $\frac12 \operatorname{Re} \operatorname{tr}(X^*Y)$. Multiplication by a unitary matrix from either side keeps it. So its restriction to $SU(2)$ is a bi-invariant metric. By @eq:lgp-su2 a matrix $A$ of $SU(2)$ has the first column $(\alpha, \beta)$ with $|\alpha|^2 + |\beta|^2 = 1$, and $\frac12 \operatorname{Re} \operatorname{tr}(A^*A') = \operatorname{Re}(\bar{\alpha}\alpha' + \bar{\beta}\beta')$ is the dot product of $\mathbb{R}^4$. So $A \mapsto (\alpha, \beta)$ is an isometry from $SU(2)$ onto the unit sphere $S^3$. By @thm:lgp-su2-so3, $SO(3)$ is the quotient by $\{ 1, -1 \}$. With the metric of @prop:rmet-covering-metric it is isometric to $\mathbb{R}P^3$, and this metric is bi-invariant too.
:::

::: check chk:rmet-symmetry
1. Is the product $S^2 \times \mathbb{R}$ homogeneous?
2. Why is each left-invariant metric on a commutative Lie group bi-invariant?
3. Let $x \in \mathbb{H}^2$ have $x_3 = 2$. How far is $x$ from $(0, 0, 1)$?
:::
