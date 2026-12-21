---
title: Exercises
---

::: exercise exr:ltwo-energy-wave {level=1}
Let $f(\theta) = \cos \theta + 2 \sin 3\theta$. Find the coefficients of $f$ and show that $\lVert f \rVert_2^2 = \frac52$. Check the value by integrating $f^2$ directly.
:::

::: exercise exr:ltwo-abs-sine {level=1}
The coefficients of $|\sin \theta|$ are $\frac{2}{\pi(1 - n^2)}$ for even $n$ and $0$ for odd $n$ (@exr:fser-abs-sine). Use Parseval's identity to show that $\sum_{m \ge 1} \frac{1}{(4m^2 - 1)^2} = \frac{\pi^2 - 8}{16}$.
:::

::: exercise exr:ltwo-sobolev-sine {level=1}
Show that $\lVert \sin \rVert_{H^1} = 1$ with @def:ltwo-sobolev, and again with @eq:ltwo-sobolev-norm.
:::

::: exercise exr:ltwo-lean {level=2 lean=true}
In Mathlib, `tsum_sq_fourierCoeff` is Parseval's identity for `f : Lp ℂ 2 haarAddCircle` on `AddCircle T`. State it in Lean for $T = 2\pi$ and prove it by applying the lemma. Explain why no factor $\frac{1}{2\pi}$ appears.
:::

::: exercise exr:ltwo-polarized {level=2}
Let $f, g \in L^2(\mathbb{T})$.

1. Derive @eq:ltwo-polarized from @eq:ltwo-parseval with the polarization identity $4 \langle f, g \rangle = \sum_{k=0}^{3} i^{k} \lVert i^k f + g \rVert_2^2$.
2. Show that $\widehat{f g}(n) = \sum_m \hat f(m) \hat g(n - m)$, with an absolutely convergent series.
:::

::: exercise exr:ltwo-dirac-lebesgue {level=2}
Let $\mu$ be a finite positive measure on $\mathbb{T}$. Show that $\frac{1}{2N+1} \sum_{|n| \le N} |\hat\mu(n)|^2 \to \sum_{a} \mu(\{a\})^2$. Write the left side as $\iint D_N(\theta - \varphi) \, d\mu(\theta) \, d\mu(\varphi) / (2N + 1)$, and use dominated convergence. Deduce that a measure whose coefficients tend to $0$ has no atoms.
:::

::: exercise exr:ltwo-sawtooth-sobolev {level=2}
Let $f(\theta) = \theta$ on $(-\pi, \pi)$, extended with the period $2\pi$. Show that $f \in H^s(\mathbb{T})$ if and only if $s < \frac12$, and compute $\lVert f \rVert_2^2$ in two ways.
:::

::: exercise exr:ltwo-poisson-positive {level=2}
Let $0 \le r < 1$. Show that $c_n = r^{|n|}$ is a positive definite sequence, that its measure is $P_r(\theta) \, d\theta / 2\pi$, and check this against @thm:ltwo-herglotz with $\mu(\mathbb{T}) = c_0$.
:::

::: exercise exr:ltwo-wiener-inverse {level=2}
Let $f(\theta) = 2 + \cos \theta$ and $q = 2 - \sqrt 3$.

1. Factor $2 + \cos \theta = \frac{1}{2q} (1 + q e^{i\theta})(1 + q e^{-i\theta})$, and expand $1/f$ in two geometric series. Show that $\widehat{1/f}(n) = \frac{1}{\sqrt 3} (\sqrt 3 - 2)^{|n|}$.
2. Show that $\sum_n |\widehat{1/f}(n)| = 1$, and explain this value by evaluating $1/f$ at $\pi$.
:::

::: exercise exr:ltwo-algebra {level=2}
1. Deduce the convolution formula and the norm inequality for the coefficients of a product in Section 3.5 from part 2 of @exr:ltwo-polarized.
2. Let $f = \sum_{k \ge 1} k^{-2} e_{2^k}$. Show that $\sum_n |\hat f(n)| < \infty$ but $f \notin H^s(\mathbb{T})$ for every $s > 0$.
:::

::: exercise exr:ltwo-bernoulli-parseval {level=2}
Apply Parseval's identity to $g_k$ of @prop:ltwo-bernoulli to show that $\int_0^1 B_k(x)^2 \, dx = \frac{2 (k!)^2 \zeta(2k)}{(2\pi)^{2k}}$. Check $k = 1$ and $k = 2$ by direct integration.
:::

::: exercise exr:ltwo-basel-compute {level=2 compute=true}
Run `BaselTail` of `examples/N8/parseval` for $N = 10, 100, 1000$ and $10^6$, and check that $N (\frac{\pi^2}{6} - \sum_{n \le N} n^{-2})$ is close to $1 - \frac{1}{2N}$. Prove the bounds $\frac{1}{N+1}$ and $\frac{1}{N}$ of Section 3.7 by telescoping, and explain why the float sum loses digits for $N = 10^6$ unless it adds the small terms first.
:::

::: exercise exr:ltwo-abel-proof {level=3}
Give a second proof of @thm:ltwo-parseval-fejer with the Abel means. Use part 2 of @cor:fejr-dirichlet-problem to show $\lVert A_r f - f \rVert_2 \to 0$, compute $\lVert A_r f \rVert_2^2 = \sum r^{2|n|} |\hat f(n)|^2$, and let $r \to 1$ by monotone convergence.
:::

::: exercise exr:ltwo-sobolev-holder {level=3}
Let $\frac12 < s < \frac32$ and $f \in H^s(\mathbb{T})$. Show that $f$ is Hölder of order $s - \frac12$. Use $|e^{inh} - 1| \le \min(|n| h, 2)$, split the series at $|n| = 1/h$, and apply the Cauchy-Schwarz inequality to each part.
:::

::: exercise exr:ltwo-zygmund {level=3}
Let $f$ be of bounded variation on $[-\pi, \pi]$ and Hölder of some order $\alpha > 0$. Show that $\sum |\hat f(n)| < \infty$. In the proof of @thm:ltwo-bernstein, bound $\lVert g_h \rVert_2^2$ by $\sup |g_h|$ times $\frac{1}{2\pi} \int |g_h|$, and show that $\int_{-\pi}^{\pi} |g_h| \le 2h$ times the variation of $f$.
:::

::: exercise exr:ltwo-herglotz-abel {level=3}
Let $c$ be positive definite and $0 \le r < 1$. Show that
$$ q_r(\theta) = \sum_{n \in \mathbb{Z}} r^{|n|} c_n e^{in\theta} = (1 - r^2) \sum_{j, k \ge 0} c_{j-k} \, r^{j+k} e^{i(j-k)\theta} \ge 0 , $$
and use $q_r$ in place of $p_N$ to give a second proof of @thm:ltwo-herglotz.
:::

::: exercise exr:ltwo-bernstein-modulus {level=4}
The proof of @thm:ltwo-bernstein works with the modulus of continuity $\omega_f$ (@def:mcont-modulus) in place of the Hölder bound. Show that $\sum_{j \ge 0} 2^{j/2} \omega_f(2^{-j}) < \infty$ implies $\sum |\hat f(n)| < \infty$. Deduce @thm:ltwo-bernstein, and show that $\omega_f(\delta) \le \delta^{1/2} |\log \delta|^{-2}$ for small $\delta$ also suffices.
:::

::: exercise exr:ltwo-herglotz-harmonic {level=4 source=herglotz1911}
Herglotz stated his theorem for power series. Let $F$ be holomorphic on the unit disc with $\operatorname{Re} F > 0$.

1. Let $c_0 = \operatorname{Re} F(0)$, $c_n = F^{(n)}(0) / (2 \cdot n!)$ and $c_{-n} = \overline{c_n}$ for $n \ge 1$. Show that $r^{|n|} c_n$ are the coefficients of $\theta \mapsto \operatorname{Re} F(r e^{i\theta})$, and deduce that $c$ is positive definite.
2. Deduce that $F(z) = i \operatorname{Im} F(0) + \int_{\mathbb{T}} \frac{e^{i\theta} + z}{e^{i\theta} - z} \, d\mu(\theta)$ for a finite positive measure $\mu$.
3. Deduce that a positive harmonic function on the disc is the Poisson integral of a positive measure.
:::
