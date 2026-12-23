---
title: Exercises
---

::: exercise exr:krel-bounded {level=1}
Show that a bounded operator $B$ on $\mathcal{H}$ is $A$-bounded with relative bound $0$ for every densely defined $A$. Show that if $A$ is bounded and $D(A) = \mathcal{H}$, every $A$-bounded $B$ is bounded.
:::

::: exercise exr:krel-derivative {level=1}
Let $A = -\frac{d^2}{dx^2}$ on $H^2(\mathbb{R})$. With the Fourier transform, show that $\lVert u' \rVert \le \varepsilon \lVert u'' \rVert + \frac{1}{4\varepsilon} \lVert u \rVert$ for every $\varepsilon > 0$, so $\frac{d}{dx}$ has relative bound $0$. With $u_\lambda(x) = u(\lambda x)$, show that no bound $\lVert u' \rVert \le a \lVert u'' \rVert$ holds with $b = 0$.
:::

::: exercise exr:krel-riesz-matrix {level=1}
Let $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ and $\Gamma$ the circle $|z - 1| = \frac12$. Compute $P_\Gamma$ from @eq:krel-riesz. Check that $P_\Gamma^2 = P_\Gamma$, that $P_\Gamma$ is not an orthogonal projection, and that its range and kernel are the eigenspaces of $1$ and $2$.
:::

::: exercise exr:krel-linear-series {level=1}
Let $H_0 = H_{osc}$ and $B = x$, which is $H_0$-bounded by @ex:krel-oscillator-x. With $\langle g_{n-1}, x g_n \rangle = \sqrt{n/2}$, find $E_1$ and $E_2$ of @prop:krel-rayleigh-schrodinger for the ground state of $H_0 + \beta x$.
:::

::: exercise exr:krel-relative-resolvent {level=2}
Prove part 3 of @prop:krel-relative-resolvent. First show $\lVert (A - i\mu) (A - i\mu')^{-1} \rVert \le 1$ for $|\mu'| \ge |\mu|$, and deduce that $c(\mu)$ does not increase as $|\mu|$ grows. Then use parts 1 and 2.
:::

::: exercise exr:krel-sobolev-infinity {level=2}
Prove @lem:krel-sobolev-infinity. Show that $\int_{\mathbb{R}^3} (4\pi^2 |\xi|^2 + \gamma^2)^{-2} \, d\xi = \frac{1}{8\pi\gamma}$, bound $\lVert \hat u \rVert_1$ by the Cauchy-Schwarz inequality, use @thm:ftr-inversion, and choose $\gamma$ as a function of $a$.
:::

::: exercise exr:krel-delta {level=2}
Prove @prop:krel-delta. Use the bound for $|u(0)|^2$ before @prop:krel-delta and @thm:krel-klmn for the form, then integrate by parts on each half-line to find the operator. Then show that for $\alpha < 0$, $-\frac{\alpha^2}{4}$ is the only negative eigenvalue of $H_\alpha$ (@ex:krel-delta-bound-state shows that it is one).
:::

::: exercise exr:krel-hellmann-feynman {level=2}
Prove @prop:krel-hellmann-feynman. Take the inner product of $(A + \beta B) \psi(\beta) = E(\beta) \psi(\beta)$ with $\psi(\beta_0)$, use that $A + \beta_0 B$ is self-adjoint, divide by $\beta - \beta_0$ and let $\beta \to \beta_0$.
:::

::: exercise exr:krel-strong-functions {level=2}
Prove @prop:krel-strong-functions. First take $f(t) = (z - t)^{-1}$ and products of these. Use the complex Stone-Weierstrass theorem (@thm:sw-complex) on the one-point compactification of $\mathbb{R}$ for the continuous $f$ that vanish at infinity. For bounded continuous $f$, cut off with $g_k(t) = g(t/k)$, where $g$ is continuous with compact support and $g = 1$ on $[-1, 1]$.
:::

::: exercise exr:krel-bender-wu {level=3}
Check the identity before @eq:krel-bender-wu-recursion, and compute $E_1$, $E_2$ and $E_3$ of @eq:krel-anharmonic-series by hand. Find $P_1$.
:::

::: exercise exr:krel-linear-exact {level=3}
Show that $H_{osc} + \beta x$ is unitarily equivalent to $H_{osc} - \frac{\beta^2}{4}$, so its eigenvalues are $2n + 1 - \frac{\beta^2}{4}$. Compare with @exr:krel-linear-series: the Rayleigh-Schrödinger series stops after the term $\beta^2$.
:::

::: exercise exr:krel-power {level=3}
For which $p > 0$ is $|x|^{-p}$ in $L^2(\mathbb{R}^3) + L^\infty(\mathbb{R}^3)$? For these $p$ and all real $c$, what does @thm:krel-kato say about $-\Delta + c|x|^{-p}$? Compare the case $p = 2$ with @ex:krel-inverse-square.
:::

::: exercise exr:krel-half-line {level=3}
Prove $\int_0^\infty |u|^2 x^{-2} \, dx \le 4 \int_0^\infty |u'|^2 \, dx$ for $u \in C_c^\infty(0, \infty)$, as in the proof of @thm:krel-hardy. Deduce that $-\frac{d^2}{dx^2} - \frac{c}{x^2}$ on $C_c^\infty(0, \infty)$ is bounded below for $c \le \frac14$, and show that it is not bounded below for $c > \frac14$. Relate $\frac14$ to the exponents @eq:sadj-inverse-square-exponents of @prop:sadj-inverse-square with $q = -c/x^2$.
:::

::: exercise exr:krel-strong-not-spectrum {level=3}
Let $A_n = \frac1n M_x$ on $L^2(\mathbb{R})$ and $A = 0$. Show that $A_n \to A$ in the strong resolvent sense, but $\sigma(A_n) = \mathbb{R}$ for all $n$ and $\sigma(A) = \{ 0 \}$. Which part of @thm:krel-spectral-continuity fails for strong convergence?
:::

::: exercise exr:krel-atoms {level=4 source=kato1951}
Let
$$ H = \sum_{j=1}^N \Big( -\Delta_j - \frac{Z}{|x_j|} \Big) + \sum_{j < k} \frac{1}{|x_j - x_k|} \quad \text{on } L^2(\mathbb{R}^{3N}) , $$
with $x_j \in \mathbb{R}^3$ and $Z > 0$. Show that each term of the potential has relative bound $0$ with respect to $-\Delta$ on $H^2(\mathbb{R}^{3N})$: apply @eq:krel-kato-bound in the variable $x_j$, use $\lVert \Delta_j u \rVert \le \lVert \Delta u \rVert$, and for $|x_j - x_k|^{-1}$ change variables first. Deduce that $H$ is self-adjoint on $H^2(\mathbb{R}^{3N})$ and bounded below.
:::

::: exercise exr:krel-divergence {level=4 source=benderwu1969}
Bender and Wu [@benderwu1969] found the growth @eq:krel-bender-wu.

1. With @alg:krel-bender-wu, compute $E_k$ for $k \le 30$, and compare $E_{k+1}/E_k$ with $-\frac32 (k + \frac12)$.
2. Assume @eq:krel-bender-wu, and show that the series has radius $0$.
3. Let $u_t(x) = g_0(x - t)$. Show that $\langle u_t, H_{osc} u_t \rangle + \beta \lVert x^2 u_t \rVert^2 = 1 + t^2 + \beta (t^4 + 3t^2 + \frac34)$, so for $\beta < 0$ the form is not bounded below.
:::

::: exercise exr:krel-ground-states {level=2 compute=true}
With the function `GroundState` of `examples/N12/perturbation`, compute $E(\beta)$ with $60$ functions for $\beta = 0.02, 0.04, \ldots, 1$. Compare with the partial sums of orders $1$, $2$ and $3$ of @eq:krel-anharmonic-series. For each order, find the largest $\beta$ of the grid up to which the error stays below $10^{-3}$.
:::

::: exercise exr:krel-lean-step {level=2 lean=true}
Prove in Lean with Mathlib the real step of part 1 of @prop:krel-relative-resolvent: for $a, b, x, y \ge 0$ and $\mu > 0$,
$$ a x + b y \le \Big( a + \frac{b}{\mu} \Big) \sqrt{x^2 + \mu^2 y^2} , $$
with `Real.le_sqrt` and `nlinarith`. With $x = \lVert A u \rVert$ and $y = \lVert u \rVert$, explain why it gives $\lVert B u \rVert \le (a + b/\mu) \lVert (A - i\mu) u \rVert$.
:::

## Talk about it

- Kato-Rellich needs a relative bound below $1$, KLMN a form bound below $1$. Which covers more potentials, and what does each give for the domain?
- A series with radius $0$ gave Schrödinger the right Stark shifts. In what sense was the series correct?
- Project: with `GroundState`, compute the first five eigenvalues of $-\frac{d^2}{dx^2} + x^4$ and compare them with the values $\big( \frac{\pi}{2K} (n + \frac12) \big)^{4/3}$ of the WKB method, where $K = \int_0^1 (1 - t^4)^{1/2} \, dt$.
