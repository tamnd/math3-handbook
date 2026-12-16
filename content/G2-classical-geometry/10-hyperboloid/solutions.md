---
title: Solutions
---

## Check yourself

::: answer chk:hyb-lorentz
1. $(1, 1, 2)$ has the value $-2$ and is timelike, $(3, 4, 5)$ has $0$ and is lightlike, and $(2, 0, 1)$ has $3$ and is spacelike.
2. $\langle x, y \rangle = -2$, $\langle x, x \rangle = -1$ and $\langle y, y \rangle = -2$, and $4 \ge 2$.
3. For example $(1, 0, 0)$. It is spacelike, since $e_3$ is timelike and the form is positive on $e_3^{\perp}$.
:::

::: answer chk:hyb-model
1. $(0, 1, \sqrt{2})$, at the distance $\operatorname{arcosh} \sqrt{2} \approx 0.881$.
2. $\pm (0, 1, 0)$, which is orthogonal to both points and has $\langle n, n \rangle = 1$.
3. No, $(0, 0, 1)$ is timelike. Yes, $(1, 1, 1)$ has $\langle n, n \rangle = 1$.
:::

::: answer chk:hyb-lorentz-group
1. $J^{\mathsf{T}} J J = J$, so $J$ lies in $\mathrm{O}(2,1)$. Its entry $a_{33} = -1$ is negative, so it is not in $\mathrm{O}^+(2,1)$.
2. $\operatorname{diag}(1, -1, 1)$, and the product is $\operatorname{diag}(-1, -1, 1) = R_\pi$.
3. The vector $(\sinh 2, 0, \cosh 2 - 1) = 2 \sinh 1 \, (\cosh 1, 0, \sinh 1)$ gives $n = (\cosh 1, 0, \sinh 1)$, up to sign.
:::

::: answer chk:hyb-classification
1. $\cosh(\ln 2) = 5/4$, so the trace is $3.5 > 3$. It is a translation.
2. $\operatorname{diag}(-1, -1, 1) = R_\pi$, with the trace $-1$. It is elliptic and fixes $e_3$.
3. The trace is $3$, and $P_1$ fixes $(-1, 0, 1)$.
:::

::: answer chk:hyb-trigonometry
1. $\cosh c = \cosh^2 1 \approx 2.381$, so $c \approx 1.513$. The Euclidean value is $\sqrt{2} \approx 1.414$.
2. No. The angle sum would be $\pi$, against @thm:hyb-angle-sum.
3. Each angle tends to $0$, so the defect tends to $\pi$.
:::

::: answer chk:hyb-parallels
1. $\cosh 1 \approx 1.543 > 1$. The lines are ultraparallel, at the distance $1$.
2. $\langle e_3, n \rangle = -\sinh 2$, so the distance is $2$.
3. $\sin \Pi = 1 / \cosh(\ln 3) = 0.6$, so $\Pi = 2 \arctan(1/3) \approx 0.644$.
:::

::: answer chk:hyb-compute
1. $n_1 = (\cosh 1, 0, \sinh 1)$, as in @chk:hyb-lorentz-group.
2. The determinant is $1$ and the trace is $-1$, so it reports elliptic.
3. For close points it loses half the digits.
:::

## Exercises

::: solution exr:hyb-distance-example
The lifts are $(1, 0, \sqrt{2})$ and $(0, 1, \sqrt{2})$, with $\langle x, y \rangle = -2$. So $d = \operatorname{arcosh} 2 \approx 1.317$.
:::

::: solution exr:hyb-vector-type
$(1, 2, 2)$ has the value $1$ and is spacelike. $(2, 1, 3)$ has $-4$ and is timelike, with the point $(1, 1/2, 3/2)$. $(0, 3, 3)$ is lightlike.
:::

::: solution exr:hyb-reflection-branch
$\langle p(t), n \rangle = \sinh(t - s)$. By $2 \sinh A \cosh B = \sinh(A + B) + \sinh(A - B)$, the first coordinate of $r_n p(t)$ is $\sinh t - 2 \sinh(t - s) \cosh s = \sinh(2s - t)$. In the same way the last is $\cosh(2s - t)$.
:::

::: solution exr:hyb-lightlike-product
Write $\ell = (w, |w|)$ and $\ell' = (w', |w'|)$ with $w, w'$ in $\mathbb{R}^2$. Then $\langle \ell, \ell' \rangle = w \cdot w' - |w| \, |w'| \le 0$, with equality exactly when $w' = a w$ with $a > 0$.
:::

::: solution exr:hyb-transitive
Here $\cosh r = \sqrt{3}$, $\sinh r = \sqrt{2}$ and $\phi = \pi / 4$. So $A = R_{\pi/4} B_r$ has the rows $(\sqrt{6}/2, -\sqrt{2}/2, 1)$, $(\sqrt{6}/2, \sqrt{2}/2, 1)$ and $(\sqrt{2}, 0, \sqrt{3})$.
:::

::: solution exr:hyb-translation-distance
$B_t x = (\sinh t \cosh y, \sinh y, \cosh t \cosh y)$, so $-\langle x, B_t x \rangle = \cosh t \cosh^2 y - \sinh^2 y$, which is the claim. The points of the axis, $y = 0$, move the least, by $t$.
:::

::: solution exr:hyb-pythagoras-compare
By @thm:hyb-pythagoras, $f(c^2) = f(a^2) + f(b^2)$. Since $f'(u) = \tanh(\sqrt{u}) / (2 \sqrt{u})$ decreases, $f$ is strictly concave with $f(0) = 0$. So $f(u + v) < f(u) + f(v)$ for $u, v > 0$. Thus $f(a^2 + b^2) < f(c^2)$, and $f$ increases.
:::

::: solution exr:hyb-equilateral
By @ex:hyb-equilateral, $\cosh s / (1 + \cosh s) = 1 / \sqrt{2}$, so $\cosh s = 1 + \sqrt{2}$ and $s \approx 1.529$. The defect is $\pi / 4$.
:::

::: solution exr:hyb-two-reflections-type
By @prop:hyb-two-reflections: $c = \cosh 1$ gives a translation by $2$. $c = 0$ gives a rotation by $\pi$ about $e_3$. $n = (1, 1, 1)$ is a unit normal with $c = 1$, so the product is parabolic, with the common ideal point of $(0, 1, 1)$.
:::

::: solution exr:hyb-solve-sss
Solve gives $\alpha \approx 0.3295$, $\beta \approx 0.6264$, $\gamma \approx 1.6237$ and the defect $0.5620$. The Euclidean angles are $0.505$, $0.812$ and $1.823$. All three ratios $\sin \alpha / \sinh a$ are $0.27534$.
:::

::: solution exr:hyb-classification-proof
A lightlike $\ell$ with $\ell_3 > 0$ has $\langle \ell, e_3 \rangle < 0$, so $\langle A \ell, A e_3 \rangle < 0$, and $A \ell$ has a positive last coordinate. So $A$ maps ideal points to ideal points.

Translation: let $A m = m$ with $m$ spacelike. Then $A$ keeps $m^{\perp}$ and its two ideal points $\ell_1, \ell_2$. If $A \ell_1 = a \ell_2$ and $A \ell_2 = b \ell_1$, then $a b = 1$ and $\ell_1 + a \ell_2$ is a fixed timelike vector (@exr:hyb-lightlike-product). So $A \ell_1 = e^t \ell_1$ and $A \ell_2 = e^{-t} \ell_2$, with $t > 0$ after a swap. Scale so that $\langle \ell_1, \ell_2 \rangle = -2$. The matrix $G$ that maps $e_2$, $(1, 0, 1)$, $(-1, 0, 1)$ to $m$, $\ell_1$, $\ell_2$ keeps the form on a basis and lies in $\mathrm{O}^+(2,1)$. Then $G^{-1} A G$ acts on this basis as $B_t$ does.

Parabolic: let $A \ell = \ell$ with $\ell$ lightlike. If $A$ had an eigenvalue other than $1$, let $W$ be the plane on which $A - I$ is invertible. From $\langle \ell, A w \rangle = \langle A \ell, A w \rangle = \langle \ell, w \rangle$ we get $W \subseteq \ell^{\perp}$, so $W = \ell^{\perp}$ contains $\ell$, a contradiction. So the trace is $3$. Rotate so that $\ell = (-1, 0, 1)$. Then $A e_2 = e_2 + a \ell$ with $a \ne 0$, which is $P_a e_2$. So $P_a^{-1} A$ fixes the plane $\ell^{\perp}$, and $A = P_a$ by @lem:hyb-fixed-vector.
:::

::: solution exr:hyb-ultraparallel-distance
The vector $k$ is orthogonal to $m$ and $n$, and spacelike. Move $L_k$ to the axis $L_{e_2}$. Then $m = \pm (\cosh u, 0, \sinh u)$ and $n = \pm (\cosh v, 0, \sinh v)$, and $\langle p(t), m \rangle = \pm \sinh(t - u)$. So $L_m$ meets the axis at $p(u)$ and $L_n$ at $p(v)$, at the distance $|u - v|$, and $|c| = \cosh(u - v)$. The lines are perpendicular since their normals are orthogonal.
:::

::: solution exr:hyb-aaa
Solve @thm:hyb-dual-law-cosines for $\cosh c$. So the angles fix the sides. Move $C$ to $e_3$ and turn, by @lem:hyb-transitive, so that the rays from $C$ agree. Then $A$ and $B$ agree.
:::

::: solution exr:hyb-plane-separation
If the line of the segment met $L_n$ twice, the two lines would agree by @prop:hyb-unique-line. So $\langle \gamma(t), n \rangle$ has at most one zero, and the claim follows from the intermediate value theorem. If $L_n$ misses $A$, $B$, $C$ and meets the segment $AB$, the signs at $A$ and $B$ differ. The sign at $C$ differs from one of them, so $L_n$ meets $AC$ or $BC$.
:::

::: solution exr:hyb-lobachevsky-unit
$\Pi(d) = 2 \arctan e^{-d}$ decreases continuously from $\pi / 2$ to $0$, and $e^{-d_1 - d_2} = e^{-d_1} e^{-d_2}$. A length $x$ in the new unit is $k x$ in ours, so $a^{-x} = e^{-k x}$ and $a = e^k$.
:::

::: solution exr:hyb-circle-length
Take $\gamma(\phi) = (\sinh r \cos \phi, \sinh r \sin \phi, \cosh r)$, all at the distance $r$ from $e_3$. Then $\langle \gamma', \gamma' \rangle = \sinh^2 r$, and the length is $2 \pi \sinh r > 2 \pi r$.
:::

::: solution exr:hyb-stereographic
The inverse is $(u, v) \mapsto (2u, 2v, 1 + \rho^2) / (1 - \rho^2)$ with $\rho^2 = u^2 + v^2 < 1$. The line $L_n$ becomes $2 n_1 u + 2 n_2 v = n_3 (1 + \rho^2)$. For $n_3 = 0$ this is a diameter. Otherwise it is the circle with the centre $(n_1, n_2) / n_3$ and the squared radius $1 / n_3^2$. Its centre has the squared distance $1 + 1/n_3^2$ from $0$, so it meets the unit circle at right angles. Chapter 11 studies this model.
:::
