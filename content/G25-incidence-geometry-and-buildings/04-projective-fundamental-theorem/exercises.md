---
title: Exercises
---

::: exercise exr:fprj-frame-five {level=1}
In $\mathbf{P}^2(\mathbb{F}_5)$ let $A_1 = [1 : 1 : 0]$, $A_2 = [0 : 1 : 1]$, $A_3 = [1 : 0 : 1]$ and $A_4 = [1 : 2 : 2]$.

1. Show that these four points form a frame.
2. Find a matrix $A$ that maps $[e_1]$, $[e_2]$, $[e_3]$, $[e_1 + e_2 + e_3]$ to $A_1$, $A_2$, $A_3$, $A_4$ in this order.
3. How many matrices do this?
:::

::: exercise exr:fprj-cubes-nine {level=1}
Let $\varphi[x_1 : x_2 : x_3] = [x_1^3 : x_2^3 : x_3^3]$ on $\mathbf{P}^2(\mathbb{F}_9)$.

1. Is $\varphi$ well defined and a collineation? How many points does it fix?
2. Answer the same questions for $[x_1 : x_2 : x_3] \mapsto [x_1^2 : x_2^2 : x_3^2]$.
:::

::: exercise exr:fprj-frames-three {level=1}
Count the ordered frames of $\mathbf{P}^2(\mathbb{F}_3)$ directly: choose the four points one after the other, and count the choices for each. Compare your number with the table of @sec:fprj-groups.
:::

::: exercise exr:fprj-orders {level=1}
1. Compute $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_8)|$ and $|\mathrm{P}\Gamma\mathrm{L}_3(\mathbb{F}_9)|$.
2. For which $q \le 9$ is each collineation of $\mathbf{P}^2(\mathbb{F}_q)$ a projective transformation?
:::

::: exercise exr:fprj-complex {level=2}
1. Let $f \colon \mathbb{C}^2 \to \mathbb{C}^2$ be a bijective semilinear map that is not linear, with $f(e_1) = e_1$ and $f(e_2) = e_2$. Show that $f(x) = \sigma(x)$ for an automorphism $\sigma \ne 1$ of $\mathbb{C}$.
2. Show that the continuous automorphisms of $\mathbb{C}$ are the identity and complex conjugation.
:::

::: exercise exr:fprj-rationals {level=2}
Show that each collineation of $\mathbf{P}^2(\mathbb{Q})$ is $[x] \mapsto [Ax]$ for a matrix $A \in \mathrm{GL}_3(\mathbb{Q})$, and that two matrices give the same collineation if and only if one is a multiple of the other.
:::

::: exercise exr:fprj-central-linear {level=2}
Let $\dim V \ge 3$, and let $\varphi$ be a collineation of $\mathbf{P}(V)$ that fixes each point of a hyperplane $H$, as in @def:vebl-central. Show that $\varphi = \mathbf{P}(g)$ for a linear bijection $g$, even when $D$ is not commutative.
:::

::: exercise exr:fprj-affine-two {level=2}
1. Show that each bijection of $\mathbb{F}_2^2$ is an affine map.
2. Show that each bijection of $\mathbb{F}_2^3$ maps lines onto lines, and that a bijection that exchanges two points and fixes the other six is not affine. How many bijections of $\mathbb{F}_2^3$ are affine?
:::

::: exercise exr:fprj-harmonic-small {level=2}
For $q = 3$ and $q = 5$, how many bijections of $\mathbf{P}^1(\mathbb{F}_q)$ map harmonic quadruples to harmonic quadruples? Give the reason without a computer, and compare with the number of all bijections.
:::

::: exercise exr:fprj-symplectic {level=2}
Over a field $F$ let $B(x, y) = x_1y_2 - x_2y_1 + x_3y_4 - x_4y_3$ on $F^4$, and let $\pi$ be its polarity of $\mathbf{P}^3(F)$.

1. Show that each point $P$ lies on its polar plane $\pi(P)$.
2. Show that $\pi(L) = L$ for each line $L$ with $P \subseteq L \subseteq \pi(P)$. How many such lines go through $P$ when $F = \mathbb{F}_q$?
3. Let $\pi'$ be any polarity of $\mathbf{P}^3(D)$ such that each point lies on its polar plane. Show that $D$ is a field and that $\pi'$ comes from an alternating form.
:::

::: exercise exr:fprj-seven {level=2}
Over $\mathbb{F}_7$ let $B(x, y) = x^{\mathsf{T}}Gy$ with
$$ G = \begin{pmatrix} 1 & 1 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$

1. Show that $U \mapsto U^{\perp}$ is a correlation of $\mathbf{P}^2(\mathbb{F}_7)$.
2. Is it a polarity?
3. How many points $P$ lie on their image $P^{\perp}$?
:::

::: exercise exr:fprj-polarities-two {level=2 compute=true}
Use `Polarities` and `SymmetricInvertible` of `examples/G25/collineations`.

1. Count the polarities of $\mathbf{P}^2(\mathbb{F}_2)$.
2. Count the symmetric invertible $3 \times 3$ matrices over $\mathbb{F}_2$, and explain with @thm:fprj-birkhoff-von-neumann why the two numbers agree.
3. How many absolute points has each polarity, and how do they lie?
:::

::: exercise exr:fprj-lean-map {level=2 lean=true}
Mathlib writes `Projectivization K V` for the set of the points of $\mathbf{P}(V)$, where the scalars act on the left. For an injective linear map `f`, the map of points is `Projectivization.map f hf`. Prove in Lean that a linear bijection gives an injective map of points.

```lean
import Mathlib

open Projectivization

theorem map_injective_of_equiv {K V W : Type*} [DivisionRing K]
    [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    (f : V ≃ₗ[K] W) :
    Function.Injective (map (f : V →ₗ[K] W) f.injective) := by
  sorry
```

Take two points with `induction p using ind`, and use `map_mk` and `mk_eq_mk_iff`. A shorter way goes through `Projectivization.map_injective`.
:::

::: exercise exr:fprj-translations {level=3}
Let $F$ be a field and $a, b \in F^{\times}$. Let $t_a$ be the map $x \mapsto x + a$ of $\mathbf{P}^1(F)$, with $t_a(\infty) = \infty$.

1. Show that $t_a$ and $t_b$ are conjugate in $\mathrm{PGL}_2(F)$.
2. Show that they are conjugate in the image of $\mathrm{SL}_2(F)$ if and only if $b/a$ is a square in $F$.
3. Over $\mathbb{F}_5$, which $t_b$ are conjugate to $t_1$ in the image of $\mathrm{SL}_2(\mathbb{F}_5)$?
:::

::: exercise exr:fprj-quaternion-automorphisms {level=3}
Let $\mathbb{H}$ be the quaternions.

1. Show that each automorphism $\tau$ of $\mathbb{H}$ is the identity on $\mathbb{R}$, and that it maps $i$ and $j$ to two quaternions $u$, $v$ with $u^2 = v^2 = -1$ and $uv = -vu$.
2. Show that $\tau$ is inner.
3. Deduce that each collineation of $\mathbf{P}^2(\mathbb{H})$ is in $\mathrm{PGL}_3(\mathbb{H})$, and describe the collineations that fix each point of the standard frame.
:::

::: exercise exr:fprj-staudt-two {level=3}
1. Show that the statement of @thm:fprj-von-staudt is false for $F = F' = \mathbb{F}_8$.
2. Let $F$ be any field of characteristic $2$. For which $F$ is the statement true?
:::

::: exercise exr:fprj-polarity-plane {level=3}
1. Let $\pi$ be a polarity of $\mathbf{P}^2(D)$. Show that $D$ has an anti-automorphism $\sigma$ with $\sigma^2 = 1$.
2. Find a polarity of $\mathbf{P}^2(\mathbb{H})$ without absolute points.
3. Find an anti-automorphism $\sigma$ of $\mathbb{H}$ with $\sigma^2 = 1$ that is not $\alpha \mapsto \bar\alpha$.
:::

## Talk about it

- A collineation keeps only lines, but it comes with a map of scalars. Where in the proof of @thm:fprj-fundamental do the sums come from, and where the products?
- On a line, von Staudt uses harmonic quadruples in place of lines. Which other structure on a line would you try?
- A polarity is a geometric object, and a form is algebra. Which of the two is easier to count over $\mathbb{F}_2$?
- *Teach it.* Draw two points $A$, $B$ and a line parallel to $AB$ on paper. Let your listeners find the midpoint of $A$ and $B$ with a ruler only, by the quadrangle of @fig:fprj-harmonic.
- Project: Extend the program to $\mathbf{P}^3(\mathbb{F}_2)$, and count its polarities. Sort them by the kind of form that @thm:fprj-birkhoff-von-neumann gives.
