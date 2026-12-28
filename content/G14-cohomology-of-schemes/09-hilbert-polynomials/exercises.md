---
title: Exercises
---

$k$ is a field. The coordinates are $x, y, z$ on $\mathbb{P}^2_k$ and $x, y, z, w$ on $\mathbb{P}^3_k$.

::: exercise exr:hpol-conic {level=1}
Show that a smooth conic in a plane of $\mathbb{P}^3_k$ and the double line $V_+(z, y^2)$ have the same Hilbert polynomial. Give a flat family over $\mathbb{A}^1_k$ that has the double line and a smooth conic as fibres.
:::

::: exercise exr:hpol-veronese {level=1}
Embed $\mathbb{P}^2_k$ in $\mathbb{P}^5_k$ by the six quadratic monomials. Find the Hilbert polynomial and the degree of the image.
:::

::: exercise exr:hpol-quintic {level=1}
A closed subscheme has the Hilbert polynomial $5m - 1$. Find its dimension, its degree, $p_a$ and the Gotzmann number.
:::

::: exercise exr:hpol-pair {level=1}
Two points of $\mathbb{A}^2_k$ come together: $(0, 0)$ and $(t, t^2)$, or $(0, 0)$ and $(t^2, t)$. Find the ideals of the two flat limits at $t = 0$.
:::

::: exercise exr:hpol-segre {level=2}
Let $X = \mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{P}^1$ over $k$ and $\mathcal{L} = \mathcal{O}(a, b, c)$. Compute $\chi(\mathcal{L})$ and $(\mathcal{L}^3)$. Find $a, b, c$ with $(\mathcal{L}^3) > 0$ for which $\mathcal{L}$ is not ample. Which subvariety shows this?
:::

::: exercise exr:hpol-double {level=2}
For $e \geq 0$ let $X_e \subset \mathbb{P}^3_k$ be defined by $x^2, xy, y^2, xz^e - yw^e$. Show that $P_{X_e}(m) = 2m + 1 + e$. What does this say about lower bounds for $p_a$?
:::

::: exercise exr:hpol-lines {level=2}
For $t \in \mathbb{A}^1_k$ let $L = V_+(x, y)$ and $L_t = V_+(x - tz, y - tw)$ in $\mathbb{P}^3_k$. Find the flat limit of $L \cup L_t$ at $t = 0$, and check your answer with @cor:hpol-limit.
:::

::: exercise exr:hpol-three-limits {level=2}
Let $\operatorname{char} k \neq 2$. Show that the subschemes of $\mathbb{A}^2_k$ with the ideals $(x^2, xy, y^2)$ and $(x^2 - y, xy, y^2)$ are flat limits of three different points that are not on a line. Show that they are not isomorphic.
:::

::: exercise exr:hpol-type-ab {level=2}
Let $C \subset \mathbb{P}^3_k$ be an effective divisor of type $(a, b)$, $a, b > 0$, on the quadric $\mathbb{P}^1 \times \mathbb{P}^1$. Show that $P_C(m) = (a + b)m + a + b - ab$. Which types with $a + b = d$ have the largest $p_a$?
:::

::: exercise exr:hpol-ample {level=2}
Let $X$ be a projective scheme over $k$, $\mathcal{L}$ an ample line bundle, and $Z \subseteq X$ an integral closed subscheme of dimension $d \geq 1$. Show that $(\mathcal{L}^d \cdot Z) > 0$.
:::

::: exercise exr:hpol-from-point {level=2}
Let $k$ be algebraically closed, $X \subset \mathbb{P}^n_k$ an integral curve of degree $d \geq 2$, and $x \in X$ a closed point at which $X$ is smooth. Show that the projection from $x$ extends to a morphism $\pi : X \to \mathbb{P}^{n-1}_k$. Let $X'$ be its image. Show that $d - 1 = \deg\pi \cdot \deg X'$. What do we get for a conic and for the twisted cubic?
:::

::: exercise exr:hpol-table {level=2 compute=true}
Use the package `examples/G14/hilbert`, or your own program. For each ideal find the Hilbert polynomial, the first $m$ from which on it is equal to the Hilbert function, and the Gotzmann number. In $\mathbb{P}^3$: $(x, y)$, $(xz, xw, yz, yw)$, $(xz, xw, yw)$, $(x^2, xy, y^2)$, $(x, y^4)$, $(x^2, y^2)$, $(xy)$. In $\mathbb{P}^2$: $(xy, xz, yz)$, $(x^2, xy)$, $(x^2, xy, xz)$. For which ideal is the first $m$ larger than the Gotzmann number minus $1$, and why is this possible?
:::

::: exercise exr:hpol-surface {level=3}
Show without @thm:hpol-macaulay that no closed subscheme of a projective space has the polynomial $m^2 + 1$. Assume that $k$ is infinite, cut twice with hyperplanes that avoid the associated points, and estimate Hilbert functions from below.
:::

::: exercise exr:hpol-nonreduced {level=3}
Let $A$ be a local Artin ring of length $\ell$ with the residue field $\kappa$, let $\mathcal{F}$ be a coherent sheaf on $\mathbb{P}^n_A$, and let $P_0$ be the Hilbert polynomial of its restriction to $\mathbb{P}^n_\kappa$. Show that the $A$-module $H^0(\mathcal{F}(m))$ has length at most $\ell P_0(m)$ for all large $m$. Show that equality holds for all large $m$ if and only if $\mathcal{F}$ is flat over $A$.
:::

::: exercise exr:hpol-points {level=3}
Let $k$ be infinite, and let $\Gamma \subset \mathbb{P}^n_k$ be a finite closed subscheme of length $r \geq 3$. Show that $H_\Gamma$ is strictly increasing until it reaches the value $r$. Deduce that $\mathcal{I}_\Gamma$ is $r$-regular, and that it is $(r - 1)$-regular if and only if $\Gamma$ does not lie on a line.
:::

::: exercise exr:hpol-genus-equality {level=3}
Let $X \subseteq \mathbb{P}^n_k$ be as in @thm:hpol-genus-bound with $d \geq 2$ and $p_a(X) = \frac{(d-1)(d-2)}{2}$. Show that $X$ lies in a plane.
:::

::: exercise exr:hpol-castelnuovo {level=4}
Let $X \subset \mathbb{P}^3_k$ be an integral curve of degree $d \geq 3$ over an algebraically closed field. Suppose that for some plane $H$ the scheme $X \cap H$ consists of $d$ reduced points, no three of them on a line. Prove Castelnuovo's bound
$$ p_a(X) \leq \begin{cases} (e - 1)^2 & d = 2e , \\ e(e - 1) & d = 2e + 1 . \end{cases} $$
Show that curves of the types $(e, e)$ and $(e, e + 1)$ on a quadric reach it.
:::

::: exercise exr:hpol-lean {level=2 lean=true}
A polynomial of degree at most $2$ with integral values at $0, 1, 2, \dots$ is an integral combination of $1$, $x$ and $\binom{x}{2}$. Prove this case of @lem:hpol-numerical in Lean.

```lean
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

theorem exists_int_coefficients (a b c : ℚ)
    (h : ∀ n : ℕ, ∃ z : ℤ, a * (n : ℚ) ^ 2 + b * n + c = z) :
    ∃ u v w : ℤ, ∀ x : ℚ, a * x ^ 2 + b * x + c = u + v * x + w * (x * (x - 1) / 2) := by
  sorry
```
:::

## Talk about it

1. The Hilbert polynomial is constant in a flat family, and the Hilbert function is not. Which of the two would you use to compare two schemes, and which one to describe one ideal?
2. Several proofs of this chapter cut with a hyperplane. What does the hyperplane have to avoid in each of them, and why does a small field cause no harm?
3. How would you explain an embedded point of a flat limit to a person who knows only pictures?

Project: list all monomial ideals in three variables whose subscheme has the constant polynomial $4$ and which are saturated. Which of them are initial ideals of four points in general position? Extend the Go package so that it finds the list.
