---
title: Exercises
---

::: exercise exr:argp-rouche-polynomials {level=1}
Find the number of zeros in the unit disc and in the annulus $1 < |z| < 2$ for $z^4 - 5z + 1$ and for $z^6 + 4z^2 - 1$.
:::

::: exercise exr:argp-index-picture {level=1}
Let $f(z) = (z - 1/2)(z + 2i/5)(z - 9/5)$, the function of @fig:argp-count. Read from the figure how many solutions the equation $f(z) = w$ has in the unit disc for $w = 2$, $w = -0.3$ and $w = 4$.
:::

::: exercise exr:argp-residues {level=1}
Find the poles and the residues of $f'/f$ for $f(z) = \frac{(z - 1)^2 (z + i)}{(z^2 + 1)^3}$, for $f(z) = \frac{\sin z}{z^3}$ and for $f(z) = \cos(\pi z)$.
:::

::: exercise exr:argp-quintic {level=2}
Show that $z^5 + 15z + 1$ has one zero in $|z| < 1/2$ and four zeros in $3/2 < |z| < 2$.
:::

::: exercise exr:argp-exp-power {level=2}
Let $n \ge 1$. Show that the equation $e^{z} = 3 z^n$ has $n$ solutions in the unit disc, and that they are simple.
:::

::: exercise exr:argp-injective-entire {level=2}
Let $f$ be an entire function that is injective.

1. Use @thm:argp-open-mapping to show that $f(1/z)$ has no essential singularity at $0$. Hint: compare the images of $\mathbb{D}$ and of $\{ |z| > 1 \}$, and use @thm:laur-casorati-weierstrass.
2. Deduce that $f$ is a polynomial, and with @prop:argp-univalent-derivative that $f(z) = az + b$ with $a \ne 0$.
:::

::: exercise exr:argp-open-z2 {level=2}
1. Show directly that $z \mapsto z^2$ maps the disc $D(0, r)$ onto $D(0, r^2)$, and the half disc $\{ |z| < 1, \operatorname{Re} z > 0 \}$ onto the unit disc minus the half line $(-1, 0]$.
2. Let $a \ne 0$ and $0 < r \le |a|$. Show that the image of $D(a, r)$ contains $D(a^2, r(2|a| - r))$.
3. Show that $x \mapsto x^2$ is not an open map from $\mathbb{R}$ to $\mathbb{R}$. Which step of the proof of @thm:argp-open-mapping has no real analogue?
:::

::: exercise exr:argp-stable-cubic {level=2}
Decide with @thm:argp-routh-hurwitz which polynomials are stable: $z^3 + 4z^2 + 5z + 2$, $z^3 + z^2 + 4z + 30$ and $z^4 + 2z^3 + 3z^2 + 2z + 1$. For the second one, find $L$ and $R$ of @prop:argp-imaginary-axis from the change of argument of $p(iy)$.
:::

::: exercise exr:argp-one-root {level=2}
Let $\lambda > 1$. Show that $z e^{\lambda - z} = 1$ has exactly one solution in the unit disc, and that it is real and positive.
:::

::: exercise exr:argp-principle-direct {level=3}
Prove @eq:argp-inside for a circle $\gamma = C(c, r)$ without the residue theorem. Write $f = g \prod_j (z - a_j) / \prod_k (z - b_k)$ with $g$ holomorphic and without zeros on a disc $D(c, r')$, $r' > r$, and use @eq:argp-log-rules and @thm:cint-cauchy-disc.
:::

::: exercise exr:argp-rouche-symmetric {level=3}
Let $f$, $g$, $U$ and $\Gamma$ be as in @thm:argp-rouche, but assume only that
$$ |f(z) - g(z)| < |f(z)| + |g(z)| \qquad \text{for all } z \in \Gamma^* . $$
Show that the conclusion of @thm:argp-rouche still holds. Hint: show that $g/f$ takes no value in $(-\infty, 0]$ on $\Gamma^*$, and use the principal branch of the logarithm.
:::

::: exercise exr:argp-open-minimum {level=3}
Prove @thm:argp-open-mapping without the argument principle. Let $f$ be holomorphic and not constant near $\bar D(a, r)$, with $f(z) \ne f(a)$ on $C(a, r)$, and let $\delta = \frac12 \min_{C(a, r)} |f - f(a)|$. For $|w - f(a)| < \delta$, apply @cor:cif-minimum-modulus to $f - w$ on $D(a, r)$ to show that $f - w$ has a zero in $D(a, r)$.
:::

::: exercise exr:argp-hurwitz-integral {level=3}
Prove part 1 of @thm:argp-hurwitz without Rouché's theorem. Show that $f_n'/f_n \to f'/f$ uniformly on $C(a, r)$, with @thm:cif-weierstrass, and deduce that the integers $\frac{1}{2\pi i} \oint_{C(a, r)} f_n'/f_n \, dz$ converge to the count of the zeros of $f$.
:::

::: exercise exr:argp-szego {level=4 source=szego1924}
Let $s_n(w) = \sum_{k = 0}^{n} w^k/k!$.

1. Let $|z| > 1$. Show that $\frac{n!}{(nz)^n} s_n(nz) \to \frac{1}{1 - 1/z}$ as $n \to \infty$, locally uniformly in $|z| > 1$. Hint: write the sum from the last term and use dominated convergence.
2. Let $|z| < 1$. Show that $\frac{n!}{(nz)^n} \big( e^{nz} - s_n(nz) \big) \to \frac{z}{1 - z}$, locally uniformly in $|z| < 1$.
3. Use Stirling's formula to show that $\big| (nz)^n / (n! \, e^{nz}) \big|^{1/n} \to |z e^{1 - z}|$.
4. Let $K$ be a compact set that misses the circle $|z| = 1$ and the curve $|z e^{1 - z}| = 1$, $|z| \le 1$. Deduce that $s_n(nz)$ has no zero in $K$ for large $n$.
:::

::: exercise exr:argp-delves-lyness {level=4 source=delveslyness1967}
Let $f$ be holomorphic on $D(0, R)$ with the zeros $a_1, \dots, a_m$ in $D(0, r)$, no zero on $C(0, r)$, and no other zero in $D(0, \rho)$, where $r < \rho \le R$.

1. Let $\omega = e^{2\pi i/N}$ and $|a| < r$. Show that $\frac{1}{N} \sum_{k = 0}^{N - 1} \frac{(r\omega^k)^{p + 1}}{r\omega^k - a} = \frac{a^p}{1 - (a/r)^N}$ for $0 \le p < N$.
2. Write $z^{p} f'/f = \sum_j z^p/(z - a_j) + z^p h(z)$ with $h$ holomorphic on $D(0, \rho)$. Use part 1 and @prop:cif-trapezoid-error to show that the error of @eq:argp-trapezoid is at most a constant times $\max_j (|a_j|/r)^{N} + (r/\rho')^{N}$ for each $\rho' < \rho$.
3. Explain why Delves and Lyness subdivide the disc when $s_0$ is larger than a few units, and why they keep the circle away from all zeros.
:::

::: exercise exr:argp-count-compute {level=2 compute=true}
Let $f(z) = e^{z} - 5z^2$. Its zeros with modulus below $20$ are $-0.3714$, $0.6053$, $4.7079$, $6.2633 \pm 8.1095 i$ and $7.2119 \pm 14.8012 i$.

1. Use the Go function of @alg:argp-count to count the zeros of $f$ in the squares $|\operatorname{Re} z|, |\operatorname{Im} z| < h$ for $h = 1$, $5$, $8$ and $9$, with $n = 1$ and $n = 4$ starting steps per edge.
2. Remove the halving from the function and repeat with $n = 1$, $2$, $4$ and $8$.
3. Explain the results with the remark on the halving rule in @sec:argp-counting.
:::

::: exercise exr:argp-lean {level=2 lean=true}
Prove in Lean with Mathlib that a nonconstant entire function $f \colon \mathbb{C} \to \mathbb{C}$ has an open range. Use `AnalyticOnNhd.is_constant_or_isOpen` on `Set.univ`.
:::

::: lean exr:argp-lean
:::
