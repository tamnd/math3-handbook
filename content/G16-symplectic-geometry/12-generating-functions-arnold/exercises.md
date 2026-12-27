---
title: Exercises
---

::: exercise exr:genf-shear {level=1}
Let $\varphi(x, y) = (x + a\sin 2\pi y, y)$ on $T^2$ with $a > 0$. Find the contractible fixed points and all fixed points. Is $\varphi$ nondegenerate?
:::

::: exercise exr:genf-circle {level=1}
Show that each smooth function on $S^1$ has at least two critical points, and give one with exactly two.
:::

::: exercise exr:genf-cosines {level=1}
Find the critical points of $\cos 2\pi x + \cos 2\pi y$ on $T^2$ with their indices and values. How many are there of each index?
:::

::: exercise exr:genf-translations {level=1}
Which translations of $T^{2n}$ are in $\operatorname{Ham}(T^{2n})$? Use @thm:genf-arnold-torus.
:::

::: exercise exr:genf-rotation {level=1}
Let $\varphi$ be the rotation of $S^2$ around an axis by $2\pi\alpha$ with $\alpha$ irrational. Show that $\varphi \in \operatorname{Ham}(S^2)$ and that the two poles are the only periodic points.
:::

::: exercise exr:genf-linear {level=2}
Let $\Phi$ be a symplectic matrix of size $2n$ with the blocks $x' = Ax + By$, $y' = Cx + Dy$ and $A$ invertible. Find a quadratic form $V(x', y)$ with @eq:genf-step. For $n = 1$, which symplectic matrices have $A = 0$, and why do they have no such $V$?
:::

::: exercise exr:genf-short-orbit {level=2}
Let $H$ be a Hamiltonian on $T^2$, and let all orbits of its flow for $0 \le t \le 1$ have a length less than $1$. Show that all fixed points of $\varphi_H$ are contractible. Give a map in $\operatorname{Ham}(T^2)$ with a fixed point whose orbit is a closed curve of length exactly $1$ that is not contractible.
:::

::: exercise exr:genf-one-step {level=2}
Let $\Phi$ be a small map of $\mathbb{R}^{2n}$ with a periodic $V$. Write the discrete action for $N = 1$, and deduce that $\Phi$ has at least $2n + 1$ fixed points on $T^{2n}$ from @rem:genf-compact.
:::

::: exercise exr:genf-spheres {level=2}
Find the cup length over $\mathbb{F}_2$ and the sum of the dimensions of the cohomology for $S^{d_1} \times \dots \times S^{d_l}$ with all $d_i \ge 1$.
:::

::: exercise exr:genf-least {level=2}
Show that the least number of critical points of a smooth function on $T^2$ is $3$ and that the least number for a Morse function is $4$.
:::

::: exercise exr:genf-inverse {level=2}
Let $\varphi \in \operatorname{Ham}(T^{2n})$. Compare the contractible fixed points of $\varphi$ and of $\varphi^{-1}$. Compare the actions for a Hamiltonian $H_t$ of $\varphi$ and for $-H_{1 - t}$.
:::

::: exercise exr:genf-no-fixed-point {level=2}
Give a symplectomorphism of $T^2$ that is isotopic to the identity, is not a translation and has no fixed point. Compute the mean of its displacement.
:::

::: exercise exr:genf-arctan {level=3}
Find a smooth function on $S^1 \times \mathbb{R}$ with bounded derivatives of all orders and without critical points that is itself bounded. Which step of the proof of @thm:genf-cuplength fails?
:::

::: exercise exr:genf-periodic {level=3}
Let $\varphi \in \operatorname{Ham}(T^{2n})$ and $k \ge 1$. Show that $\varphi^k$ has at least $2n + 1$ fixed points, and at least $4^n$ if all contractible fixed points of $\varphi^k$ are nondegenerate. Why does this not give points with the least period $k$? Give an example.
:::

::: exercise exr:genf-closed-form {level=3}
Let $\alpha$ be a closed $1$-form on $T^n$ and $\Gamma_\alpha \subset T^*T^n$ its graph. Show that $\Gamma_\alpha = \varphi(O)$ for some $\varphi \in \operatorname{Ham}(T^*T^n)$ exactly if $\alpha$ is exact.
:::

::: exercise exr:genf-ergodic {level=4 source=fayadkatok2004}
Fayad and Katok construct a diffeomorphism $f$ of $S^2$ that has exactly three ergodic invariant probability measures: the normalized area and the point masses at the two poles. It is a limit in the $C^\infty$ topology of maps $h_k \circ R_k \circ h_k^{-1}$ with rotations $R_k$ around the axis and area-preserving diffeomorphisms $h_k$. Use this to show that $f$ has exactly two fixed points and no other periodic point. Show that $f \in \operatorname{Ham}(S^2)$.
:::

::: exercise exr:genf-compute {level=3 compute=true}
Let $n = 1$, $N = 4$ and $V_j(x', y) = -\frac1{10\pi}\bigl( \cos 2\pi(y + \frac j4) + \cos 2\pi(x' + \frac j8) \bigr)$ for $j = 0, \dots, 3$. Start Newton's method for the discrete action at the paths of the points of a grid with $24^2$ points, and accept a gradient of size less than $10^{-11}$. Find the critical points on $X_4$ with their values and indices. Compare with @prop:genf-morse-inequality.
:::

::: exercise exr:genf-lean {level=2 lean=true}
Prove in Lean for $n = 1$ and $N = 2$ that the derivatives of the discrete action vanish exactly at the discrete Hamiltonian paths. Here `a j` and `b j` stand for $\partial_xV_j$ and $\partial_yV_j$ at $(x_{j + 1}, y_j)$.

```lean
example (V₀ V₁ : ℝ → ℝ → ℝ) (x₀ y₀ x₁ y₁ a₀ b₀ a₁ b₁ : ℝ)
    (ha₀ : HasDerivAt (fun x => V₀ x y₀) a₀ x₁) (hb₀ : HasDerivAt (fun y => V₀ x₁ y) b₀ y₀)
    (ha₁ : HasDerivAt (fun x => V₁ x y₁) a₁ x₀) (hb₁ : HasDerivAt (fun y => V₁ x₀ y) b₁ y₁)
    (A : ℝ → ℝ → ℝ → ℝ → ℝ)
    (hA : A = fun x y x' y' => y * (x' - x) - V₀ x' y + (y' * (x - x') - V₁ x y')) :
    (HasDerivAt (fun x => A x y₀ x₁ y₁) 0 x₀ ∧ HasDerivAt (fun y => A x₀ y x₁ y₁) 0 y₀ ∧
      HasDerivAt (fun x => A x₀ y₀ x y₁) 0 x₁ ∧ HasDerivAt (fun y => A x₀ y₀ x₁ y) 0 y₁) ↔
    (x₁ = x₀ + b₀ ∧ y₁ = y₀ - a₀) ∧ (x₀ = x₁ + b₁ ∧ y₀ = y₁ - a₁) := by
  sorry
```
:::
