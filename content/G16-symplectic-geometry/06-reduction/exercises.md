---
title: Exercises
---

::: exercise exr:redu-translation {level=1}
Let $\mathbb{R}$ act on $\mathbb{R}^{2n}$ by $q_1 \mapsto q_1 + t$. Find the moment map $\mu$ with $\mu(0) = 0$, and describe $\mu^{-1}(c)/\mathbb{R}$ with its form in coordinates.
:::

::: exercise exr:redu-sphere-levels {level=1}
The circle turns the unit sphere with $\mu = 2\pi h$. For which $c$ is the level empty, and for which is the action on it free? What is the reduced space then?
:::

::: exercise exr:redu-poles {level=1}
The circle turns $S^2$ and acts on $T^*S^2$. Show that exactly two points of $\mu^{-1}(0)$ have a nontrivial stabilizer.
:::

::: exercise exr:redu-stiefel-dimension {level=1}
Compute the dimension of the reduced space of @ex:redu-grassmannian from $\dim M - 2\dim G$. When is it $0$?
:::

::: exercise exr:redu-two-spheres {level=2}
The circle turns both factors of $S^2 \times S^2$, with the form $\sigma \oplus \sigma$ and $\mu = 2\pi(h_1 + h_2)$. At which levels is the action free? Show that the reduced space at such a level $c$ is a sphere of area $4\pi - \lvert c\rvert$.
:::

::: exercise exr:redu-scaled-fs {level=2}
Let $r > 0$. Show that the reduced space of $\mathbb{C}^{n+1}$ at the level $\pi r^2$ of $\pi\lvert z\rvert^2$ is $(\mathbb{C}P^n, r^2\omega_{\mathrm{FS}})$, and that a line has the area $\pi r^2$ in it.
:::

::: exercise exr:redu-central-force {level=2}
Let $H = \frac{\lvert p\rvert^2}{2m} + V(\lvert q\rvert)$ on $\{ q \ne 0 \} \subset T^*\mathbb{R}^3$, and $\eta \in \mathbb{R}^3$ with $\lvert\eta\rvert = \ell > 0$. Show that $M//_\eta SO(3)$ has the coordinates $r = \lvert q\rvert > 0$ and $p_r = p \cdot q/r$, the form $dr \wedge dp_r$ and the energy $\frac{p_r^2}{2m} + V(r) + \frac{\ell^2}{2mr^2}$.
:::

::: exercise exr:redu-triangles {level=2}
Let each of $r_1, r_2, r_3 > 0$ be smaller than the sum of the others. Show that the space of the triangles with these sides is one point.
:::

::: exercise exr:redu-lagrangian {level=2}
In @thm:redu-mwm let $L \subset \mu^{-1}(0)$ be a closed embedded Lagrangian submanifold of $M$ with $gL = L$ for all $g$. Show that $L/G$ is a Lagrangian submanifold of $M//G$.
:::

::: exercise exr:redu-torus {level=2}
Let $T^n$ act on $T^*T^n$ by lifted translations. Find all reduced spaces.
:::

::: exercise exr:redu-ellipsoid {level=2}
Let $C = \{ \pi\lvert z_1\rvert^2/a + \pi\lvert z_2\rvert^2/b = 1 \} \subset \mathbb{C}^2$ with $a/b$ irrational. Find the closure of each leaf of $C$. Show that the space of the leaves is not Hausdorff.
:::

::: exercise exr:redu-hopf-class {level=2}
Let $t \cdot z = e^{-2\pi it}z$ on $S^3$. Show that $\alpha_z(v) = \frac{1}{2\pi}\langle -iz, v\rangle$ is a connection form and that $\beta = -\frac1\pi\omega_{\mathrm{FS}}$. What is the integral of $\beta$ over $\mathbb{C}P^1$?
:::

::: exercise exr:redu-finite {level=2}
Let a finite group $\Gamma$ act freely on $(M, \omega)$ by symplectomorphisms. Show that $M/\Gamma$ has a symplectic form that pulls back to $\omega$. Why does this fail for the antipodal map of $(S^2, \sigma)$?
:::

::: exercise exr:redu-equal-sides {level=3}
Consider the polygons with four sides of length $1$. Show that $SO(3)$ acts freely on $\mu^{-1}(0)$ except on the polygons in a line, and that these are three points of the quotient. Which diagonals $d$ do they have?
:::

::: exercise exr:redu-monopole {level=3}
The circle acts on $T^*S^3$ by the lift of the action of @exr:redu-hopf-class. Show that the reduced space at the level $c$ is $T^*\mathbb{C}P^1$ with the form $\omega_{\mathrm{can}} + \frac c\pi\tau^*\omega_{\mathrm{FS}}$. Which function does $\frac12\lvert p\rvert^2$ become? For which $c$ is the form exact?
:::

::: exercise exr:redu-two-cuts {level=4 source=lerman1995}
Let $\mu([z]) = \pi\sum_{j \le n}\lvert z_j\rvert^2/\lvert z\rvert^2$ on $\mathbb{C}P^n$, and let $0 < c < \pi$.

1. Find the circle action, and show that it is free where $0 < \mu < \pi$.
2. Show that the cut $\{\mu \le c\}$ is $(\mathbb{C}P^n, \frac c\pi\omega_{\mathrm{FS}})$ and that the other cut is a blow-up.
3. Compute both volumes and their sum.
4. Show that $M//_cS^1$ lies in the two cuts with normal bundles that are complex conjugates of each other.
:::

::: exercise exr:redu-sampling {level=2 compute=true}
Let $A$ be the area of the space of the quadrilaterals with the sides $r_j$, and let $V_\varepsilon$ be the volume of $\{\lvert\sum r_ju_j\rvert < \varepsilon\}$ in the product of the four spheres. For small $\varepsilon$ we have $V_\varepsilon \approx 8\pi^2 \cdot \frac{4\pi}{3}\varepsilon^3 \cdot A$, where $8\pi^2$ is the volume of $SO(3)$. Estimate $A$ by sampling for the sides $1, 2, 2, 2.5$, and compare with @eq:redu-diagonal-range.
:::

::: exercise exr:redu-lean-quotient {level=2 lean=true}
Let $\omega$ be alternating on $V$, and let $K = W^\omega = \{ v : \omega(v, w) = 0 \text{ for all } w \in W \}$. Prove that $\omega$ gives a form without a kernel on $W/(W \cap K)$. For a coisotropic $W$ this is $W/W^\omega$.

```lean
example (V : Type*) [AddCommGroup V] [Module ℝ V]
    (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (alt : ∀ v, B v v = 0)
    (W K : Submodule ℝ V) (hK : ∀ v, v ∈ K ↔ ∀ w ∈ W, B v w = 0) :
    ∃ C : (W ⧸ K.comap W.subtype) →ₗ[ℝ]
          (W ⧸ K.comap W.subtype) →ₗ[ℝ] ℝ,
      (∀ v w : W, C (Submodule.Quotient.mk v)
          (Submodule.Quotient.mk w) = B v w) ∧
      ∀ x, (∀ y, C x y = 0) → x = 0 := by
  sorry
```
:::
