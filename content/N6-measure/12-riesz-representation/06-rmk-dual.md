---
title: "The dual of $C_0(X)$ and weak convergence"
---

A continuous function $f : X \to \mathbb{R}$ vanishes at infinity if the set $\{|f| \ge \varepsilon\}$ is compact for every $\varepsilon > 0$. These functions form the space $C_0(X)$, with the uniform norm $\lVert f \rVert_X$. On $\mathbb{R}$, $e^{-x^2}$ is in $C_0(\mathbb{R})$ and not in $C_c(\mathbb{R})$, and the constant $1$ is in neither. A uniform limit of functions in $C_0(X)$ is in $C_0(X)$: if $\lVert f - g \rVert_X < \varepsilon/2$, then $\{|f| \ge \varepsilon\}$ is a closed subset of the compact set $\{|g| \ge \varepsilon/2\}$.

$C_c(X)$ is dense in $C_0(X)$. Let $f \in C_0(X)$ and $\varepsilon > 0$, and take $\varphi$ with $\{|f| \ge \varepsilon\} \prec \varphi$. Then $\varphi f \in C_c(X)$, and $|f - \varphi f| = (1 - \varphi) |f| < \varepsilon$ at every point.

A bounded linear functional on $C_0(X)$ is a linear map $\Lambda$ with $|\Lambda f| \le M \lVert f \rVert_X$ for some $M$. The least such $M$ is its norm $\lVert \Lambda \rVert$. Integrals against signed measures give such maps. For a signed measure $\nu$ on $\mathcal{B}(X)$ (@def:radn-signed) with Jordan decomposition $\nu = \nu^+ - \nu^-$, let $\int f \, d\nu = \int f \, d\nu^+ - \int f \, d\nu^-$. We call $\nu$ a signed Radon measure if its total variation $|\nu| = \nu^+ + \nu^-$ is a Radon measure.

::: theorem thm:rmk-dual (The dual of $C_0(X)$)
For a signed Radon measure $\nu$ on $X$, the map $\Lambda_\nu f = \int f \, d\nu$ is a bounded linear functional on $C_0(X)$ with $\lVert \Lambda_\nu \rVert = |\nu|(X)$. Every bounded linear functional on $C_0(X)$ is $\Lambda_\nu$ for exactly one signed Radon measure $\nu$.
:::

We prove the theorem for positive functionals, those with $\Lambda f \ge 0$ for $f \ge 0$. A positive functional on $C_0(X)$ is bounded, and its measure is a finite Radon measure $\mu$ with $\lVert \Lambda \rVert = \mu(X)$.

::: proof
Let $\Lambda$ be positive on $C_0(X)$. Suppose that $\Lambda f$ is not bounded on the functions $f \ge 0$ with $\lVert f \rVert_X \le 1$. Then there are such $f_n$ with $\Lambda f_n \ge 4^n$. The series $g = \sum_n 2^{-n} f_n$ converges uniformly, so $g \in C_0(X)$, and $g \ge 2^{-n} f_n$ gives $\Lambda g \ge 2^n$ for every $n$, which is false. So $\Lambda f \le M$ for these $f$, and $|\Lambda f| \le \Lambda f^+ + \Lambda f^- \le 2M \lVert f \rVert_X$ for all $f$.

On $C_c(X)$ the functional is positive, so @thm:rmk-riesz gives a Radon measure $\mu$ with $\Lambda f = \int f \, d\mu$ for $f \in C_c(X)$. Then $\mu(X) = \sup \{\Lambda f : f \prec X\} \le \lVert \Lambda \rVert$. So $\mu$ is finite, and $|\int f \, d\mu| \le \mu(X) \lVert f \rVert_X$ for $f \in C_0(X)$. The two bounded functionals $\Lambda$ and $f \mapsto \int f \, d\mu$ agree on the dense set $C_c(X)$, so they agree on $C_0(X)$, and $\lVert \Lambda \rVert \le \mu(X)$. A second such measure would represent $\Lambda$ on $C_c(X)$, so it equals $\mu$ by @thm:rmk-riesz.
:::

A general $\Lambda$ splits as $\Lambda = \Lambda^+ - \Lambda^-$ with positive $\Lambda^\pm$, as in the proof of @thm:bv-riesz in N3: let $\Lambda^+ f = \sup \{\Lambda g : 0 \le g \le f\}$ for $f \ge 0$, and $\Lambda^+ f = \Lambda^+ f^+ - \Lambda^+ f^-$ in general. The measures of $\Lambda^+$ and $\Lambda^-$ give $\nu$. That $|\nu|$ is a Radon measure and that $\lVert \Lambda_\nu \rVert = |\nu|(X)$ take more work [@folland1999, Theorem 7.17]. The inequality $\lVert \Lambda_\nu \rVert \le |\nu|(X)$ is easy, since $|\int f \, d\nu| \le \int |f| \, d|\nu|$. The space of bounded linear functionals on a normed space is its dual, which a later volume on functional analysis studies.

## Weak convergence

The theorem identifies finite Radon measures with positive functionals. So we may call measures close when their integrals of continuous functions are close.

::: definition def:rmk-weak-convergence (Weak convergence)
Let $\mu$ and $\mu_1, \mu_2, \dots$ be finite Radon measures on $X$. The sequence $\mu_n$ **converges weakly** to $\mu$ if $\int f \, d\mu_n \to \int f \, d\mu$ for every bounded continuous $f : X \to \mathbb{R}$.
:::

If we test only with $f \in C_c(X)$, the convergence is called vague. Vague convergence lets mass escape to infinity: $\delta_n$ on $\mathbb{R}$ tends to $0$ vaguely, but not weakly (@exr:rmk-dirac-limit). Riemann sums are integrals against measures with finitely many atoms.

::: proposition prop:rmk-riemann-sums (Riemann sums as measures)
Let $\mu_n = \frac1n (\delta_{1/n} + \delta_{2/n} + \dots + \delta_{n/n})$ on $[0, 1]$. If $|f(x) - f(y)| \le L |x - y|$ on $[0, 1]$, then
$$ \Big| \int f \, d\mu_n - \int_0^1 f \, dx \Big| \le \frac{L}{2n} . $$
The measures $\mu_n$ converge weakly to Lebesgue measure on $[0, 1]$.
:::

::: proof
The difference is $\sum_{k=1}^{n} \int_{(k-1)/n}^{k/n} (f(k/n) - f(x)) \, dx$. Each term is at most $\int_{(k-1)/n}^{k/n} L (k/n - x) \, dx = L/(2n^2)$ in absolute value, and there are $n$ terms. Now let $f$ be continuous and $\varepsilon > 0$. It is uniformly continuous, so the function $g$ that agrees with $f$ at the points $j/N$ and is linear between them has $\lVert f - g \rVert_X < \varepsilon$ for a large $N$. It is Lipschitz with some constant $L$, so the difference for $f$ is less than $2 \varepsilon + L/(2n)$.
:::

::: algorithm alg:rmk-weak (Integral against the measure of a Riemann sum)
1. given a function $f$ on $[0, 1]$ and $n \ge 1$
2. set $s = 0$
3. for $k = 1, \dots, n$
4. | add $f(k/n)$ to $s$
5. return $s/n$
:::

```go file=examples/N6/riesz/riesz.go region=weak
s := 0.0
for k := 1; k <= n; k++ {
    s += f(float64(k) / float64(n))
}
return s / float64(n)
```

@fig:rmk-weak shows the measures and the errors. For $f(x) = x^2$, with $L = 2$, the error is $\frac1{2n} + \frac1{6n^2}$, about half the bound. For $f(x) = \sin \pi x$ it is near $\pi/(6n^2)$, since $f(0) = f(1)$ makes the sum equal to the trapezoid rule.

::: figure fig:rmk-weak {fig=n6-rmk-weak width=0.95}
Left: the measures $\mu_4$, $\mu_8$ and $\mu_{16}$ of @prop:rmk-riemann-sums, as stems at the points $k/n$. Right: the errors $|\int f \, d\mu_n - \int_0^1 f \, dx|$ for $n = 4, 8, \dots, 1024$ on logarithmic axes, for $x^2$ and $\sin \pi x$, with the dotted lines $\frac1{2n}$ and $\pi/(6n^2)$.
:::

Weak convergence does not give convergence on every Borel set. Each $\mu_n$ lives on the rational points, so $\mu_n(\mathbb{Q} \cap [0, 1]) = 1$ for every $n$, while the limit gives this set the measure $0$.

::: check chk:rmk-dual
1. Is $f(x) = 1/(1 + x^2)$ in $C_0(\mathbb{R})$? Is $\sin x$?
2. Let $\Lambda f = 2 f(0)$ on $C_0(\mathbb{R})$. Find its measure and $\lVert \Lambda \rVert$.
3. Find the weak limit of $\frac12 (\delta_{-1/n} + \delta_{1/n})$ on $\mathbb{R}$.
:::
