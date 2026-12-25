---
title: Exercises
---

::: exercise exr:dzet-gauss-ten {level=1}
Write the first ten coefficients of $\zeta_K(s)$ for $K = \mathbb{Q}(i)$, and name an ideal for each norm that occurs.
:::

::: exercise exr:dzet-eisenstein {level=1}
Compute the residue of $\zeta_K(s)$ at $s = 1$ for $K = \mathbb{Q}(\sqrt{-3})$.
:::

::: exercise exr:dzet-minus-seven {level=1}
Compute $h(-7)$ from @thm:dzet-finite-formula.
:::

::: exercise exr:dzet-euler-five {level=1}
Find the factor of $\zeta_K(s)$ at $p = 5$ for $K = \mathbb{Q}(\sqrt[3]2)$. Then find the factors at $2$ and at $7$.
:::

::: exercise exr:dzet-half-plane {level=2}
Prove @prop:dzet-half-plane.

1. Let $\sigma = \operatorname{Re} s > 0$. Show that $\lvert m^{-s} - (m+1)^{-s}\rvert \leq \lvert s\rvert\int_m^{m+1}x^{-\sigma-1}\,dx$.
2. Write $\sum_{m=M+1}^{N}a_mm^{-s}$ with the numbers $A(m)$, bound it for $\sigma > b$, and prove part 1.
3. Apply part 1 to the coefficients $a_mm^{-s_0}$ to prove part 2.
:::

::: exercise exr:dzet-euler {level=2}
Prove @prop:dzet-euler. Compare the product over the prime ideals of norm at most $X$ with the sum over the ideals of norm at most $X$.
:::

::: exercise exr:dzet-minus-163 {level=2}
Let $K = \mathbb{Q}(\sqrt{-163})$. Every prime $p < 41$ is inert in $K$, and $h_K = 1$. Write the first twelve terms of the series $L(1, \chi_{-163})$, and find its sum. Why is the residue of $\zeta_K$ so small?
:::

::: exercise exr:dzet-quadratic {level=2}
Let $K$ be a quadratic field of discriminant $d$. Prove that $\zeta_K(s) = \zeta(s)L(s, \chi_d)$ for $\operatorname{Re} s > 1$.
:::

::: exercise exr:dzet-disc {level=2}
Let $N(t)$ be the number of points of $\mathbb{Z}^2$ in the disc $x^2 + y^2 \leq t^2$. Show that $\lvert N(t) - \pi t^2\rvert \leq 7t$ for $t \geq 1$. Put a unit square with its center on each point.
:::

::: exercise exr:dzet-zeta-eight {level=2}
Which primes split completely in $\mathbb{Q}(\zeta_8)$? Give the five smallest and the density. Show that every other odd prime splits in exactly one of the fields $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt{-2})$.
:::

::: exercise exr:dzet-half-sum {level=3}
Prove @eq:dzet-half-sum for a fundamental discriminant $d < -4$. For odd $d$ write the sum of all $a\chi_d(a)$ in two ways, with the pairs $a$, $\lvert d\rvert - a$ and with the pairs $2a$, $\lvert d\rvert - 2a$. For even $d$ show first that $\chi_d(a + \lvert d\rvert/2) = -\chi_d(a)$ for odd $a$.
:::

::: exercise exr:dzet-residues {level=3}
Let $p > 3$ be a prime with $p \equiv 3 \pmod 4$. Show that there are more quadratic residues than non-residues between $0$ and $p/2$. Show that the difference is divisible by $3$ if $p \equiv 3 \pmod 8$.
:::

::: exercise exr:dzet-bauer {level=3}
Prove @cor:dzet-bauer. Show first that a prime splits completely in the composite $KL$ if and only if it splits completely in $K$ and in $L$.
:::

::: exercise exr:dzet-no-root {level=3}
Let $f \in \mathbb{Z}[x]$ be monic and irreducible of degree at least $2$. Show that for infinitely many primes $p$ the polynomial $f$ has no root modulo $p$. Use @lem:dzet-degree-one and the primes that split completely.
:::

::: exercise exr:dzet-cube-coefficients {level=3}
Let $a_m$ be the number of ideals of norm $m$ in $\mathbb{Z}[\sqrt[3]2]$. Find $a_{p^k}$ for every prime $p$ and $k \geq 0$. Then compute $a_1, \dots, a_{12}$ and $a_{775}$, and check $I_K(10) = 9$.
:::

::: exercise exr:dzet-perlis {level=4 source=perlis1977}
Let $\alpha = \sqrt[8]3$ and $\beta = \sqrt[8]{48} = \sqrt2\,\alpha$ be positive real numbers, and let $K = \mathbb{Q}(\alpha)$ and $L = \mathbb{Q}(\beta)$.

1. Show that $16$ is an eighth power modulo every odd prime. Conclude that the primes over $p$ in $K$ and in $L$ have the same residue degrees for $p \nmid 6$.
2. Show that $K$ and $L$ have one prime over $3$ and one prime over $2$, all of residue degree $1$. For $2$ and $L$ let $b = \sqrt[4]3$, $M = \mathbb{Q}(b)$ and $\pi = b - 1$, and show that $L = M(\sqrt u)$ with $u = 2b/\pi^4 \equiv 1 + \pi \pmod{\pi^2}$.
3. Show that $\zeta_K = \zeta_L$ and that $K$ and $L$ are not isomorphic.
:::

::: exercise exr:dzet-compute-hr {level=2 compute=true}
Write a program that finds $I_K(10^5)$ and from it an approximation of $h_KR_K$, for the fields of the roots of $x^3 - 2$, $x^3 - x - 1$, $x^3 + x^2 - 2x - 1$ and $x^3 - x^2 - 3x - 3$. Their discriminants are $-108$, $-23$, $49$ and $-300$, and $\mathbb{Z}[a]$ is the ring of integers each time. The last field is $\mathbb{Q}(\sqrt[3]{10})$ of @ex:nrmd-cube-root-10. Compare with the regulators of Chapter 7.
:::

::: exercise exr:dzet-lean {level=2 lean=true}
In Mathlib the theorem `riemannZeta_residue_one` says that $(s - 1)\zeta(s) \to 1$ for $s \to 1$. So the residue of $\zeta(s)$ at $1$ is $1$. Use it to show in Lean that $\zeta(s)^2$ has a pole of order $2$ there.

```lean
import Mathlib.NumberTheory.LSeries.RiemannZeta

open Filter Topology in
example : Tendsto (fun s : ℂ => (s - 1) ^ 2 * riemannZeta s ^ 2)
    (𝓝[≠] 1) (𝓝 1) := by
  sorry
```
:::
