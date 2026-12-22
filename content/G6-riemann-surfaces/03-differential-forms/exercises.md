---
title: Exercises
---

::: exercise exr:sdf-dz-infinity {level=1}
On $\mathbb{P}^1$ let $w = 1/z$.

1. Find the order of $dz$ at $\infty$, and of $z^n \, dz$ at $0$ and at $\infty$ for each $n \in \mathbb{Z}$.
2. Let $R = p/q$ with polynomials $p$ and $q$ without common zeros. Show that $\operatorname{ord}_\infty (R \, dz) = \deg q - \deg p - 2$.
3. Deduce that $\deg (R \, dz) = -2$, without @thm:sdf-degree.
:::

::: exercise exr:sdf-rational-residues {level=1}
Let $\omega = dz/(z^2 + 1)$ on $\mathbb{P}^1$.

1. Find the residues of $\omega$ at $i$ and $-i$, and its order and residue at $\infty$.
2. Do the same for $z \, \omega$, and check @eq:sdf-residue-theorem for both.
:::

::: exercise exr:sdf-rotation-form {level=1}
Let $\omega = x \, dy - y \, dx$ on $\mathbb{C}$.

1. Write $\omega$ in $dz$ and $d\bar{z}$, and find its parts of type $(1, 0)$ and $(0, 1)$. Does $\omega$ have a type?
2. Compute $\partial \omega$, $\bar{\partial} \omega$ and $d \omega$, and check that $d\omega = 2 \, dx \wedge dy$.
3. Compute $\star \omega$.
:::

::: exercise exr:sdf-cubic {level=1}
Let $X$ be the compact surface $y^2 = x^3 - x$ of genus $1$.

1. Show that $dx/y$ has no zero and no pole at $(0, 0)$, $(1, 0)$ and $(-1, 0)$, and none at the other affine points.
2. Show the same at $\infty$, by @eq:sdf-hyperelliptic-infinity.
3. Find the zeros and poles of $dx$ and of $dy$ on $X$, and the degrees of both.
:::

::: exercise exr:sdf-dbar-rules {level=2}
Let $X$ be a Riemann surface and let $f, g$ be smooth functions on $X$.

1. Show without a chart computation that $\bar{\partial} f = 0$ if and only if $df_p \colon T_p X \to \mathbb{C}$ is $\mathbb{C}$-linear for each $p$. This is a second way to read @prop:sdf-holomorphic-dbar.
2. Show that $\bar{\partial} (f g) = f \, \bar{\partial} g + g \, \bar{\partial} f$. Deduce that $\bar{\partial} (h f) = h \, \bar{\partial} f$ for holomorphic $h$.
3. Show that a smooth map $F \colon X \to Y$ is holomorphic if and only if $F^* \theta$ has type $(1, 0)$ for each form $\theta$ of type $(1, 0)$ on an open subset of $Y$.
:::

::: exercise exr:sdf-orders-infinity {level=2}
Let $X$ be the surface $y^2 = x^5 - 1$. By @exr:rsurf-pole-orders, $\operatorname{ord}_\infty x = -2$ and $\operatorname{ord}_\infty y = -5$.

1. Use @eq:sdf-order-df to find $\operatorname{ord}_\infty (dx)$ and $\operatorname{ord}_\infty (dx/y)$, without the chart $v$.
2. Find $\operatorname{ord}_\infty (x^i y^j \, dx)$ for all integers $i$ and $j$.
3. Find all $i \geq 0$ and $j \in \mathbb{Z}$ for which $x^i y^j \, dx$ is holomorphic on $X$.
:::

::: exercise exr:sdf-residue-algebra {level=2}
This is a second proof of @prop:sdf-residue-chart for poles, without integrals. Let $z$ and $w$ be charts centred at $p$, and let $\omega = \sum_{n \geq -m} c_n w^n \, dw$ be a meromorphic differential near $p$.

1. Show that a derivative $F'(z)$ of a function $F$ meromorphic at $0$ has no term in $z^{-1}$. Deduce that $w^n \, dw$ has the residue $0$ in the chart $z$ for $n \neq -1$.
2. Write $w = z \, h(z)$ with $h(0) \neq 0$, and show that $dw/w$ has the residue $1$ in the chart $z$.
3. Conclude.
:::

::: exercise exr:sdf-zeros-pencil {level=2}
Let $X$ be the surface $y^2 = x^5 - 1$, and let $\omega_a = (x - a) \, dx/y$ for $a \in \mathbb{C}$.

1. Find the zeros of $x \, dx/y$ and their orders.
2. Find the zeros of $\omega_a$ for each $a$, and treat the case $a^5 = 1$ separately.
3. Show that for each point $p \in X$ there is, up to a factor, exactly one combination of $dx/y$ and $x \, dx/y$, not both coefficients $0$, that vanishes at $p$.
:::

::: exercise exr:sdf-pullback {level=2}
Let $F \colon X \to Y$ be a holomorphic map that is not constant, with multiplicity $e_p$ at $p$, and let $\omega \neq 0$ be a meromorphic differential on $Y$.

1. Show that $F^* \omega$ is a meromorphic differential on $X$, with
$$ \operatorname{ord}_p (F^* \omega) = e_p \big( \operatorname{ord}_{F(p)} \omega + 1 \big) - 1 . $$
2. Show that $\operatorname{Res}_p (F^* \omega) = e_p \operatorname{Res}_{F(p)} \omega$.
3. Check part 1 for $\omega = dz$ on $\mathbb{P}^1$ and $F(z) = z^n$ with $n \geq 1$, at $0$ and at $\infty$.
:::

::: exercise exr:sdf-imaginary-period {level=2}
Let $e_1 > e_2 > e_3$ be real, and $h(x) = (x - e_1)(x - e_2)(x - e_3)$.

1. Show by $x = - t$ and @eq:sdf-agm-period that $\int_{-\infty}^{e_3} dx/\sqrt{- h(x)} = \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$.
2. Let $T(x) = e_2 + (e_1 - e_2)(e_3 - e_2)/(x - e_2)$. Show that $T$ is an increasing map of $(-\infty, e_3)$ onto $(e_2, e_1)$, and that $h(T(x)) = c^2 \, h(x)/(x - e_2)^4$ with $c = (e_1 - e_2)(e_2 - e_3)$. Deduce that $\int_{e_2}^{e_1} dx/\sqrt{- h(x)}$ has the same value.
3. Show that the lift of the segment $[e_2, e_1]$, run forth and back on the two sheets, is a closed loop with the period $\pm 2 \pi i/M(\sqrt{e_1 - e_3}, \sqrt{e_2 - e_3})$ of $dx/y$, as step 4 of @alg:sdf-agm says.
:::

::: exercise exr:sdf-hurwitz-from-degree {level=3}
The proof of @thm:sdf-degree uses the Riemann-Hurwitz formula only for maps to $\mathbb{P}^1$. This exercise gets the general case back from it. Let $F \colon X \to Y$ be a holomorphic map of degree $n$ between compact Riemann surfaces of genus $g$ and $h$, and suppose that $Y$ has a meromorphic function that is not constant.

1. Let $\omega \neq 0$ be a meromorphic differential on $Y$. Show by @exr:sdf-pullback that $\deg (F^* \omega) = n \deg \omega + \sum_{p \in X} (e_p - 1)$.
2. Show that $X$ has a nonconstant meromorphic function too, and deduce $2g - 2 = n(2h - 2) + \sum_p (e_p - 1)$.
3. Let $g = h \geq 2$. Show that $n = 1$.
:::

::: exercise exr:sdf-fermat-forms {level=3}
Let $C$ be the Fermat curve $x^d + y^d = 1$ in $\mathbb{P}^2$ with $d \geq 3$, and let $\omega_{a,b} = x^a y^b \, dx/y^{d - 1}$ with $a, b \geq 0$ and $a + b \leq d - 3$.

1. Show that $\omega_{a,b}$ has order $a$ at each of the $d$ points with $x = 0$, order $b$ at each of the $d$ points with $y = 0$, order $d - 3 - a - b$ at each of the $d$ points at infinity, and no other zeros.
2. Check that the degree is $2g - 2$.
3. Let $\zeta = e^{2 \pi i/d}$. Use the automorphisms $(x, y) \mapsto (\zeta x, y)$ and $(x, y) \mapsto (x, \zeta y)$ to show that the $\omega_{a,b}$ are orthogonal to each other. Deduce again that they are linearly independent.
:::

::: exercise exr:sdf-single-pole {level=3}
Let $X$ be a compact Riemann surface.

1. Let $p \in X$, and let $\omega$ be a holomorphic differential on $X$ with $\operatorname{ord}_p \omega = 0$. Show by residues that no meromorphic function on $X$ has exactly one pole, a simple one at $p$.
2. Let $X$ be the surface $y^2 = h(x)$ of @prop:sdf-hyperelliptic-differentials with $g \geq 1$. Find such an $\omega$ for each point $p$.
3. Do the same for a smooth projective plane curve of degree $d \geq 3$.
4. For a general $X$ of genus $g \geq 1$ the existence of such an $\omega$ needs Chapter 6. Prove the statement for these $X$ by Section 2.2 instead: a function with a single simple pole would be a map of degree $1$ to $\mathbb{P}^1$.
:::

::: exercise exr:sdf-upper-bound {level=3}
Let $X$ be a compact Riemann surface of genus $g$, so $H_1(X, \mathbb{Z}) \cong \mathbb{Z}^{2g}$.

1. Let $\omega, \eta \in \Omega(X)$ and $\omega + \bar{\eta} = dF$ with a smooth function $F$. Show that $\omega \wedge \bar{\omega} = d(F \bar{\omega})$, and deduce from @thm:sdf-positivity that $\omega = 0$. Show that $\eta = 0$ too.
2. Deduce that $\omega + \bar{\eta} \mapsto \operatorname{per}_{\omega + \bar{\eta}}$ is an injective linear map from $\Omega(X) \oplus \overline{\Omega(X)}$ to $\operatorname{Hom}(H_1(X, \mathbb{Z}), \mathbb{C})$, and that $\dim \Omega(X) \leq g$.
3. Conclude that @eq:sdf-hyperelliptic-differentials is a basis of $\Omega(X)$ on $y^2 = h(x)$, and that the $\omega_P$ of @thm:sdf-plane-curve-differentials are all holomorphic differentials on a smooth plane curve.
:::

::: exercise exr:sdf-three-kinds {level=4 source=riemann1857}
An Abelian integral is an integral $\int_{p_0}^p \omega$ of a meromorphic differential $\omega$ on a compact surface $X$. It is of the first kind if $\omega$ is holomorphic, of the second kind if $\omega$ has poles and all its residues are $0$, and of the third kind if some residue is not $0$. Riemann builds his theory of Abelian functions on these integrals.

1. Show that the value at $p$ is determined by $\omega$, $p_0$ and $p$ up to the periods of $\omega$ on $X \setminus P$, where $P$ is the set of the poles. Show that these periods contain $2 \pi i \operatorname{Res}_q \omega$ for each $q \in P$.
2. On $y^2 = x^3 - x$, find the kinds of $dx/y$, $x \, dx/y$ and $dx/((x - 2) y)$, with all poles and residues.
3. Let $\omega$ be of the second kind. Show that near each pole $\int \omega$ is a single-valued meromorphic function.
4. Read how Riemann fixes an integral on his surface by its singularities and by the real parts of its periods, and compare with the pole constraint @eq:sdf-pole-constraint.
:::

::: exercise exr:sdf-fermat-periods {level=4 source=rohrlich1978}
Let $C$ be the Fermat curve $x^d + y^d = 1$ with $d \geq 3$, and $\zeta = e^{2 \pi i/d}$. For $r, s \geq 1$ with $r + s \leq d - 1$ let $\omega_{r,s} = x^{r - 1} y^{s - d} \, dx$, a holomorphic differential.

1. Let $\gamma$ be the path of the real points with $x$ from $0$ to $1$ and $y \geq 0$. Show that $\int_\gamma \omega_{r,s} = \frac{1}{d} B(\frac{r}{d}, \frac{s}{d})$, with the [[beta-function]] $B$ of @def:gz-beta.
2. Let $A(x, y) = (\zeta x, y)$ and $B(x, y) = (x, \zeta y)$ on $C$. Show that the chain $\kappa = \gamma - A \gamma - B \gamma + A B \gamma$ is a cycle.
3. Show that $\int_\kappa \omega_{r,s} = \frac{1}{d} (1 - \zeta^r)(1 - \zeta^s) B(\frac{r}{d}, \frac{s}{d})$, and find the integrals along $A^j B^k \kappa$.
4. Rohrlich shows that the cycles $A^j B^k \kappa$ generate $H_1(C, \mathbb{Z})$. Deduce the lattice of the periods for $d = 3$.
:::

::: exercise exr:sdf-compute {level=2 compute=true}
Compute $I = \int_1^\infty dx/\sqrt{x^3 - x}$ in two ways, with the Go package `periods` or a program of your own.

1. Use $I = \pi/M(\sqrt{2}, 1)$. How many steps of the mean give $10$ correct decimals?
2. Show that $x = 1 + \tan^2 s$ turns $I$ into $\int_0^{\pi/2} 2 \, ds/\sqrt{1 + \cos^2 s}$, and use the trapezoidal rule with $4$, $8$ and $16$ equal steps. Why does it converge so fast?
3. Use `Loop` on the square with centre $-1/2$ and half side $3/4$, which goes round $-1$ and $0$. Compare the integral of $dx/y$ along its lift with $2I$.
:::

::: exercise exr:sdf-lean {level=2 lean=true}
The period of $dz/z$ round the unit circle is $2 \pi i$. Prove it in Lean with `circleIntegral.integral_sub_inv_of_mem_ball`.

```lean
import Mathlib.MeasureTheory.Integral.CircleIntegral

open Complex

example : (∮ z in C(0, 1), z⁻¹) = 2 * Real.pi * I := by
  sorry
```
:::
