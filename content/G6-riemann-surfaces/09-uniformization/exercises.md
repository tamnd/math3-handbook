---
title: Exercises
---

::: exercise exr:unfm-automorphisms {level=1}
1. Find all automorphisms of $\mathbb{C}$ that commute with $T(z) = z + 1$.
2. Find all automorphisms of $\mathbb{C} \setminus \{ 0 \}$. Use the covering map $z \mapsto e^{2 \pi i z}$ and the proof of part 3 of @thm:unfm-quotients.
:::

::: exercise exr:unfm-green-examples {level=1}
1. For $a \in \mathbb{D}$, $a \neq 0$, find $G_a(0)$. Show that each level curve $G_a = t$ with $t > 0$ is a circle.
2. Find Green's function of $\mathbb{C} \setminus (- \infty, 0]$ with the pole $1$.
:::

::: exercise exr:unfm-curvature-examples {level=1}
Find the curvature of these metrics.

1. $|z|^a \, |dz|$ on $\mathbb{C} \setminus \{ 0 \}$, for real $a$.
2. $e^{|z|^2} \, |dz|$ on $\mathbb{C}$.
3. $\frac{|dz|}{\cos x}$ on the strip $|x| < \frac{\pi}{2}$, where $z = x + iy$.
:::

::: exercise exr:unfm-classify {level=1}
Which model covers each of these surfaces?

1. $\mathbb{D} \setminus \{ 0 \}$.
2. $\mathbb{C} \setminus \mathbb{Z}$.
3. The smooth plane quartic $x^4 + y^4 + z^4 = 0$ in $\mathbb{P}^2$.
4. The curve $xy = 1$ in $\mathbb{C}^2$.
:::

::: exercise exr:unfm-plane-not-disc {level=2}
Give three proofs that $\mathbb{C}$ and $\mathbb{D}$ are not biholomorphic, without Liouville's theorem for entire functions:

1. with Green's functions;
2. with automorphisms: show that any two automorphisms of $\mathbb{C}$ without fixed points commute, and that this is false for $H$;
3. with metrics: show that no conformal metric on $\mathbb{C}$ has every automorphism of $\mathbb{C}$ as an isometry.
:::

::: exercise exr:unfm-smooth-subharmonic {level=2}
1. Let $u$ be a smooth real function on $X$ with $\Delta u \geq 0$ in each chart. Show that $u$ is subharmonic. For a closed coordinate disc $B$ look at $u - u_B + \varepsilon |z|^2$.
2. Let $f$ be holomorphic on $X$. Compute $\Delta \log(1 + |f|^2)$ in a chart.
3. Deduce again that holomorphic functions on a compact Riemann surface are constant.
:::

::: exercise exr:unfm-no-green {level=2}
Show without @thm:unfm-green that these surfaces have no Green's function.

1. A compact Riemann surface. Look at the minimum.
2. The plane $\mathbb{C}$. Compare a positive $h$ with $\log(R/|z|)$.
:::

::: exercise exr:unfm-flat-cylinder {level=2}
Let $X = \mathbb{C} \setminus \{ 0 \}$ with the covering map $\pi(z) = e^z$.

1. Find the conformal metric $m$ on $X$ with $\pi^* m = |dz|$.
2. Find the length of the circle $|w| = r$ and the area of the ring $1 < |w| < R$. What does $X$ look like with this metric?
3. Repeat part 1 for the covering map $z \mapsto e^{2 \pi i z}$. What does this say about part 2 of @thm:unfm-curvature-metric for surfaces that are not hyperbolic?
:::

::: exercise exr:unfm-constant-maps {level=2}
1. Let $X$ be a Riemann surface that is not biholomorphic to $\mathbb{P}^1$. Show that each holomorphic map $\mathbb{P}^1 \to X$ is constant.
2. Show that each holomorphic map from a torus to a compact surface of genus $g \geq 2$ is constant.
:::

::: exercise exr:unfm-hyperbolic-maps {level=2}
1. Let $f \colon X \to Y$ be a holomorphic map of hyperbolic surfaces, with their hyperbolic metrics. Show that the length of $f \circ \gamma$ is at most the length of $\gamma$, for each piecewise smooth path $\gamma$ in $X$.
2. Show that the hyperbolic metric of $\mathbb{D} \setminus \{ 0 \}$ is $\frac{|dw|}{|w| \log(1/|w|)}$.
3. Find the length of the circle $|w| = r$ in this metric, and its limit as $r \to 0$.
:::

::: exercise exr:unfm-prove-perron {level=3}
Prove @thm:unfm-perron. Let $\mathcal{F}$ be a Perron family on $W$ with the envelope $s$, and $B \subset W$ a closed coordinate disc.

1. For $x_0 \in \operatorname{int} B$ find an increasing sequence in $\mathcal{F}$ that is harmonic on $\operatorname{int} B$ and whose limit at $x_0$ is $s(x_0)$.
2. Let $s(x_0) < \infty$. Show that the limit $w$ of the sequence is $s$ on all of $\operatorname{int} B$.
3. Complete the proof.
:::

::: exercise exr:unfm-prove-uniformization {level=3}
Let $X$ be a simply connected Riemann surface with Green's functions. Prove that $X$ is biholomorphic to $\mathbb{D}$.

1. Construct $f_p \colon X \to \mathbb{D}$ with $|f_p| = e^{-G_p}$.
2. Show that $G_p(q) = G_q(p)$ for $p \neq q$.
3. Show that $f_p$ is injective, and complete the proof.
:::

::: exercise exr:unfm-prove-picard {level=3}
1. Prove @thm:unfm-picard.
2. Let $f$ be an entire function such that $f \circ f$ has no fixed point. Show that $f(z) = z + b$ with $b \neq 0$. Look at $h(z) = \frac{f(f(z)) - z}{f(z) - z}$.
:::

::: exercise exr:unfm-curvature-comparison {level=3}
1. Let $\lambda \, |dz|$ be a conformal metric on $\mathbb{D}$ with curvature $K \leq -1$ at each point. Show that $\lambda(z) \leq \frac{2}{1 - |z|^2}$. For $r < 1$ compare $\lambda$ with $\lambda_r(z) = \frac{2r}{r^2 - |z|^2}$ on $|z| < r$, at a maximum of $\lambda/\lambda_r$.
2. Let $X$ be compact. Show that $X$ has at most one conformal metric with constant curvature $-1$.
:::

::: exercise exr:unfm-exhaustion {level=4 source=koebe1907}
Let $X$ be the union of simply connected open sets $\Omega_1 \subset \Omega_2 \subset \cdots$ that have Green's functions. Koebe found the map from $X$ as a limit of maps from the sets $\Omega_n$. Let $p \in \Omega_1$, and let $z$ be a chart with $z(p) = 0$.

1. Show that there are biholomorphic maps $f_n \colon \Omega_n \to \{ |w| < R_n \}$ with $f_n(p) = 0$ and $\frac{d f_n}{dz}(p) = 1$, and that $R_1 \leq R_2 \leq \cdots$.
2. An injective holomorphic function $F$ on $|\zeta| < R$ with $F(0) = 0$ and $F'(0) = 1$ satisfies $|F(\zeta)| \leq \frac{R^2 |\zeta|}{(R - |\zeta|)^2}$. You may use this without proof. Show that a subsequence of $(f_n)$ converges on $X$, uniformly on compact sets, to an injective holomorphic function $f$.
3. Show that $X$ is biholomorphic to $\mathbb{C}$ or to $\mathbb{D}$.
:::

::: exercise exr:unfm-algebraic-functions {level=4 source=poincare1883}
Poincaré's theorem of 1883 writes a many-valued function $y$ of $x$ by two single-valued functions of a third variable. Let $F(x, y)$ be an irreducible polynomial of positive degree in $y$, and let $X$ be its surface from @thm:brc-algebraic-function.

1. Show that there are a model $M$ and meromorphic functions $x(t)$, $y(t)$ on $M$ with $F(x(t), y(t)) = 0$. Show that they are invariant under a group $\Gamma \cong \pi_1(X)$ of automorphisms of $M$ that acts without fixed points.
2. What kind of functions are $x(t)$ and $y(t)$ if $X$ has genus $0$, and if it has genus $1$?
3. Let $X$ have genus $g \geq 2$, and let $x(t)$, $y(t)$ be meromorphic functions on $\mathbb{C}$ with $F(x(t), y(t)) = 0$. Show that both are constant.
:::

::: exercise exr:unfm-compute {level=2 compute=true}
Use the function `Green` of the package `uniformize` with the tolerance $10^{-9}$.

1. Let $n = 80$. Find the value at the point $(\frac{1}{2}, 0)$ for the unit disc and for the whole square. Why must the second value be larger, up to the error of the method?
2. Take the step of the grid as the unit of length, so that the unit disc has the radius $n/2$. Find the values for the disc four steps from the centre, for $n = 20$, $40$ and $80$. Which property of $\mathbb{C}$ do you see?
:::

::: exercise exr:unfm-lean {level=2 lean=true}
Show in Lean that $\exp$ is a covering map from $\mathbb{C}$ to $\mathbb{C} \setminus \{ 0 \}$, and find its fibres. The first statement is in Mathlib.

```lean
import Mathlib.Analysis.Complex.CoveringMap

example : IsCoveringMap
    (fun z : ℂ ↦ (⟨Complex.exp z, z.exp_ne_zero⟩ : {z : ℂ // z ≠ 0})) := by
  sorry

example (z w : ℂ) : Complex.exp z = Complex.exp w ↔
    ∃ n : ℤ, z = w + n * (2 * Real.pi * Complex.I) := by
  sorry
```
:::
