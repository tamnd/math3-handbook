---
title: Exercises
---

::: exercise exr:unth-ranks {level=1}
Find the unit rank of $\mathbb{Q}(\zeta_7)$, $\mathbb{Q}(\sqrt[3]2)$ and $\mathbb{Q}(\sqrt2, \sqrt3)$.
:::

::: exercise exr:unth-minus-three {level=1}
Find all units of $\mathbb{Q}(\sqrt{-3})$ from the equation $\operatorname{N}(u) = 1$, without the theorem.
:::

::: exercise exr:unth-not-square {level=1}
Show that neither $1 + \sqrt2$ nor $-(1 + \sqrt2)$ is a square in $\mathbb{Z}[\sqrt2]$.
:::

::: exercise exr:unth-finite {level=1}
Show that a number field with finitely many units is $\mathbb{Q}$ or an imaginary quadratic field.
:::

::: exercise exr:unth-fundamental {level=2}
Prove @cor:unth-fundamental.
:::

::: exercise exr:unth-regulator {level=2}
Prove @prop:unth-regulator. Hint for parts 1 and 3: append the row $(1, \dots, 1)/\sqrt{r+1}$ to $M$ and add all columns to one of them.
:::

::: exercise exr:unth-minus-23 {level=2}
Let $a = 1.324\ldots$ be the real root of $x^3 - x - 1$ and $K = \mathbb{Q}(a)$.

1. Show that $d_K = -23$, and write the unit $a^2 - 1$ as a power of $a$.
2. Let $\varepsilon$ be a unit with $1 < \varepsilon \leq a$ and the characteristic polynomial $g = x^3 - sx^2 + tx - 1$. Show $s \geq 0$ and $t \leq s - 1$. Compute $g(a)$ with $a^3 = a + 1$, and conclude $\varepsilon = a$.
:::

::: exercise exr:unth-sqrt-ten {level=2}
Show that the regulator of $\mathbb{Q}(\sqrt{10})$ is $\log(3 + \sqrt{10})$.
:::

::: exercise exr:unth-gauss-s-units {level=2}
Let $K = \mathbb{Q}(i)$ and let $S$ consist of the primes over $2$ and over $5$. Find the rank and generators of the group of $S$-units. Write $\frac{3 + i}{10}$ with your generators.
:::

::: exercise exr:unth-finite-index {level=2}
Let $r \geq 1$ and let $\eta_1, \dots, \eta_r$ be units of $K$ whose vectors $\operatorname{Log}_K(\eta_i)$ are linearly independent. Prove that $\mu_K\langle\eta_1, \dots, \eta_r\rangle$ has finite index in $\mathcal{O}_K^{\times}$, and prove @eq:unth-index.
:::

::: exercise exr:unth-artin {level=3}
Prove @lem:unth-artin. Let $x = \sqrt u$, let $x^{-1}e^{\pm i\varphi}$ be the other conjugates of $u$, and put $c = \cos\varphi$ and $2\xi = x^3 + x^{-3}$.

1. Show that $\mathbb{Z}[u]$ has finite index in $\mathcal{O}_K$, and $\lvert\operatorname{disc}\mathbb{Z}[u]\rvert = 16(1 - c^2)(\xi - c)^2$.
2. Show that this function of $c \in [-1, 1]$ has its maximum at a zero $c_0 \in (-\frac12, 0)$ of $2c^2 - \xi c - 1$, and that the maximum is $16(\xi^2 + 1 - c_0^2 - c_0^4)$.
3. Show $c_0 < -\frac1{2x^3}$, and finish the proof.
:::

::: exercise exr:unth-cm {level=3}
Prove @prop:unth-cm. For part 2 find the kernel of $u \mapsto u/\bar u$ on $\mathcal{O}_K^{\times}$ and the image of $\mu_KE^+$.
:::

::: exercise exr:unth-cyclic-cubic {level=3}
Let $K$ be a cubic field that is a Galois extension of $\mathbb{Q}$, let $\sigma$ generate its Galois group, and let $u \neq \pm1$ be a unit. Prove that $\operatorname{Log}_K(u)$ and $\operatorname{Log}_K(\sigma(u))$ are linearly independent. So $u$ and one other conjugate generate, with $-1$, a subgroup of finite index in the units. Show with an example that the statement is false for units of real quadratic fields.
:::

::: exercise exr:unth-zeta-8 {level=3}
Let $K = \mathbb{Q}(\sqrt2, i)$. Decide whether the index $[\mathcal{O}_K^{\times} : \mu_K\mathcal{O}_{K^+}^{\times}]$ is $1$ or $2$, and find $R_K$. Hint: $K = \mathbb{Q}(\zeta_8)$. Compare a unit with $\lambda = 1 - \zeta_8$, which has norm $2$.
:::

::: exercise exr:unth-two-three {level=3}
Prove @prop:unth-two-three.
:::

::: exercise exr:unth-remak {level=4 source=remak1952}
Remak proved that $\lvert d_K\rvert$ is bounded by a function of $R_K$ and the degree $n$ for all number fields that are not CM fields [@remak1952]. So the regulator has a lower bound that grows with the discriminant. Prove the following parts.

1. For a real quadratic field $d_K \leq 4\cosh^2R_K$. For which fields does equality hold?
2. For a cubic field with $d_K < 0$ we have $\lvert d_K\rvert < 4e^{3R_K} + 24$.
3. For CM fields of degree $4$ there is no such bound: the fields $\mathbb{Q}(\sqrt2, \sqrt{-q})$ with odd primes $q$ have at most two different regulators, but their discriminants are not bounded.
:::

::: exercise exr:unth-pure-table {level=2 compute=true}
Compute the fundamental unit and the regulator of $\mathbb{Q}(\sqrt[3]m)$ for all cube-free $m$ with $2 \leq m \leq 30$. Which $m$ has the smallest regulator, and which has the largest? For which $m$ does the bound $\varepsilon \leq A_K^2$ prove at once that the unit is fundamental? The search of @alg:unth-cubic is too slow for $m = 29$. There, reduce a basis of the lattice $j_K(\mathcal{O}_K)$ after a stretch of the real coordinate by $e^{-s}$ and of the complex coordinate by $e^{s/2}$, for growing $s$.
:::

::: exercise exr:unth-lean {level=2 lean=true}
Prove that every power $(1 + \sqrt2)^k$ with $k \in \mathbb{N}$ is a unit of $\mathbb{Z}[\sqrt2]$. In Mathlib this ring is `ℤ√2`, and `⟨1, 1⟩` is the element $1 + \sqrt2$.

```lean
import Mathlib.NumberTheory.Zsqrtd.Basic

example (k : ℕ) : IsUnit ((⟨1, 1⟩ : ℤ√2) ^ k) := by
  sorry
```
:::
