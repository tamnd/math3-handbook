---
title: Exercises
---

::: exercise exr:hbm-half-space {level=1}
Let $f$ be the indicator function of the half-space $\{x_1 > 0\}$ in $\mathbb{R}^n$. Show that the mean oscillation over $Q$ is $2 \theta (1 - \theta)$, where $\theta$ is the share of $Q$ in the half-space. Find $\lVert f \rVert_{\mathrm{BMO}}$.
:::

::: exercise exr:hbm-dilation {level=1}
Let $f \in \mathrm{BMO}(\mathbb{R}^n)$, $r > 0$ and $g(x) = f(rx)$. Prove that $\lVert g \rVert_{\mathrm{BMO}} = \lVert f \rVert_{\mathrm{BMO}}$. What is the corresponding statement in $L^p$?
:::

::: exercise exr:hbm-linear {level=1}
Compute the mean oscillation of $f(x) = x$ over each interval. Is $f \in \mathrm{BMO}(\mathbb{R})$?
:::

::: exercise exr:hbm-bounded {level=1}
Let $f$ be real with $a \le f \le b$. Prove that $\lVert f \rVert_{\mathrm{BMO}} \le \frac{b - a}{2}$. So $\lVert f \rVert_{\mathrm{BMO}} \le \lVert f \rVert_\infty$. Show that equality holds for $f = \operatorname{sgn}$ on the line.
:::

::: exercise exr:hbm-absolute {level=2}
Prove that $\lVert \, |f| \, \rVert_{\mathrm{BMO}} \le 2 \lVert f \rVert_{\mathrm{BMO}}$. Find a real function $f$ on the line with $|f| \in \mathrm{BMO}$ and $f \notin \mathrm{BMO}$.
:::

::: exercise exr:hbm-max {level=2}
Let $f$ and $g$ be real functions in BMO. Prove that $\lVert \max(f, g) \rVert_{\mathrm{BMO}} \le \frac32 \big( \lVert f \rVert_{\mathrm{BMO}} + \lVert g \rVert_{\mathrm{BMO}} \big)$.
:::

::: exercise exr:hbm-drift {level=2}
Let $Q \subseteq R$ be any two cubes and $f \in \mathrm{BMO}(\mathbb{R}^n)$. Prove that
$$ |f_Q - f_R| \le 2^n \Big( 1 + \log_2 \frac{\ell(R)}{\ell(Q)} \Big) \lVert f \rVert_{\mathrm{BMO}} . $$
Show with $\log |x|$ that the growth in $\ell(R) / \ell(Q)$ cannot be slower.
:::

::: exercise exr:hbm-complete {level=2}
Prove @prop:hbm-complete.
:::

::: exercise exr:hbm-growth {level=2}
Let $f \in \mathrm{BMO}(\mathbb{R}^n)$ and $s > 2$. Prove that
$$ \int_{\mathbb{R}^n} \frac{|f(x)|}{(1 + |x|)^n \, (\log (2 + |x|))^s} \, dx < \infty . $$
Show that $s = 2$ is not enough. Deduce that $|x|^a$ is not in BMO for $a > 0$.
:::

::: exercise exr:hbm-polynomial {level=3}
Let $P$ be a polynomial of one variable with complex coefficients and the degree $d \ge 1$. Prove that $\log |P|$ is in $\mathrm{BMO}(\mathbb{R})$ with
$$ \lVert \log |P| \, \rVert_{\mathrm{BMO}} \le d \, \Big( 2 \lVert \log |x| \, \rVert_{\mathrm{BMO}} + \tfrac14 \log 2 \Big) . $$
So the bound depends only on the degree, and not on the coefficients.
:::

::: exercise exr:hbm-distance {level=3}
1. Let $f \in \mathrm{BMO}(\mathbb{R}^n)$, and let $e^{c|f|}$ be not integrable over some cube, where $c > 0$. Prove that $\lVert f - g \rVert_{\mathrm{BMO}} \ge \frac{1}{2^n e \, c}$ for each $g \in L^\infty(\mathbb{R}^n)$.
2. For which $c > 0$ is $e^{c|f|}$ integrable over each cube, if $f = \log |x|$? What does part 1 say for this function?
:::

::: exercise exr:hbm-dyadic {level=3}
1. Show that $f = 1_{\{x > 0\}} \log x$ has $\lVert f \rVert_{\mathrm{BMO}_d} \le \lVert \log |x| \, \rVert_{\mathrm{BMO}}$. So the space with the dyadic seminorm is larger than BMO.
2. Let $\lVert f \rVert_\tau$ be the seminorm over the cubes of the shifted grid $\mathcal{D}^\tau$ of @lem:hmx-shifted-grids. Prove that $\lVert f \rVert_{\mathrm{BMO}} \le 2 \cdot 6^n \max_\tau \lVert f \rVert_\tau$, where $\tau$ runs through $\{0, \frac13\}^n$.
:::

::: exercise exr:hbm-commutator-converse {level=3}
Prove @prop:hbm-commutator-converse. Let $I$ be an interval with the center $0$ and the length $\ell$, and let $Sf = b \, Hf - H(bf)$. Show first with @eq:hbm-commutator-x that for almost every $x \in I$
$$ \frac{\ell}{\pi} \, (b(x) - b_I) = x \cdot S(1_I)(x) - S(y 1_I)(x) . $$ {#eq:hbm-converse}
:::

::: exercise exr:hbm-maximal {level=3}
Let $f \in \mathrm{BMO}(\mathbb{R}^n)$, and let $Mf(x_0) < \infty$ for one point $x_0$, where $M$ is the maximal function over balls with the center $x$. Prove that $Mf \in \mathrm{BMO}$ and $\lVert Mf \rVert_{\mathrm{BMO}} \le C \lVert f \rVert_{\mathrm{BMO}}$ with $C$ that depends only on $n$. For $x$ in a cube $Q$ treat the balls of radius at most $\ell(Q)$ and the larger balls separately.
:::

::: exercise exr:hbm-compact-converse {level=4 source=uchiyama1978}
Let $b \in \mathrm{BMO}(\mathbb{R})$, and let $[b, H]$ be a compact operator on $L^2(\mathbb{R})$. Let $I_k$ be intervals with $|I_k| \to 0$, or with $|I_k| \to \infty$, or with lengths in a fixed interval $[a, a'] \subset (0, \infty)$ and centers that tend to $\infty$ or to $-\infty$. Prove that the mean oscillation of $b$ over $I_k$ tends to $0$.
:::

::: exercise exr:hbm-small-cubes {level=4 source=sarason1975}
Let $f \in \mathrm{BMO}(\mathbb{R}^n)$, and let $\eta(a)$ be the supremum of the mean oscillation of $f$ over all cubes $Q$ with $\ell(Q) \le a$. Prove that $\eta(a) \to 0$ for $a \to 0$ if and only if $f$ is the limit in BMO of uniformly continuous functions in BMO. Convolve $f$ with a mollifier.
:::

::: exercise exr:hbm-compute-levels {level=2 compute=true}
Give each of $64$ equal intervals of $[0, 1)$ a random value $1$ or $-1$, and let $f$ be this function with the period $1$. Compute the Hilbert transform $Hf$ on $2^{16}$ points. Find its dyadic seminorm, and the share of $[0, 1)$ where $|Hf| > \alpha$ for $\alpha = 1, 2, 3, 4$. Compare the shares with @eq:hbm-john-nirenberg. How fast do they decay, and why?
:::

::: exercise exr:hbm-lean {level=2 lean=true}
Let $\mu$ be a finite measure, $f$ a real integrable function with the mean $m$, and $c$ a real number. Prove in Lean that $\int |f - m| \, d\mu \le 2 \int |f - c| \, d\mu$. Is $\mu \ne 0$ needed?
:::

::: lean exr:hbm-lean
:::

## Talk about it

- Explain to a friend why the logarithm of a function with values between $1$ and $10^{100}$ can have a small seminorm in BMO, and what this says about the level sets.
- Discuss: which proofs of this chapter split a function into a part near a cube and a part far from it? What cancels the constant in each of them?
- Project: take a gray picture as a table of numbers, and mark the squares of $\mathcal{D}(Q)$ with the largest mean oscillation. What do you see in these squares?
