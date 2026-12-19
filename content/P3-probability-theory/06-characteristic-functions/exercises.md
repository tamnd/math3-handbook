---
title: Exercises
---

::: exercise exr:chf-die {level=1}
Let $X$ be the score of a fair die, uniform on $\{1, \ldots, 6\}$.

1. Write $\varphi_X(t)$ as a sum, and as a fraction for $e^{it} \ne 1$.
2. Compute $\varphi_X(\pi)$ and $\varphi_X(2\pi)$, and explain the second value.
3. Use @thm:chf-moments to find $\mathbb{E} X$ from $\varphi_X'(0)$.
:::

::: exercise exr:chf-poisson-sum {level=1}
Let $X$ and $Y$ be independent and Poisson with the means $\lambda$ and $\kappa$.

1. Prove that $X + Y$ is Poisson with the mean $\lambda + \kappa$.
2. Find the characteristic function of $X - Y$. Is $X - Y$ Poisson?
:::

::: exercise exr:chf-conjugate {level=1}
Let $X$ and $X'$ be independent with the same law and the characteristic function $\varphi$.

1. Show that $X - X'$ has the characteristic function $\lvert \varphi \rvert^2$, which is real and at least $0$.
2. For $X$ Bernoulli($p$), show that $\lvert \varphi(t) \rvert^2 = 1 - 2p(1 - p)(1 - \cos t)$, and find the law of $X - X'$ directly.
:::

::: exercise exr:chf-normal-series {level=2}
Let $Z$ be standard normal.

1. Expand $e^{-t^2/2}$ as a power series in $t$.
2. Use @thm:chf-moments to show that $\mathbb{E} Z^{2k} = \frac{(2k)!}{2^k k!}$ and $\mathbb{E} Z^{2k+1} = 0$ for $k \ge 0$. Check the values $1$, $3$ and $15$ for $k = 1, 2, 3$.
:::

::: exercise exr:chf-symmetric {level=2}
1. Prove that $\varphi_X$ is real if and only if $X$ and $-X$ have the same law, and that then $\varphi_X(t) = \mathbb{E}[\cos tX]$.
2. Find all the laws on $\{-1, 0, 1\}$ with a real characteristic function, and write the characteristic function.
:::

::: exercise exr:chf-gamma {level=2}
Let $r \ge 1$ be an integer and $\lambda > 0$, and let $X$ be the sum of $r$ independent exponential variables with the rate $\lambda$.

1. Show that $\varphi_X(t) = \big(\lambda / (\lambda - it)\big)^r$.
2. Use @thm:chf-moments to show that $\mathbb{E} X = r/\lambda$ and $\mathbb{E} X^2 = r(r + 1)/\lambda^2$.
:::

::: exercise exr:chf-cauchy-stable {level=2}
Let $X_1, \ldots, X_n$ be independent and standard Cauchy, and let $a_1, \ldots, a_n > 0$.

1. Show that $a_1 X_1 + \cdots + a_n X_n$ has the law of $(a_1 + \cdots + a_n) X_1$.
2. Deduce that the mean $(X_1 + \cdots + X_n)/n$ is standard Cauchy for every $n$, and explain @ex:slaw-cauchy-means.
:::

::: exercise exr:chf-lattice {level=2}
Let $t_0 \ne 0$. Prove that $\lvert \varphi_X(t_0) \rvert = 1$ if and only if there is a real $a$ such that $X \in a + \frac{2\pi}{t_0} \mathbb{Z}$ almost surely. Use $\varphi_X(t_0) = e^{i\theta}$ and the mean of $1 - \cos(t_0 X - \theta)$.
:::

::: exercise exr:chf-not-cf {level=2}
Assume the result of @exr:chf-second-derivative. Show that $g(t) = e^{-t^4}$ is not a characteristic function, although $g$ is continuous, $g(0) = 1$ and $0 < g \le 1$. Find $g''(0)$ first.
:::

::: exercise exr:chf-atoms-sum {level=3}
Let $X$ have the law $\mu$ and the characteristic function $\varphi$.

1. Use @exr:chf-conjugate and @prop:chf-atoms to prove that
$$ \sum_{a} \mu(\{a\})^2 = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} \lvert \varphi(t) \rvert^2 \, dt , $$
where the sum runs over the atoms of $\mu$.
2. Deduce that $\mu$ has no atoms if and only if the limit is $0$. Check this for the Bernoulli law of @exr:chf-conjugate and for the standard normal law.
:::

::: exercise exr:chf-levy-uniform {level=3}
Let $\mu_n \Rightarrow \mu$ on $\mathbb{R}$, with the characteristic functions $\varphi_n$ and $\varphi$. Prove that $\varphi_n \to \varphi$ uniformly on each interval $[-K, K]$.

1. Show that $\lvert \varphi_n(t) - \varphi_n(s) \rvert \le a \lvert t - s \rvert + 2 \mu_n(\{ \lvert x \rvert > a \})$ for $a > 0$.
2. Use the tightness of the sequence (part 2 of @thm:wconv-prokhorov) and a finite grid of $[-K, K]$.
:::

::: exercise exr:chf-mgf-moments {level=3}
Let $X$ have all its moments finite, with $m_k = \mathbb{E} \lvert X \rvert^k$, and suppose that $m_k / k! \le C h^{-k}$ for all $k$, with constants $C$ and $h > 0$.

1. Use part 3 of @thm:chf-moments at the point $t_0$, applied to the law of $X$ with the factor $e^{it_0 X}$, to show that $\varphi_X(t_0 + y) = \sum_k \varphi_X^{(k)}(t_0) y^k / k!$ for $\lvert y \rvert < h$.
2. Deduce, as in @prop:chf-mgf-uniqueness, that any $Y$ with $\mathbb{E} Y^k = \mathbb{E} X^k$ for all $k$ has the law of $X$.
3. Check the condition for the standard normal law, and show that it fails for the lognormal law of @ex:chf-lognormal-twins.
:::

::: exercise exr:chf-polya-general {level=3}
Pólya's criterion. Let $g$ be an even continuous function with $g(0) = 1$, convex and nonincreasing on $[0, \infty)$, with $g(t) \to 0$ as $t \to \infty$.

1. Suppose first that $g$ is linear on each interval $[s_{j-1}, s_j]$ for $0 = s_0 < s_1 < \cdots < s_m$, and $0$ on $[s_m, \infty)$. Let $c_j \ge 0$ be the increase of the slope at $s_j$. Show that $g(t) = \sum_j c_j s_j (1 - \lvert t \rvert / s_j)_+$ and that $\sum_j c_j s_j = 1$.
2. For general $g$, let $g_m$ be the function that agrees with $g$ at the points $k/m$, $0 \le k \le m^2$, is linear between them, and then continues with its last slope until it reaches $0$. Show that $g_m$ is as in part 1 and that $g_m \to g$ at each point.
3. Conclude with @prop:chf-polya and @thm:chf-levy-continuity that $g$ is a characteristic function. Apply this to $e^{-\lvert t \rvert^a}$ for $0 < a \le 1$.
:::

::: exercise exr:chf-second-derivative {level=3}
Suppose that $\varphi_X$ is twice differentiable at $0$.

1. Show that $\frac{2 - \varphi(h) - \varphi(-h)}{h^2} = \mathbb{E}\Big[ \frac{2(1 - \cos hX)}{h^2} \Big]$ and that this tends to $-\varphi''(0)$ as $h \to 0$.
2. Use Fatou's lemma (@thm:mct-fatou) to prove $\mathbb{E} X^2 \le -\varphi''(0) < \infty$, and then that $\mathbb{E} X^2 = -\varphi''(0)$.
:::

::: exercise exr:chf-levy-1925 {level=4 source=levy1925}
Read the chapter on characteristic functions in Lévy's book of 1925. Find his inversion formula and his form of the continuity theorem. Does he ask for continuity of the limit at $0$, or for uniform convergence near $0$? Compare with @thm:chf-inversion and @thm:chf-levy-continuity, and explain which version is stronger.
:::

::: exercise exr:chf-cramer-wold-1936 {level=4 source=cramerwold1936}
Read the paper of Cramér and Wold of 1936. Find the statement that is now called the Cramér-Wold device, and the problem that led them to it. Compare their proof with the proof of @thm:chf-cramer-wold, which uses tightness and @thm:wconv-prokhorov.
:::

::: exercise exr:chf-three-uniforms {level=2 compute=true}
Let $U_1$, $U_2$ and $U_3$ be independent and uniform on $[0, 1]$.

1. Show that the density of $U_1 + U_2 + U_3$ is piecewise quadratic: $x^2/2$ on $[0, 1]$, $(-2x^2 + 6x - 3)/2$ on $[1, 2]$ and $(3 - x)^2/2$ on $[2, 3]$.
2. Use @alg:chf-inversion with $\varphi(t) = \big((e^{it} - 1)/(it)\big)^3$ to compute the largest gap to this density on $[-0.5, 3.5]$ for $T = 5$, $20$ and $100$.
3. Prove that the cut costs at most $4/(\pi T^2)$, and compare the gaps with those of the opening example of @sec:chf-inversion. Why do they fall faster?
:::

::: exercise exr:chf-lean {level=2 lean=true}
In Mathlib, `MeasureTheory.charFun μ t` is the characteristic function $\int e^{i \langle x, t \rangle} \, d\mu(x)$ of a measure $\mu$ on a real inner product space. Prove part 1 of @prop:chf-basic: $\varphi(0) = 1$ and $\lvert \varphi(t) \rvert \le 1$ for a probability on $\mathbb{R}$. Look for the lemmas `charFun_zero` and `norm_charFun_le_one`.

```lean
open MeasureTheory

example (μ : Measure ℝ) [IsProbabilityMeasure μ] (t : ℝ) :
    charFun μ 0 = 1 ∧ ‖charFun μ t‖ ≤ 1 := by
  sorry
```
:::
