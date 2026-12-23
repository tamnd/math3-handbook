---
title: A canonical homology basis
---

The group $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$ does not say which cycles cross each other. The cup product of G5 carries this information. This section moves it to cycles, chooses a basis with the simplest table of crossings, and finds such a basis on each surface $y^2 = h(x)$.

## Intersection numbers

Let $X$ be a compact Riemann surface of genus $g$ with the orientation of its complex structure, and let $[X] \in H_2(X, \mathbb{Z})$ be the fundamental class (@def:pdual-fundamental-class). For closed real $1$-forms $\theta$ and $\eta$ on $X$,
$$ \int_X \theta \wedge \eta = \langle [\theta] \smile [\eta] , [X] \rangle . $$ {#eq:ajac-wedge-cup}
It is a standard fact that the positively oriented triangles of a smooth triangulation of $X$ have a sum that represents $[X]$. So the pairing of the class of a $2$-form with $[X]$ is its integral over $X$, and de Rham's theorem (@thm:drc-de-rham) turns the wedge product into the cup product.

By Poincaré duality (@thm:pdual-closed) each class $c \in H_1(X, \mathbb{Z})$ is $\xi_c \frown [X]$ for exactly one $\xi_c \in H^1(X; \mathbb{Z})$. We define the *intersection number* of two classes $a, b \in H_1(X, \mathbb{Z})$ by the intersection form of @def:pdual-intersection-form,
$$ a \cdot b = \langle \xi_a \smile \xi_b , [X] \rangle \in \mathbb{Z} . $$ {#eq:ajac-intersection-number}
Let $\eta_c$ be a closed real form in the class of $\xi_c$ in $H^1(X; \mathbb{R})$. For each closed form $\theta$, the rule $\langle \theta, \xi_c \frown [X] \rangle = \langle \xi_c \smile \theta, [X] \rangle$ (@prop:pdual-cap-cup) and @eq:ajac-wedge-cup give
$$ \int_c \theta = \int_X \eta_c \wedge \theta , \qquad \text{so} \qquad a \cdot b = \int_X \eta_a \wedge \eta_b = \int_a \eta_b . $$ {#eq:ajac-dual-form}
The first formula fixes $\eta_c$ up to an exact form, by @prop:drc-poincare-duality. It also holds for complex closed $\theta$, by linearity.

::: proposition prop:ajac-intersection (Intersection numbers) {lean="none: Mathlib has singular homology but no intersection pairing on the first homology of a surface"}
Let $X$ be a compact Riemann surface of genus $g \geq 1$.

1. The number $a \cdot b$ is bilinear in $a, b \in H_1(X, \mathbb{Z})$, and $b \cdot a = - a \cdot b$.
2. If $2g$ classes $c_1, \dots, c_{2g}$ have $\det(c_i \cdot c_j) = \pm 1$, they form a basis of $H_1(X, \mathbb{Z})$.
3. Let $\varphi \colon X \to M_g$ be a homeomorphism onto the surface of the word $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$, and let $a_i, b_i \in H_1(X, \mathbb{Z})$ be the classes that $\varphi$ sends to the loops $a_i, b_i$. If $\varphi_*[X] = [M_g]$, then
$$ a_i \cdot b_j = \delta_{ij} , \qquad a_i \cdot a_j = b_i \cdot b_j = 0 \qquad (1 \leq i, j \leq g) . $$ {#eq:ajac-canonical-table}
If $\varphi_*[X] = - [M_g]$, the same holds after $a_i$ and $b_i$ are exchanged for each $i$.
:::

::: proof
1. The map $c \mapsto \xi_c$ is linear, and $\int_X \eta_a \wedge \eta_b = - \int_X \eta_b \wedge \eta_a$.

2. The group $H^1(X; \mathbb{Z}) \cong \operatorname{Hom}(H_1(X, \mathbb{Z}), \mathbb{Z})$ has no torsion. By @thm:pdual-pairing the matrix $J$ of the numbers $a \cdot b$ in a basis of $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$ has the determinant $\pm 1$. Write the $c_i$ in this basis as the columns of an integer matrix $C$. Then $\det(C^{\mathsf T} J C) = \pm 1$, so $(\det C)^2 = 1$ and $C$ is invertible over $\mathbb{Z}$.

3. Let $\alpha_i, \beta_i \in H^1(X; \mathbb{Z})$ be dual to the classes $a_i, b_i$. Suppose first that $\varphi_*[X] = [M_g]$. By @prop:cup-surfaces, $\langle \alpha_i \smile \beta_j, [X] \rangle = \delta_{ij} = - \langle \beta_j \smile \alpha_i, [X] \rangle$, and the products of two $\alpha$ or of two $\beta$ are $0$. So $\langle - \beta_i \smile \alpha_j , [X] \rangle = \delta_{ij}$ and $\langle - \beta_i \smile \beta_j, [X] \rangle = 0$. This says that $\alpha_j$ and $\beta_j$ have the values $\delta_{ij}$ and $0$ on $- \beta_i \frown [X]$, so this class is $a_i$ and $\xi_{a_i} = - \beta_i$. In the same way $\xi_{b_i} = \alpha_i$. Now $a_i \cdot b_j = \langle - \beta_i \smile \alpha_j , [X] \rangle = \delta_{ij}$, and the other products are $0$. If $\varphi_*[X] = - [M_g]$, all numbers change their sign, so $b_i \cdot a_j = \delta_{ij}$, and the exchange gives the table.
:::

::: definition def:ajac-canonical-basis (Canonical homology basis) {lean="none: the definition uses the intersection pairing and the genus of a surface, which Mathlib does not have"}
A **canonical homology basis** of a compact Riemann surface $X$ of genus $g$ is a basis $a_1, b_1, \dots, a_g, b_g$ of $H_1(X, \mathbb{Z})$ with the intersection numbers @eq:ajac-canonical-table.
:::

Such a basis exists for each $X$. For $g \geq 1$ this is part 3, since $X$ is homeomorphic to $M_g$ by @def:rsurf-genus. For $g = 0$ the basis is empty. It is not unique. For $g = 1$ the classes $a' = p a + q b$ and $b' = r a + s b$ have $a' \cdot b' = ps - qr$, so they form a canonical basis exactly when $ps - qr = 1$. @fig:ajac-polygon shows the polygon, and @fig:ajac-cycles the four curves on a surface of genus $2$.

::: figure fig:ajac-polygon {fig=g6-ajac-polygon width=0.5}
The octagon with the word $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$, read counterclockwise from the lowest vertex on the left. Sides of one colour are glued so that the arrows match. All corners become one point. The four loops through it form a canonical basis of the surface of genus $2$, with the orientation of the plane.
:::

::: figure fig:ajac-cycles {fig=g6-ajac-cycles width=0.85}
Curves for a canonical basis on a surface of genus $2$ in space. The curve $a_i$ (solid) goes around the hole number $i$ on the near side, and $b_i$ (dashed) goes through the hole. The dotted part of $b_i$ is on the far side, so $a_i$ and $b_i$ cross in one point, and curves of different handles do not meet.
:::

## Crossings of curves

Intersection numbers count crossings. We need only the simplest case. Let $\psi \colon \{ 1/R < |w| < R \} \to N$ be an orientation preserving diffeomorphism of an annulus onto an open set $N \subset X$, and let $c$ be the closed path $\psi(e^{i \varphi})$ with $0 \leq \varphi \leq 2 \pi$. The part $|w| < 1$ of $N$ is on the left of $c$, and the part $|w| > 1$ is on the right.

::: lemma lem:ajac-crossing (One crossing) {lean="none: Mathlib has singular homology but no intersection pairing on the first homology of a surface"}
Let $c'$ be a closed path on $X$. If $c'$ does not meet $c$, then $c' \cdot c = 0$. If $c'$ meets $c$ exactly once and goes there from the left side of $c$ to the right side, then $c' \cdot c = 1$.
:::

::: proof
Let $\rho$ be a smooth function on $N$ that depends only on $|w|$, with $\rho = 1$ for $|w| \leq 1 - \varepsilon$ and $\rho = 0$ for $|w| \geq 1 + \varepsilon$. The form $- d\rho$, extended by $0$, is a closed form $\eta$ on $X$. For a closed form $\theta$, Stokes's theorem on the ring between $|w| = 1 - \varepsilon$ and $|w| = 1 + \varepsilon$ gives
$$ \int_X \eta \wedge \theta = - \int_N d(\rho \theta) = \int_{|w| = 1 - \varepsilon} \theta = \int_c \theta . $$
The inner circle has a minus sign in the boundary of the ring, and the two minus signs cancel. The last step is Stokes's theorem @eq:sdf-stokes on the ring $1 - \varepsilon \leq |w| \leq 1$, where $d\theta = 0$. So $\eta$ is a form $\eta_c$ of @eq:ajac-dual-form, and $c' \cdot c = \int_{c'} \eta$. If $c'$ does not meet $c$, choose $\varepsilon$ so small that $c'$ does not meet the ring. The integral is $0$. In the other case, a short piece of $c'$ around the crossing stays in $N$, and the rest of $c'$ has a positive distance from $c$. For small $\varepsilon$ only the short piece meets the ring. On it $\rho$ goes from $1$ to $0$, so $\int_{c'} \eta = -(0 - 1) = 1$.
:::

On the torus $\mathbb{C}/(\mathbb{Z} + i \mathbb{Z})$ let $a$ be the path $t \mapsto [t]$ and $b$ the path $t \mapsto [it]$. The path $a$ goes from the left side of $b$ to the right side, so $a \cdot b = 1$. In general $a \cdot b = 1$ for one crossing if the directions of $a$ and $b$ there, in this order, form a positive frame.

## A basis on $y^2 = h(x)$

Let $h$ be a monic polynomial with distinct roots and degree $N = 2g + 1$ or $N = 2g + 2$, where $g \geq 1$. Let $X$ be the compact surface $y^2 = h(x)$ of genus $g$. Number the roots $e_1, \dots, e_N$ so that the segments $[e_k, e_{k+1}]$ with $1 \leq k \leq 2g$ contain no other root and meet only in common endpoints. This is possible: order the roots by the real part, and roots with equal real part by the imaginary part.

Put $m_k = \frac{1}{2}(e_k + e_{k+1})$, $r_k = \frac{1}{2}(e_{k+1} - e_k)$ and $h(x) = (x - e_k)(x - e_{k+1}) \, q_k(x)$. The polynomial $q_k$ has no zero on the segment, so there it has a continuous square root $s_k$, unique up to the sign. Consider the closed path
$$ c_k \colon \quad x = m_k + r_k \cos \varphi , \qquad y = i \, r_k \sin \varphi \; s_k(x) , \qquad 0 \leq \varphi \leq 2 \pi . $$ {#eq:ajac-circle}
It lies on $X$, since $(x - e_k)(x - e_{k+1}) = r_k^2 (\cos^2 \varphi - 1)$. It goes over the segment from $e_{k+1}$ to $e_k$ on one sheet and returns on the other.

::: proposition prop:ajac-hyperelliptic-basis (A canonical basis on $y^2 = h(x)$) {lean="none: the statement uses a canonical homology basis and the charts of y² = h(x), which Mathlib does not have"}
The signs of the roots $s_1, \dots, s_{2g}$ can be chosen so that $c_k \cdot c_{k+1} = 1$ for $1 \leq k < 2g$. Then the classes $a_j = c_1 + c_3 + \dots + c_{2j - 1}$ and $b_j = c_{2j}$ with $1 \leq j \leq g$ form a canonical homology basis of $X$.
:::

::: proof
*The curves.* For $R > 1$ close to $1$, the formulas $x = m_k + \frac{1}{2} r_k (w + w^{-1})$ and $y = \frac{1}{2} r_k (w - w^{-1}) \, s_k(x)$ define a holomorphic map from $1/R < |w| < R$ to $X$, since the image of $x$ is a thin ellipse around the segment. The map is injective: $w$ and $w^{-1}$ have the same $x$ and opposite values of $y$. So it is biholomorphic onto an open set, and $c_k$ is the image of $w = e^{i \varphi}$. With $- s_k$ in place of $s_k$ we get the point of the angle $- \varphi$, so $c_k$ runs backwards and its class changes the sign.

*The crossings.* If $|j - k| \geq 2$, the segments are disjoint and $c_j \cdot c_k = 0$. The curves $c_k$ and $c_{k+1}$ meet only in the point $(e_{k+1}, 0)$, where $y$ is a chart. There $c_k$ passes for $\varphi = 0$ with $dy/d\varphi = u$, and $c_{k+1}$ passes for $\varphi = \pi$ with $dy/d\varphi = v$, where
$$ u = i \, r_k \, s_k(e_{k+1}) , \qquad v = - i \, r_{k+1} \, s_{k+1}(e_{k+1}) . $$ {#eq:ajac-directions}
Near this point $x - e_{k+1} = y^2/h'(e_{k+1}) + \cdots$. If $u/v$ were real, then $u^2/v^2 > 0$, and both segments would start from $e_{k+1}$ in the same direction. This is excluded. So the curves cross, and $c_k \cdot c_{k+1} = \pm 1$ by @lem:ajac-crossing. The sign is $+$ exactly when $\operatorname{Im}(\bar u v) > 0$. Choose $s_1$ freely, and then the signs of $s_2, \dots, s_{2g}$ one after the other.

*The table.* The classes $b_i$ and $b_j$ have $b_i \cdot b_j = 0$, and so have $a_i$ and $a_j$, since all indices have the same parity. In $a_j \cdot b_i$ only the terms $c_{2i - 1} \cdot c_{2i} = 1$ and $c_{2i + 1} \cdot c_{2i} = -1$ can occur. For $j < i$ neither occurs, for $j = i$ only the first, and for $j > i$ both. So $a_j \cdot b_i = \delta_{ij}$. The matrix of these $2g$ classes has determinant $1$, and they form a basis by part 2 of @prop:ajac-intersection.
:::

@fig:ajac-hyperelliptic-basis shows the curves for $y^2 = x^5 - 1$ with $e_k = \zeta^{k - 1}$, where the four segments are sides of a regular pentagon. The basis is $a_1 = c_1$, $b_1 = c_2$, $a_2 = c_1 + c_3$ and $b_2 = c_4$. With $c_3$ in place of $a_2$ it is not canonical, since $c_3 \cdot c_2 = -1$.

::: figure fig:ajac-hyperelliptic-basis {fig=g6-ajac-hyperelliptic-basis width=0.95}
The curves $c_1, \dots, c_4$ on $y^2 = x^5 - 1$. (a) In the $x$-plane each $c_k$ lies over the segment $[\zeta^{k-1}, \zeta^k]$. The loops are drawn a little away from the segments, solid on one sheet and dashed on the other. (b) Near the ramification point $(\zeta, 0)$, in the chart $y$, the curves $c_1$ and $c_2$ cross once, and $c_1 \cdot c_2 = 1$.
:::

::: check chk:ajac-homology-basis
1. Let $a, b$ be the canonical basis of the square torus above. Find $(2a + b) \cdot (a + b)$. Do these two classes form a basis?
2. In @lem:ajac-crossing, find $c' \cdot c$ if $c'$ meets $c$ twice, first from left to right and then from right to left.
3. For $g = 3$, write the canonical basis of @prop:ajac-hyperelliptic-basis with $c_1, \dots, c_6$, and compute $a_3 \cdot b_2$.
:::
