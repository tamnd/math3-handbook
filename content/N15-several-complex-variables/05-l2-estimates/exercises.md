---
title: Exercises
---

::: exercise exr:dbar-gauss-adjoint {level=1}
Let $\varphi = \lvert z \rvert^2$ on $\mathbb{C}$.

1. Compute $- \delta \alpha$ for $\alpha = z^k \bar z^m$ with integers $k, m \ge 0$.
2. Check @eq:dbar-parts-one for $\alpha = \bar z$ and $v = \bar z^2$.
:::

::: exercise exr:dbar-bar-form {level=1}
Let $f = \bar z \, d\bar z$ on $\mathbb{C}$ and $\varphi = t \lvert z \rvert^2$ with $t > 0$. Find the minimal solution and both sides of @eq:dbar-one-bound. Why does the quotient of the two sides not depend on $t$?
:::

::: exercise exr:dbar-monomials {level=1}
Let $\varphi = \lvert z \rvert^2$ on $\mathbb{C}$ and $k \ge 0$.

1. Find the minimal solution of $\bar\partial u = \bar z^k \, d\bar z$ and its norm. Compare it with the bound.
2. Do the same for $\bar\partial u = z^k \, d\bar z$. Show that @eq:dbar-one-bound is an equality.
:::

::: exercise exr:dbar-log-levi {level=1}
Let $n = 1$ and $\varphi = \log(1 + \lvert z \rvert^2)$. Find $\lvert f \rvert_\varphi^2$ and write down what @thm:dbar-one-variable says on $\mathbb{C}$. Compute both sides for $f = (1 + \lvert z \rvert^2)^{-2}$ and $u = \bar z / (1 + \lvert z \rvert^2)$.
:::

::: exercise exr:dbar-derivative-domains {level=2}
Let $H^1$ be the set of all $u(x) = c + \int_0^x h(t) \, dt$ on $[0, 1]$ with $c \in \mathbb{C}$ and $h \in L^2(0, 1)$, and $u' = h$. Let $H^1_0$ be the set of all $u \in H^1$ with $u(0) = u(1) = 0$. In $L^2(0, 1)$ let $A u = u'$ on $\operatorname{dom} A = H^1$, and let $A_0$ be the same on $H^1_0$. Show that $A_0^* = - \frac{d}{dx}$ on $H^1$ and $A^* = - \frac{d}{dx}$ on $H^1_0$. Compare this with @ex:dbar-boundary-condition.
:::

::: exercise exr:dbar-double-adjoint {level=2}
Let $T \colon H_1 \to H_2$ be closed and densely defined. Show that $\operatorname{dom} T^*$ is dense in $H_2$ and that $T^{**} = T$.
:::

::: exercise exr:dbar-range-not-closed {level=2}
Let $T$ be the bounded operator on $\ell^2$ with $T e_k = \frac1k e_k$ for $k \ge 1$. Show that its range is dense and not closed. For $g = \sum_k \frac1k e_k$, show in two ways that $T u = g$ has no solution: with coordinates, and with @eq:dbar-dual-bound.
:::

::: exercise exr:dbar-parts {level=2}
1. Prove both formulas of @eq:dbar-parts.
2. Let $\Omega = \mathbb{C}^n$ and $\varphi = \lvert z \rvert^2$. Show that they hold for all polynomials $v$ and $w$ in $z_j$ and $\bar z_j$.
:::

::: exercise exr:dbar-zero-origin {level=2}
Let $f \in C^\infty(\mathbb{C})$ with $I = \int_{\mathbb{C}} \lvert f \rvert^2 \lvert z \rvert^{-2} e^{-\lvert z \rvert^2} \, d\lambda < \infty$. Use only @thm:dbar-one-variable, and not @thm:dbar-singular, to find a smooth solution of $\bar\partial u = f$ on $\mathbb{C}$ with $u(0) = 0$ and $\int_{\mathbb{C}} \lvert u \rvert^2 \lvert z \rvert^{-2} e^{-\lvert z \rvert^2} \, d\lambda \le I$.
:::

::: exercise exr:dbar-poincare {level=2}
Let $\Omega \subseteq \mathbb{C}^n$ be an open set in a ball of radius $R$, and let $\alpha \in C^2(\Omega)$ have compact support. Show that
$$ \int_\Omega \lvert \alpha \rvert^2 \, d\lambda \le \frac{e R^2}{n} \int_\Omega \lvert \bar\partial \alpha \rvert^2 \, d\lambda . $$
Hint: use the weight $- t \lvert z - a \rvert^2$, whose Levi form is negative.
:::

::: exercise exr:dbar-strip {level=2}
Let $D$ be an open subset of the strip $\{ \lvert \operatorname{Im} z \rvert < 1 \}$ and $f \in L^2(D)$. Show that $\bar\partial u = f$ has a solution with $\int_D \lvert u \rvert^2 d\lambda \le 2 e \int_D \lvert f \rvert^2 d\lambda$. Which factor do we get for the rectangle $\{ \lvert \operatorname{Re} z \rvert < L, \ \lvert \operatorname{Im} z \rvert < 1 \}$ from the weights $t \lvert z \rvert^2$?
:::

::: exercise exr:dbar-ball {level=2}
Find the minimal solution of $\bar\partial u = d\bar z_1$ on the ball $B_n$ with the weight 0, and compute its norm.
:::

::: exercise exr:dbar-compute {level=2 compute=true}
1. Write a program that finds the least value of the bound @eq:dbar-disc-bound.
2. For $f = \sum_{j=0}^m a_j \lvert z \rvert^{2j}$ on $\Delta$ find the minimal solution for the weight 0. Compute the largest quotient $\int_\Delta \lvert u \rvert^2 / \int_\Delta \lvert f \rvert^2$ over all $a$, for $m = 0, 1, \ldots, 4$. Compare it with part 1.
:::

::: exercise exr:dbar-bounded {level=2}
Let $\Omega \subset \mathbb{C}^n$ be a bounded pseudoconvex set of diameter $R$, and let $f \in L^2_{(0,q)}(\Omega, 0)$ with $\bar\partial f = 0$. Show that there is a solution of $\bar\partial u = f$ with $\int_\Omega \lvert u \rvert^2 d\lambda \le \frac{e R^2}{q} \int_\Omega \lvert f \rvert^2 d\lambda$.
:::

::: exercise exr:dbar-exact-q {level=3}
Let $f$ and $u$ be as in @ex:dbar-sharp-q, and let $T$ be the operator with all weights equal to $\varphi = \lvert z \rvert^2$ on $\mathbb{C}^n$.

1. Show that the formula for $T^*$ gives $T^* f = q u$.
2. Let $v \in L^2_{(0,q-1)}(\mathbb{C}^n, \varphi)$ be a solution of $\bar\partial v = f$. Show with cut-off functions that $(f, f)_\varphi = (q u, v)_\varphi$.
3. Conclude that $\lVert v \rVert_\varphi^2 \ge \frac{\pi^n}{q}$, with equality only for $v = u$.
:::

::: exercise exr:dbar-entire-value {level=3}
Let $\varphi \in \operatorname{PSH}(\mathbb{C}^n)$, and let $e^{-\varphi}$ be integrable on a neighborhood of $a$. Show that there is an entire function $F$ with $F(a) = 1$ and
$$ \int_{\mathbb{C}^n} \lvert F \rvert^2 e^{-\varphi} \, (1 + \lvert z \rvert^2)^{-n-2} \, d\lambda < \infty . $$
:::

::: exercise exr:dbar-donnelly-fefferman {level=4}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex and $\varphi \in C^\infty(\Omega)$ plurisubharmonic. Let $\psi \in C^\infty(\Omega)$ be real with a positive definite Levi form and $\lvert \bar\partial \psi \rvert_\psi \le 1$ on $\Omega$. Donnelly and Fefferman found that the factor $e^{-\psi}$ can then be left out of the estimate [@donnellyfefferman1983]. Prove this form of their theorem: if $\bar\partial f = 0$ and $\int_\Omega \lvert f \rvert_\psi^2 e^{-\varphi} d\lambda < \infty$, there is $u$ with $\bar\partial u = f$ and
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le 4 \int_\Omega \lvert f \rvert_\psi^2 \, e^{-\varphi} \, d\lambda . $$
The idea of the steps is from [@berndtssoncharpentier2000].

1. Show that $\psi = - \log(1 - \lvert z \rvert^2)$ on $\Delta$ satisfies the hypothesis. What does the theorem say for $\varphi = 0$?
2. Let $\psi$ be bounded and $0 < t < 2$. Let $u$ be the minimal solution for the weight $\varphi + t\psi$. Show that $v = u e^{t \psi}$ is the minimal solution of $\bar\partial v = e^{t\psi} (f + t u \, \bar\partial \psi)$ for the weight $\varphi + 2t\psi$.
3. Apply @thm:dbar-hormander to $v$ and choose $t = \frac12$.
4. Remove the hypothesis that $\psi$ is bounded.
:::

::: exercise exr:dbar-lean {level=2 lean=true}
Prove @lem:dbar-functional in Lean for bounded operators. In Mathlib `adjoint T` is $T^*$, and `inner ℂ g f` is linear in `f`. The theorems `Submodule.exists_add_mem_mem_orthogonal` and `exists_extension_norm_eq` help for the two steps.

```lean
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.Normed.Module.HahnBanach

open ContinuousLinearMap InnerProductSpace

variable {H₁ H₂ H₃ : Type*}
  [NormedAddCommGroup H₁] [InnerProductSpace ℂ H₁] [CompleteSpace H₁]
  [NormedAddCommGroup H₂] [InnerProductSpace ℂ H₂] [CompleteSpace H₂]
  [NormedAddCommGroup H₃] [InnerProductSpace ℂ H₃]

theorem exists_solution (T : H₁ →L[ℂ] H₂) (S : H₂ →L[ℂ] H₃) (hST : ∀ u, S (T u) = 0)
    {g : H₂} (hg : S g = 0) {C : ℝ} (hC : 0 ≤ C)
    (h : ∀ f, S f = 0 → ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖) :
    ∃ u, T u = g ∧ ‖u‖ ≤ C := by
  sorry
```
:::

## Talk about it

- The proof of Hörmander's theorem gives a solution and no formula for it. What do we gain, and what do we lose, if we compare it with the Cauchy transform?
- A friend says: "A larger weight function $\varphi$ makes the left side of the estimate smaller, so we can always choose $\varphi$ large." What happens to the right side, and what does the Levi form do?
- In the proof the weights grow fast near the boundary. Where does this stop to matter, and where does pseudoconvexity enter?
