---
title: Exercises
---

::: exercise exr:egr-sphere-symbols {level=1}
Let $\mathbf{x}(u, v) = r(\cos v\cos u, \cos v\sin u, \sin v)$ be the chart of the sphere of radius $r$ for $-\pi/2 < v < \pi/2$.

1. Find $E$, $F$, $G$, and show that the only Christoffel symbols that are not zero are $\Gamma^2_{11} = \sin v\cos v$ and $\Gamma^1_{12} = -\tan v$.
2. Show that @eq:egr-gauss gives $K = 1/r^2$.
3. Find $K$ a second time with @eq:egr-orthogonal.
:::

::: exercise exr:egr-half-plane-symbols {level=1}
Let $E = G = 1/v^2$ and $F = 0$ on the half-plane $v > 0$, as in @ex:egr-half-plane.

1. Find the six Christoffel symbols.
2. Check that @eq:egr-gauss gives $K = -1$.
3. Show that the metric $du^2 + e^{2u}\,dv^2$ on $\mathbb{R}^2$ has $K = -1$. Show that the substitution $w = e^{-u}$ turns it into $(dv^2 + dw^2)/w^2$ on $w > 0$.
:::

::: exercise exr:egr-parabolic {level=1}
Let $\mathbf{x}(u, v) = (u^2 - v^2, 2uv, 0)$ for $u > 0$, a chart of an open set of the plane.

1. Show that $E = G = 4(u^2 + v^2)$ and $F = 0$.
2. Find the six Christoffel symbols. Are they zero?
3. Show with @eq:egr-isothermal that $K = 0$.
:::

::: exercise exr:egr-torus-brioschi {level=2}
Let $E = (A + R\cos v)^2$, $F = 0$, $G = R^2$ be the metric of the torus of @eq:gmap-torus, with $A > R > 0$.

1. Use @eq:egr-orthogonal to find $K$, and compare with @eq:gcv-torus.
2. Find $K$ a second time with @eq:egr-brioschi. Expand the two determinants and show that $K = -\varphi''/(\varphi G)$, where $\varphi(v) = A + R\cos v$.
3. On which circles of the torus is $K = 0$? Use @thm:egr-theorema-egregium to show that no open set of the torus that meets the circle $v = 0$ is locally isometric to an open set of the plane.
:::

::: exercise exr:egr-codazzi-revolution {level=2}
Let $\mathbf{x}(u, v) = (\varphi(v)\cos u, \varphi(v)\sin u, \psi(v))$ with $\varphi > 0$ and $\varphi'^2 + \psi'^2 = 1$, as in @prop:gcv-revolution.

1. Show that the chart normal gives $e = -\varphi\psi'$, $f = 0$ and $g = \varphi''\psi' - \varphi'\psi''$.
2. With @ex:egr-revolution, show that the first line of @eq:egr-codazzi is the equation $\psi'(\varphi'\varphi'' + \psi'\psi'') = 0$. Why does it hold?
3. Show that the second line of @eq:egr-codazzi says $0 = 0$.
:::

::: exercise exr:egr-flat-metrics {level=2}
For each metric, show that $K = 0$ from the metric only. Then check that the chart realizes it.

1. $E = 1$, $F = \cos\alpha$, $G = 1$ with a constant $0 < \alpha < \pi$, and the chart $(u + v\cos\alpha, \ v\sin\alpha, \ 0)$.
2. $E = 1$, $F = 0$, $G = u^2$ on $u > 0$, and the chart $u\big(\sin a\cos(v/\sin a), \ \sin a\sin(v/\sin a), \ \cos a\big)$ of a cone, with a constant $0 < a < \pi/2$.
3. $E = G = e^{2u}$, $F = 0$, and the chart $(e^u\cos v, \ e^u\sin v, \ 0)$.
:::

::: exercise exr:egr-log-helicoid {level=2}
This exercise checks @prop:egr-same-k-not-isometric with the formulas of Chapter 6.

1. The surface $S_1$ is the graph of $h(x, y) = \frac12\log(x^2 + y^2)$. Use @prop:gcv-graph to show that $K = -1/(1 + r^2)^2$ at the points over $r = \sqrt{x^2 + y^2}$.
2. For the helicoid chart $\mathbf{y}$, show that $e = g = 0$ and $f = -1/\sqrt{1 + u^2}$, and find $K$ with @thm:gcv-formulas.
3. Find the length of the curve $v = 0$ from $u = 1$ to $u = 2$ on both surfaces. An antiderivative of $\sqrt{1 + u^2}/u$ is $\sqrt{1 + u^2} - \operatorname{arsinh}(1/u)$. The proof of @prop:egr-same-k-not-isometric shows that a local isometry would map this curve onto a curve $v = b$ of the helicoid with the same range of $u$. Why is this impossible?
:::

::: exercise exr:egr-isothermal-gauss {level=3}
Let $E = G = \lambda$ and $F = 0$, and let $a = \lambda_u/(2\lambda)$ and $b = \lambda_v/(2\lambda)$.

1. Show that $\Gamma^1_{11} = \Gamma^2_{12} = a$, $\Gamma^2_{22} = \Gamma^1_{12} = b$, $\Gamma^1_{22} = -a$ and $\Gamma^2_{11} = -b$.
2. Show that the left side of @eq:egr-gauss is $a_u + b_v$. This proves @eq:egr-isothermal without Brioschi's formula.
3. Show that @eq:egr-gauss-f holds for every $\lambda$.
4. Find $K$ for the metric $4(du^2 + dv^2)/(1 - u^2 - v^2)^2$ on the unit disc, and compare with @ex:egr-sphere-stereo.
:::

::: exercise exr:egr-gradient-k {level=3}
The gradient of $K$ is the tangent vector $\nabla K$ with $\langle \nabla K, \mathbf{w} \rangle = dK(\mathbf{w})$ for each tangent vector $\mathbf{w}$.

1. In a chart, show that
$$ \lVert \nabla K \rVert^2 = \frac{G K_u^2 - 2F K_u K_v + E K_v^2}{EG - F^2} , $$
and deduce that $\lVert \nabla K \rVert$ is an intrinsic property.
2. Compute $\lVert \nabla K \rVert^2$ on the two surfaces of @prop:egr-same-k-not-isometric as functions of $u$.
3. Use the result to give a second proof that no open set of $S_1$ is locally isometric to an open set of $S_2$.
:::

::: exercise exr:egr-constant-principal {level=3}
Let $\mathbf{x}$ be a chart with $F = f = 0$, as in @ex:egr-codazzi-lines, and suppose that $k_1 = e/E$ is a constant $c \ne 0$ and that $k_2 \ne k_1$ at all points.

1. Show that $E_v = 0$.
2. Show that $\mathbf{x} + \mathbf{N}/c$ is constant along each curve $v = v_0$.
3. Change $u$ so that $E = 1$. Show that $\mathbf{x}_{uu} = -c^2(\mathbf{x} - \mathbf{m})$ along each curve $v = v_0$, where $\mathbf{m}$ is the constant point of part 2. Deduce that these curves are arcs of circles of radius $1/\lvert c \rvert$.
4. Which principal curvature of the torus of @eq:gmap-torus is constant, and which circles does part 3 give?
:::

::: exercise exr:egr-normal-mixed {level=3}
This exercise proves the claim after @thm:egr-codazzi that the mixed derivatives of $\mathbf{N}$ give nothing new.

1. Use $\langle \mathbf{N}_u, \mathbf{x}_u \rangle = -e$, $\langle \mathbf{N}_v, \mathbf{x}_u \rangle = -f$ and @eq:egr-frame to show that
$$ \langle \mathbf{N}_{uv} - \mathbf{N}_{vu}, \mathbf{x}_u \rangle = f_u - e_v + e\,\Gamma^1_{12} + f\,(\Gamma^2_{12} - \Gamma^1_{11}) - g\,\Gamma^2_{11} . $$
2. Find $\langle \mathbf{N}_{uv} - \mathbf{N}_{vu}, \mathbf{x}_v \rangle$ in the same way.
3. Show that $\langle \mathbf{N}_{uv}, \mathbf{N} \rangle = \langle \mathbf{N}_{vu}, \mathbf{N} \rangle$ for each chart. Deduce that $\mathbf{N}_{uv} = \mathbf{N}_{vu}$ is equivalent to @eq:egr-codazzi.
:::

::: exercise exr:egr-gauss1827 {level=4 source=gauss1827}
In Article 11 of his Disquisitiones [@gauss1827], Gauss writes the line element as $ds^2 = E\,dp^2 + 2F\,dp\,dq + G\,dq^2$ in the coordinates $p$, $q$. He finds the measure of curvature $k$ from
$$ \begin{aligned} 4(EG - F^2)^2\,k &= E\big( E_qG_q - 2F_pG_q + G_p^2 \big) + G\big( E_pG_p - 2E_pF_q + E_q^2 \big) \\ &\quad + F\big( E_pG_q - E_qG_p - 2E_qF_q + 4F_pF_q - 2F_pG_p \big) - 2(EG - F^2)\big( E_{qq} - 2F_{pq} + G_{pp} \big) , \end{aligned} $$
where the subscripts are partial derivatives. In Article 12 he concludes: if a curved surface is developed upon any other surface, the measure of curvature at each point stays the same. He calls this an egregium theorema.

1. Show that for $F = 0$ the formula is the one in the proof of @thm:egr-orthogonal.
2. With $p = u$ and $q = v$, expand the two determinants of @eq:egr-brioschi, and show that $4(EG - F^2)^2$ times the right side of @eq:egr-brioschi is the right side of Gauss's formula.
3. Gauss also notes in Article 12 that the integral curvature of a figure on the surface does not change when the surface is developed. Prove this with @thm:egr-theorema-egregium.
:::

::: exercise exr:egr-brioschi1852 {level=4 source=brioschi1852}
In a letter to Tortolini printed in 1852 [@brioschi1852], Brioschi writes that he had been studying properties of determinants. He saw that the theorem on the product of two determinants gives Gauss's expression for the reciprocal product $1/(R_1R_2)$ of the principal radii of curvature. He starts from
$$ \frac{1}{R_1R_2} = \frac{DD_1 - D'^2}{(EG - F^2)^2} , $$
where $D$, $D'$ and $D_1$ are the determinants with the rows $\mathbf{x}_{uu}$, $\mathbf{x}_{uv}$ and $\mathbf{x}_{vv}$, each followed by the rows $\mathbf{x}_u$ and $\mathbf{x}_v$.

1. Show that $D = \sqrt{EG - F^2}\,e$, $D' = \sqrt{EG - F^2}\,f$ and $D_1 = \sqrt{EG - F^2}\,g$, and that Brioschi's starting point is @eq:gcv-formulas for $K$.
2. Apply his formula to a graph $(x, y, h(x, y))$, and obtain @prop:gcv-graph for $K$.
3. The proof of @thm:egr-brioschi needs the difference $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle - \lvert \mathbf{x}_{uv} \rvert^2$. Let $s = (u + v)/\sqrt2$ and $t = (u - v)/\sqrt2$. Compare the chart $(s, t, 0)$ of the plane with the chart $(\cos s, \sin s, t)$ of a cylinder. Show that they have the same $E$, $F$, $G$, that $\langle \mathbf{x}_{uu}, \mathbf{x}_{vv} \rangle$ differs, and that the difference above does not.
:::

::: exercise exr:egr-codazzi1868 {level=4 source=codazzi1868}
In the second part of his memoir of 1868 [@codazzi1868], Codazzi writes the conditions on a surface with the direction cosines of the coordinate curves. At the end he takes coordinate curves that are orthogonal. He says that the equations of this case are the ones he used for the question on applicable surfaces that the Paris Academy set for its prize of 1860. He adds that Bonnet had published them, with a geometric proof, in a note of 16 November 1863.

1. Use @eq:egr-christoffel-orthogonal to write @eq:egr-codazzi for $F = 0$ as
$$ \begin{aligned} e_v - f_u &= \frac{E_v}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) - \frac{f}{2}\Big( \frac{E_u}{E} - \frac{G_u}{G} \Big) , \\ g_u - f_v &= \frac{G_u}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) - \frac{f}{2}\Big( \frac{G_v}{G} - \frac{E_v}{E} \Big) . \end{aligned} $$
2. Take $f = 0$, and obtain the two equations of @ex:egr-codazzi-lines.
3. Let a chart have $F = f = 0$ and constant principal curvatures $k_1 = e/E$ and $k_2 = g/G$ with $k_1 \ne k_2$. Show that $E_v = G_u = 0$, and deduce with @eq:egr-orthogonal that $k_1k_2 = 0$. Which surfaces have such charts?
:::

::: exercise exr:egr-bonnet1867 {level=4 source=bonnet1867}
The second part of Bonnet's memoir on the surfaces that can be bent onto a given surface appeared in 1867 [@bonnet1867]. In it he proves that the two forms fix a surface up to its position in space when they satisfy the equations of Gauss and of Codazzi and Mainardi. This exercise finds the surfaces with the first form of the plane and a second form with $f = g = 0$.

1. Let $E = G = 1$, $F = 0$, $f = g = 0$ and $e = e(u, v)$ on a disc. Show that @eq:egr-gauss holds, and that @eq:egr-codazzi holds exactly when $e$ depends on $u$ only.
2. Let $e = c$ be a constant $c \ne 0$. Write the system @eq:egr-frame-system. Show that $\mathbf{x}_v$ is a constant unit vector, and that $\mathbf{x}_u$ satisfies $\mathbf{x}_{uuu} = -c^2\mathbf{x}_u$. Deduce that the surface is a piece of a cylinder of radius $1/\lvert c \rvert$.
3. Let $e = e(u)$. Show that the surface is the cylinder $\boldsymbol{\gamma}(u) + v\mathbf{b}$ over a plane curve $\boldsymbol{\gamma}$ with unit speed and curvature $\lvert e(u) \rvert$, in a plane orthogonal to the unit vector $\mathbf{b}$. For $e(u) = u$ the curve is a clothoid, whose curvature grows in proportion to its length.
:::

::: exercise exr:egr-brioschi-compute {level=2 compute=true}
Use `Metric`, `Induced`, `BrioschiK` and `Ellipsoid` of the package `examples/G3/surface`.

1. For the half-plane metric $E = G = 1/v^2$, $F = 0$, find the error of `BrioschiK` at $(0, v)$ for $v = 1$, $0.1$, $0.01$ with the steps $h = 10^{-3}$ and $10^{-4}$. Show that the error is about $3(h/v)^2$, and that the step $h = 10^{-3}v$ gives the same error at all three points. Why does the error depend on $h/v$ only?
2. Let $\mathbf{x}$ be `Ellipsoid(3, 2, 1)`, the chart $(3\cos v\cos u, 2\cos v\sin u, \sin v)$. At $(0.3, 0.5)$, compute `BrioschiK(Induced(x, h1), 0.3, 0.5, h2)` for $h_1 \in \{10^{-3}, 10^{-5}, 10^{-7}\}$ and $h_2 \in \{10^{-2}, 10^{-3}, 10^{-4}\}$, and compare with the exact value from the formula of @exr:gcv-level-set. Which pair of steps is best? Explain the errors with the rounding error $\varepsilon/h_1$ of the metric and the division by $h_2^2$.
:::

::: exercise exr:egr-lean {level=2 lean=true}
The proof of @thm:egr-gauss-equation uses two identities of the Weingarten coefficients, and the proof of @thm:egr-orthogonal expands two determinants with $F = 0$. Complete the proofs. Write $D = EG - F^2$ and use @thm:gmap-weingarten for the coefficients $a_{ij}$. The tactics `field_simp` and `ring` and the lemma `Matrix.det_fin_three` help.

```lean
example (E F G e f g : ℝ) (hD : E * G - F ^ 2 ≠ 0) :
    e * ((f * F - g * E) / (E * G - F ^ 2)) - f * ((e * F - f * E) / (E * G - F ^ 2))
        = -E * ((e * g - f ^ 2) / (E * G - F ^ 2)) ∧
      e * ((g * F - f * G) / (E * G - F ^ 2)) - f * ((f * F - e * G) / (E * G - F ^ 2))
        = F * ((e * g - f ^ 2) / (E * G - F ^ 2)) := by
  sorry

example (E G Eu Ev Gu Gv Evv Guu : ℝ) :
    Matrix.det !![-Evv / 2 - Guu / 2, Eu / 2, -Ev / 2; -Gu / 2, E, 0; Gv / 2, 0, G]
        - Matrix.det !![0, Ev / 2, Gu / 2; Ev / 2, E, 0; Gu / 2, 0, G]
      = -(Evv + Guu) * E * G / 2 + (Eu * Gu * G + Ev * Gv * E + Ev ^ 2 * G + Gu ^ 2 * E) / 4 := by
  sorry
```
:::

::: lean exr:egr-lean
:::
