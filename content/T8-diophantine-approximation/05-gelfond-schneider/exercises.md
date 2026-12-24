---
title: Exercises
---

::: exercise exr:dgsc-i-to-i {level=1}
Show that all values of $i^i$ are real and transcendental.
:::

::: exercise exr:dgsc-house-sum {level=1}
Find the house of $\sqrt2 + \sqrt3$ and of $(1 + \sqrt2) - \sqrt2$. Then show $\operatorname{house}(x + y) \geq \operatorname{house}(x) - \operatorname{house}(y)$ for elements of a number field.
:::

::: exercise exr:dgsc-siegel-sharp {level=1}
Let $A \geq 2$. Show that each nonzero integer solution of $Ax_1 - (A-1)x_2 = 0$ has $\lvert x\rvert_\infty \geq A$. Compare this with @lem:dgsc-siegel.
:::

::: exercise exr:dgsc-tower {level=1}
Compute $\bigl(\sqrt2^{\sqrt2}\bigr)^{\sqrt2}$. Is this a contradiction to @thm:dgsc-main?
:::

::: exercise exr:dgsc-log-elementary {level=2}
Show without the theorems of this chapter that $\log3/\log2$ is irrational. For which integers $a, b \geq 2$ is $\log a/\log b$ rational?
:::

::: exercise exr:dgsc-two-logarithms {level=2}
Let $e^{\lambda_1}$ and $e^{\lambda_2}$ be algebraic, and let $\lambda_1$, $\lambda_2$ be linearly independent over $\mathbb{Q}$. Deduce from @thm:dgsc-main that they are linearly independent over $\overline{\mathbb{Q}}$. Show that this statement gives @thm:dgsc-main back.
:::

::: exercise exr:dgsc-integer-triangle {level=2}
An angle $\theta$ of a triangle with sides of integer length is a rational multiple of $\pi$. Show that it is $60$, $90$ or $120$ degrees.
:::

::: exercise exr:dgsc-three-terms {level=2}
Find all real zeros of $3^x - 2 \cdot 2^x + 1$. Then show that $x + 1 - 2^x$ has exactly two real zeros.
:::

::: exercise exr:dgsc-siegel-minkowski {level=2}
Let the matrix $(a_{ij})$ of @lem:dgsc-siegel have rank $M$, and let $D$ be a minor of size $M \times M$ with the largest absolute value. Deduce from @prop:geon-linear-forms that there is a solution $x \neq 0$ with $\lvert x\rvert_\infty \leq (N - M)\lvert D\rvert^{1/(N-M)}$.
:::

::: exercise exr:dgsc-gaussian {level=2}
Let $M < N$, let $A \geq 1$ be an integer, and let $a_{ij} \in \mathbb{Z}[i]$ with $\lvert a_{ij}\rvert \leq A$. Show that the $M$ equations have a solution $x \in \mathbb{Z}[i]^N$, $x \neq 0$, with $\lvert x_j\rvert \leq \sqrt2(2NA)^{M/(N-M)}$.
:::

::: exercise exr:dgsc-ramanujan {level=2}
A computation gives $e^{\pi\sqrt{163}} = 262537412640768743.99999999999925\ldots$ Show that this number is transcendental. Why does its distance from the nearest integer prove less?
:::

::: exercise exr:dgsc-beta-rational {level=2}
Let $\alpha = 2$ and $\beta = \frac12$, so that $\gamma = \sqrt2$ is algebraic. Find the first false step in the proof of @prop:dgsc-real-case and in the proof of @thm:dgsc-main.
:::

::: exercise exr:dgsc-rational-power {level=2}
Give irrational real numbers $u > 0$ and $v$ with $u^v = 3$. Prove the irrationality without @thm:dgsc-main. Can $u$ and $v$ both be algebraic?
:::

::: exercise exr:dgsc-integer-power {level=2}
Find all real $t$ for which $2^t$ is an integer. Which of them are rational, which are algebraic and irrational, and which are transcendental?
:::

::: exercise exr:dgsc-derivatives {level=3}
Let $L = nK$, let $f_1, \dots, f_L$ be entire, and let $\xi_1, \dots, \xi_n \in \mathbb{C}$. Consider the determinant $\Delta$ of the numbers $f_\nu^{(k)}(\xi_\mu)$ with the rows $\nu \leq L$ and the columns $(\mu, k)$ for $\mu \leq n$ and $0 \leq k < K$.

1. Show that $\Psi(z) = \det\bigl(z^kf_\nu^{(k)}(z\xi_\mu)\bigr)$ has a zero of order at least $L(L-1)/2$ at $0$, or is zero everywhere.
2. Show that $\Delta \neq 0$ for the functions @eq:dgsc-functions and distinct real points $\xi_\mu$.
3. For which $T_0$ can the powers of $\log\alpha$ be taken out of the columns, so that the rest is algebraic at the points of @sec:dgsc-real?
:::

::: exercise exr:dgsc-six-proof {level=3}
Prove @thm:dgsc-six. Suppose that all six numbers are in a number field $K$. Use $F(z) = \sum_{0 \leq a, b < q}p_{ab}e^{(ax_1 + bx_2)z}$ and the points $k_1y_1 + k_2y_2 + k_3y_3$.
:::

::: exercise exr:dgsc-lower-bound {level=4 source=laurent1994}
Let $\beta$ be a real irrational algebraic number of degree $d$. Let its primitive minimal polynomial over $\mathbb{Z}$ have coefficients of absolute value at most $H$, where $H \geq 3$. Show that
$$ \Bigl\lvert\beta - \frac{\log2}{\log3}\Bigr\rvert \geq \exp\bigl(-C(\log H)^4\bigr) $$
with a constant $C$ that depends only on $d$. (The bound $H^{-C}$ is known, and it is stronger [@baker1975b, Chapter 3].)
:::

::: exercise exr:dgsc-lean {level=2 lean=true}
Prove Siegel's lemma for one equation in $n \geq 2$ unknowns in Lean. You may use the lemma of Mathlib for matrices. The norm is the largest absolute value of a coordinate.

```lean
import Mathlib.NumberTheory.SiegelsLemma

open Matrix

example {n : ℕ} (hn : 2 ≤ n) (a : Fin n → ℤ) :
    ∃ x : Fin n → ℤ, x ≠ 0 ∧ ∑ j, a j * x j = 0 ∧
      ‖x‖ ≤ (n * max 1 ‖a‖) ^ ((1 : ℝ) / (n - 1)) := by
  sorry
```
:::
