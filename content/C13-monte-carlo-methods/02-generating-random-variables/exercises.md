---
title: Exercises
---

::: exercise exr:rvgn-weibull {level=1}
The Weibull law with the shape $k > 0$ has the distribution function $F(x) = 1 - e^{-x^k}$ for $x \ge 0$. Find $F^{-1}$, and give the sample for $u = 0.5$ and $k = 2$.
:::

::: exercise exr:rvgn-geometric {level=1}
Let $0 < p < 1$ and $U$ be uniform on $(0, 1]$. Show that $\lfloor \log U / \log(1 - p) \rfloor$ takes the value $j \ge 0$ with the probability $p (1 - p)^j$.
:::

::: exercise exr:rvgn-half-normal-rate {level=1}
Use the envelope $\theta e^{-\theta x}$ for the half-normal density $2 \varphi(x)$. Find the least constant $M(\theta)$, and show that $\theta = 1$ minimises it. Show that the acceptance is then $0.760173$.
:::

::: exercise exr:rvgn-exp-region {level=1}
Let $h(x) = e^{-x}$ for $x \ge 0$. Show that $C_h$ has the area $\frac12$ and lies in $[0, 1] \times [0, 2/e]$. Find the acceptance of the ratio of uniforms with this rectangle.
:::

::: exercise exr:rvgn-box-muller {level=2}
Use @prop:rvgn-sphere with $d = 2$ to prove the method of Box and Muller: for independent uniform $U, V$ on $(0, 1]$, the numbers $\sqrt{-2 \log U} \cos(2 \psi V)$ and $\sqrt{-2 \log U} \sin(2 \psi V)$ are independent and $\mathcal{N}(0, 1)$.
:::

::: exercise exr:rvgn-randu-recurrence {level=2}
Show that every RANDU sequence satisfies $x_{k+2} \equiv 6 x_{k+1} - 9 x_k \pmod{2^{31}}$. Which vector $c$ of @thm:rvgn-lcg-lattice does this give?
:::

::: exercise exr:rvgn-taylor-squeeze {level=2}
For the half-normal density $f(x) = 2 \varphi(x)$, use $e^{-t} \ge 1 - t$ to show that $s(x) = 2 \varphi(0) \max(0, 1 - x^2/2)$ is a squeeze. Find $\int s$ and the mean number of evaluations of $f$ with the envelope of @sec:rvgn-opening. Compare with @ex:rvgn-half-normal-squeeze.
:::

::: exercise exr:rvgn-cauchy-ratio {level=2}
Show that $C_h$ for $h(x) = 1 / (1 + x^2)$ is the half disc $\{ u > 0, \ u^2 + v^2 \le 1 \}$. Check part 1 of @thm:rvgn-ratio-of-uniforms.
:::

::: exercise exr:rvgn-beta {level=2}
Let $X \sim \operatorname{Gamma}(a)$ and $Y \sim \operatorname{Gamma}(b)$ be independent. Show that $X / (X + Y)$ has the beta law with the parameters $a$ and $b$, and that it is independent of $X + Y$.
:::

::: exercise exr:rvgn-sphere-angles {level=2}
Let $\Theta$ be uniform on $S^2$. Use @exr:rvgn-beta to show that $\Theta_3^2$ has the law $\operatorname{Beta}(\frac12, 1)$, and then that $\Theta_3$ is uniform on $[-1, 1]$. Show that a uniform polar angle in $[0, \psi]$ gives $\mathbb{P}(\lvert \Theta_3 \rvert > 0.9) = 2 \arccos(0.9) / \psi$.
:::

::: exercise exr:rvgn-reservoir-count {level=2}
In @prop:rvgn-reservoir, show that each item $x_t$ ends in the slots with the probability $k / n$. Show that $k \log \frac{n+1}{k+1} \le k (H_n - H_k) \le k \log \frac{n}{k}$.
:::

::: exercise exr:rvgn-three-samplers {level=2 compute=true}
Run the method of Box and Muller, the ratio of uniforms and the ziggurat of examples/C13/rng for $10^6$ values each. Measure the time per value and the acceptance of each round, with standard errors and seeds. Compare with $0.7306$ and $0.9878$.
:::

::: exercise exr:rvgn-planes-2d {level=3}
Let $m = 2^{31} - 1$, a prime, and $d = 2$. Show that the pairs of a multiplicative generator lie on fewer than $65536$ lines. Then show that for $a = 16807$ the least value of $\lvert c_1 \rvert + \lvert c_2 \rvert$ over $c \ne 0$ with $c_1 + c_2 a \equiv 0 \pmod m$ is $16808$.
:::

::: exercise exr:rvgn-ppp-disc {level=3}
Let $D$ be the unit disc. Use @prop:ppp-conditional to sample a Poisson point process on $D$ with the intensity $\rho \lambda$. Show that $(\sqrt{U} \cos 2 \psi V, \sqrt{U} \sin 2 \psi V)$ is uniform on $D$ for independent uniform $U, V$.
:::

::: exercise exr:rvgn-ziggurat-unique {level=4 source=marsaglia2000}
Let $f$ be as in @eq:rvgn-ziggurat-layers with $f(0) = 1$. For $r > 0$ let $v(r) = r f(r) + \int_r^\infty f$, and compute $x_{N-2}, \dots, x_1$ downward from $f(x_{i-1}) = f(x_i) + v / x_i$. Show that exactly one $r$ gives $f(x_1) + v / x_1 = 1$.
:::

::: exercise exr:rvgn-lean-uniform {level=2 lean=true}
Show on paper that the uniform law on $\{0, \dots, n - 1\}$ has the mean $(n - 1)/2$. Then prove in Lean that it gives each point the mass $1/n$, with `MeasureTheory.Measure.uniformOfFinset`.

```lean
open MeasureTheory

example (n : ℕ) {k : ℕ} (hk : k ∈ Finset.range n) :
    Measure.uniformOfFinset (Finset.range n) {k} = (n : ENNReal)⁻¹ := by
  sorry
```
:::

## Talk about it

- A friend says "my program uses random numbers, so its result is random". In what sense is this true for a seeded generator?
- Rank the normal samplers of this chapter for a reader who needs ten values, and for one who needs $10^{10}$.
- Why is a test that a generator passes weaker evidence than a test that it fails?
- *Teach it.* Draw @fig:rvgn-ziggurat and explain why most rounds need one comparison.
