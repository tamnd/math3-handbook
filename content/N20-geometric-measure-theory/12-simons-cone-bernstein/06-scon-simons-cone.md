---
title: The cone of Simons has least area
---

Let $n = 2k + 2$, and let

$$ E = \{ (x, y) \in \mathbb{R}^{k+1} \times \mathbb{R}^{k+1} : \lvert x \rvert < \lvert y \rvert \} . $$ {#eq:scon-simons-set}

The boundary of $E$ is the **Simons cone** $\{ \lvert x \rvert = \lvert y \rvert \}$ over $S^k \times S^k$. Simons showed in 1968 that it is stable for $k = 3$. Bombieri, De Giorgi and Giusti proved one year later that it has least area [@bombieri1969]. We give the proof of De Philippis and Paolini [@dephilippispaolini2009], which needs one explicit vector field.

## A field with a sign

To compare areas we use the divergence theorem. Suppose that $\xi$ is a field of unit vectors that is equal to the outer normal of $E$ on the boundary. If $\operatorname{div} \xi = 0$, the flux of $\xi$ through the boundary of $E$ and through a competitor is the same. The first flux is the area, and the second is at most the area of the competitor. Such a field is called a calibration. A sign of the divergence is enough, and it is easier to get.

A **sub-calibration** of an open set $E$ is a unit vector field $\xi$ that is equal to the outer normal on the boundary of $E$ and has $\operatorname{div} \xi \le 0$ in $E$. For the set in @eq:scon-simons-set we take the gradient of a function that is $0$ on the cone:

$$ f(x, y) = \frac{\lvert x \rvert^4 - \lvert y \rvert^4}{4}, \qquad \nabla f = \bigl( \lvert x \rvert^2 x, \, - \lvert y \rvert^2 y \bigr), \qquad \xi = \frac{\nabla f}{\lvert \nabla f \rvert} . $$ {#eq:scon-field}

::: lemma lem:scon-subcalibration (Divergence of the field) {lean="none: no tie is planned for this computation"}
Let $k \ge 1$. The field $\xi$ is of class $C^\infty$ on $\mathbb{R}^{2k+2} \setminus \{0\}$. With $u = \lvert x \rvert$, $v = \lvert y \rvert$, $s = u^2 + v^2$ and $p = u^2 v^2$

$$ \lvert \nabla f \rvert^3 \operatorname{div} \xi = (u^2 - v^2) \, s \, \bigl( k s^2 - 3 (k+1) p \bigr) . $$ {#eq:scon-divergence-field}

If $k \ge 3$, then $\operatorname{div} \xi \le 0$ in $E$ and $\operatorname{div} \xi \ge 0$ where $\lvert x \rvert > \lvert y \rvert$. On the cone without $0$ the field $\xi$ is the outer normal of $E$.
:::

::: proof
We have $\lvert \nabla f \rvert^2 = u^6 + v^6$, and this is $0$ only at $0$. The quotient rule gives

$$ \lvert \nabla f \rvert^3 \operatorname{div} \xi = \lvert \nabla f \rvert^2 \, \Delta f - \nabla f \cdot (D^2 f) \nabla f . $$

The divergence of $\lvert x \rvert^2 x$ in $\mathbb{R}^{k+1}$ is $(k + 3) u^2$, so $\Delta f = (k+3)(u^2 - v^2)$. In the radial direction of $x$ the second derivative of $\frac{u^4}{4}$ is $3u^2$, and the $x$ part of $\nabla f$ is radial with length $u^3$. So this part contributes $3 u^2 \cdot u^6 = 3 u^8$, and the $y$ part contributes $-3v^8$. Hence

$$ \lvert \nabla f \rvert^3 \operatorname{div} \xi = (k+3)(u^2 - v^2)(u^6 + v^6) - 3 (u^8 - v^8) . $$

Now $u^6 + v^6 = s(s^2 - 3p)$ and $u^8 - v^8 = (u^2 - v^2) s (s^2 - 2p)$. The factor $(u^2 - v^2) s$ is common, and the rest is $(k+3)(s^2 - 3p) - 3(s^2 - 2p) = k s^2 - 3(k+1) p$.

We have $4p \le s^2$, since $s^2 - 4p = (u^2 - v^2)^2$. So

$$ k s^2 - 3(k+1) p \ge \frac{k - 3}{4} \, s^2 , $$ {#eq:scon-sign}

and this is at least $0$ for $k \ge 3$. Then $\operatorname{div} \xi$ has the sign of $u^2 - v^2$ or is $0$. On the cone $\xi = \frac{1}{\sqrt{2} \, u} (x, -y)$ is a unit vector orthogonal to the cone, and it points to the side $u > v$, out of $E$.
:::

::: example ex:scon-field-point (The field at one point)
Let $k = 3$, $\lvert x \rvert = 2$ and $\lvert y \rvert = 1$. Then $s = 5$, $p = 4$ and $\lvert \nabla f \rvert^2 = 65$. The right side of @eq:scon-divergence-field is $3 \cdot 5 \cdot (75 - 48) = 405$. So $\operatorname{div} \xi = 405 / 65^{3/2} = 0.7728$. At a point with $\lvert x \rvert = 1$ and $\lvert y \rvert = 2$ it is $-0.7728$.
:::

@fig:scon-field shows the field in the quarter plane. For $k = 3$ the bound @eq:scon-sign is $0$, and it is attained on the cone. For $k = 2$ the bracket is negative near the cone, and the field has the wrong sign there (@exr:scon-field-fails).

::: figure fig:scon-field {fig=n20-scon-field width=0.7}
The field $\xi$ for $k = 3$ in the quarter plane. On the diagonal it is the outer normal of $E$, the region above the diagonal. The shading shows the size of the divergence: it is positive below the diagonal and negative above it.
:::

## The comparison

::: theorem thm:scon-simons (Bombieri, De Giorgi, Giusti) {lean="none: Mathlib has no sets of finite perimeter"}
Let $k \ge 3$. The set $E = \{ \lvert x \rvert < \lvert y \rvert \}$ is a perimeter minimizer in $\mathbb{R}^{2k+2}$, and $\operatorname{sing} E = \{0\}$.
:::

::: proof
Let $W$ be a bounded open set, and let $F$ be a measurable set that differs from $E$ only in a compact set $K \subset W$. We show $P(E; W) \le P(F; W)$, and we may suppose that $P(F; W)$ is finite. Then $F$ has locally finite perimeter.

*The perimeter of $E$.* Away from $0$ the boundary of $E$ is smooth, and by @prop:scon-weight its area in each ball is finite. For $X \in C_c^1(\mathbb{R}^n; \mathbb{R}^n)$ and the function $\zeta_\varepsilon$ below we apply @prop:fper-lipschitz to $\zeta_\varepsilon X$ and let $\varepsilon \to 0$. The term with $\nabla \zeta_\varepsilon$ is at most $C \varepsilon^{n-1}$. So $E$ has locally finite perimeter, $\lvert D 1_E \rvert$ is the area measure of the cone, and the point $0$ has measure $0$.

*Fluxes.* Let $\eta \in C_c^\infty(W)$ with $0 \le \eta \le 1$ and $\eta = 1$ in a neighborhood of $K$. For small $\varepsilon > 0$ let $\zeta_\varepsilon$ be a smooth function with $0 \le \zeta_\varepsilon \le 1$, $\zeta_\varepsilon = 0$ in $B(0, \varepsilon)$, $\zeta_\varepsilon = 1$ outside $B(0, 2\varepsilon)$ and $\lvert \nabla \zeta_\varepsilon \rvert \le \frac{2}{\varepsilon}$. The field $X = \eta \zeta_\varepsilon \xi$ is of class $C_c^1$. We use @eq:fper-normal for $E$ and for $F$. Outside $K$ the sets agree, and in $K$ we have $\eta = 1$. So

$$ \int \eta \zeta_\varepsilon \, d \lvert D 1_E \rvert - \int X \cdot \nu_F \, d \lvert D 1_F \rvert = \int_{E \setminus F} \operatorname{div}(\zeta_\varepsilon \xi) - \int_{F \setminus E} \operatorname{div}(\zeta_\varepsilon \xi) . $$ {#eq:scon-flux}

On the left we used $\xi = \nu_E$ on the boundary of $E$ without $0$. On the right $\operatorname{div}(\zeta_\varepsilon \xi) = \zeta_\varepsilon \operatorname{div} \xi + \xi \cdot \nabla \zeta_\varepsilon$. The integral of $\lvert \nabla \zeta_\varepsilon \rvert$ is at most $\frac{2}{\varepsilon} \, \omega_n (2 \varepsilon)^n = C \varepsilon^{n-1}$.

By @lem:scon-subcalibration $\operatorname{div} \xi \le 0$ in $E \setminus F$ and $\operatorname{div} \xi \ge 0$ almost everywhere in $F \setminus E$. So the right side of @eq:scon-flux is at most $C \varepsilon^{n-1}$. Since $X \cdot \nu_F \le \eta$,

$$ \int \eta \zeta_\varepsilon \, d \lvert D 1_E \rvert \le \int \eta \, d \lvert D 1_F \rvert + C \varepsilon^{n-1} . $$

*The limit.* Let $\varepsilon \to 0$. Since $\lvert D 1_E \rvert(\{0\}) = 0$, we get $\int \eta \, d \lvert D 1_E \rvert \le \int \eta \, d \lvert D 1_F \rvert$. In the open set $W \setminus K$ the two measures are equal, and $\eta = 1$ on $K$. We add $\int_{W \setminus K} (1 - \eta) \, d \lvert D 1_E \rvert$ to both sides and get $P(E; W) \le P(F; W)$.

*The singular set.* Outside $0$ the cone is a smooth hypersurface with $E$ on one side. Suppose that $0$ is a regular point, with tangent plane $P$. Each ray of the cone is a curve in the boundary that starts at $0$, so it lies in $P$. But the cone contains $(e, e')$ and $(e, -e')$ for all unit vectors $e$ and $e'$, and these vectors span $\mathbb{R}^{2k+2}$. This is a contradiction.
:::

The proof handles sets $F$ inside $E$, outside $E$ and mixed at the same time, because the divergence has the right sign on each side. With one sign only, the field compares $E$ with sets on one side.

::: corollary cor:scon-sharp (The dimension eight is sharp) {lean="none: Mathlib has no sets of finite perimeter"}
In $\mathbb{R}^8$ there is a perimeter minimizer with exactly one singular point. For each $n \ge 9$ there is a perimeter minimizer in $\mathbb{R}^n$ whose singular set is a linear subspace of dimension $n - 8$. For $k = 1$ and $k = 2$ the set $E$ is not a perimeter minimizer.
:::

::: proof
The first claim is @thm:scon-simons with $k = 3$. For $n \ge 9$ take $E \times \mathbb{R}^{n-8}$ with this $E$. We apply @lem:mnsr-product $n - 8$ times: this set is a minimizer, and its singular set is $\{0\} \times \mathbb{R}^{n-8}$. For $k = 1, 2$ we have $n = 4, 6$, and the cone is not stable (@ex:scon-test). By @prop:scon-minimizer-stable $E$ is not a minimizer.
:::

So claims 2 and 3 of @thm:scon-regularity cannot be improved. For $n = 8$ the singular set can be nonempty, and for $n \ge 9$ its dimension can be $n - 8$.

## Back to the curves

The field also proves what the table in Section 12.1 suggests. A direct proof in the plane uses the theorem of Gauss only.

::: proposition prop:scon-curves (No curve beats the diagonal) {lean="none: Mathlib has no weighted length of curves"}
Let $k \ge 3$. Each piecewise $C^1$ curve in the closed quarter plane from $(1, 1)$ to a point of one of the axes has $\int_\gamma (uv)^k \, ds \ge \frac{\sqrt2}{2k+1}$.
:::

::: proof
The cost is continuous under approximation by polygons with convergent lengths. So let $\gamma$ be a polygon. The cost is symmetric in $u$ and $v$, so we may reflect the parts of $\gamma$ above the diagonal. Then $\gamma$ lies in $\{ 0 \le v \le u \}$ and ends at a point $(a, 0)$ with $a \ge 0$. After one more small change $a > 0$, and $\gamma$ lies in $\{ 0 < v < u \}$ except for its end points. We may cut out loops, which makes the cost smaller, so $\gamma$ is injective.

The polygon, the segment from $(a, 0)$ to $0$ and the diagonal bound a region $D$. In the plane let $Y = (uv)^k (\xi_u, \xi_v)$, where $(\xi_u, \xi_v) = (u^3, -v^3) / \sqrt{u^6 + v^6}$. By the formula for the divergence in polar coordinates in both factors, $\operatorname{div} Y = (uv)^k \operatorname{div} \xi$. This is at least $0$ in $D$ by @lem:scon-subcalibration. The outward flux of $Y$ is $0$ through the axis, where $(uv)^k = 0$. Through the diagonal it is $- \int (uv)^k \, ds = - \frac{\sqrt2}{2k+1}$, since $(\xi_u, \xi_v)$ is a unit vector that points into $D$. Through $\gamma$ it is at most the cost of $\gamma$. The sum is $\int_D \operatorname{div} Y \ge 0$, and this is the claim.
:::

## Minimal surfaces on both sides

Bombieri, De Giorgi and Giusti used exact solutions of the equation of minimal surfaces. By @eq:scon-profile a minimal hypersurface with the symmetry of the cone belongs to a curve with $\theta' = k ( \frac{\cos \theta}{v} - \frac{\sin \theta}{u} )$. We start at the point $(1, 0)$ of the axis in the direction $\theta = \frac{\pi}{2}$, and scale the solution. @fig:scon-foliation shows the result for $k = 3$. In the computation the curves do not meet the diagonal, they come near to it at infinity, and they fill the two sides without crossing. If this holds for the exact curves, the unit normals of all these surfaces form a field with divergence $0$, a calibration.

::: figure fig:scon-foliation {fig=n20-scon-foliation width=0.75}
Curves of minimal hypersurfaces in $\mathbb{R}^8$ on both sides of the Simons cone, for $k = 3$. All curves on one side are scaled copies of one curve. A numerical solution of @eq:scon-profile.
:::

Hardt and Simon proved that such smooth surfaces exist on both sides of each minimizing cone with an isolated singular point [@hardtsimon1985]. With these surfaces they showed that a small change of the data removes the singular points in $\mathbb{R}^8$ (Section 12.8). For $k = 1$ and $k = 2$ the same curve crosses the diagonal several times in a computation. Its first part gives the cheaper curves in the table of Section 12.1.

::: check chk:scon-simons-cone
1. Which part of the proof of @thm:scon-simons fails for $k = 2$?
2. Why is the point $0$ no problem for the divergence theorem, although $\xi$ has no limit there?
3. Find $\operatorname{div} \xi$ for $k = 3$ at a point with $\lvert x \rvert = 1$ and $y = 0$.
:::
