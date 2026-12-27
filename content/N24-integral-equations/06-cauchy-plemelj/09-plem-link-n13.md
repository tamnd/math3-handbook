---
title: "Link: singular integrals"
---

This section connects the chapter with the harmonic analysis of N13. Nothing later depends on it.

## Densities in $L^p$ {#sec:plem-link-lp link=N13}

By @prop:plem-line the operator $S$ on the line is $i$ times the Hilbert transform. So @thm:hht-riesz, which is due to M. Riesz, is a statement on $S$: for $1 < p < \infty$ the operator $S$ has a bounded extension to $L^p(\mathbb{R})$, and there $S^2 = i^2 H^2 = I$.

On the circle N13 has the [[periodic-conjugate-function|periodic conjugate function]] $\tilde f$ with the factors $-i \operatorname{sgn} k$ (@def:hht-conjugate). By @eq:plem-circle
$$ S\varphi = i \tilde \varphi + \hat \varphi(0) . $$ {#eq:plem-conjugate}
Hence @prop:hht-conjugate gives a bounded extension of $S$ to $L^p(\mathbb{T})$ for $1 < p < \infty$.

For a closed curve of class $C^2$ we use @eq:plem-compare. The remaining integral operator has a continuous kernel on a bounded set, so it maps $L^1$ to continuous functions. Therefore $S$ has a bounded extension to $L^p(\Gamma)$ for $1 < p < \infty$. By density $S^2 = I$ again, so $P_+$ and $P_-$ are bounded projections on $L^p(\Gamma)$, and $\varphi = P_+ \varphi + P_- \varphi$. This is the first statement of the last part of @sec:plem-circle, now with a proof.

## Curves with corners {#sec:plem-link-lipschitz link=N13}

Let $g \colon \mathbb{R} \to \mathbb{R}$ satisfy $|g(x) - g(y)| \le N |x - y|$, and let $\Gamma$ be its graph. In the parameter $x$ the kernel of $S$ is $\frac{1}{\pi i}(1 + i g'(y)) \, K(x, y)$ with
$$ K(x, y) = \frac{1}{y - x + i (g(y) - g(x))} . $$ {#eq:plem-graph-kernel}
The factor $1 + i g'(y)$ is a bounded function of $y$ that exists almost everywhere. So the question is if the operator with the kernel $K$ is bounded.

$K$ is a [[calderon-zygmund-kernel|Calderón-Zygmund kernel]] with $\delta = 1$ (@def:hcz-kernel). First, $|K(x, y)| \le \frac{1}{|x - y|}$, because the real part of the denominator is $y - x$. Second, let $|x - z| > 2|y - z|$. Then $|x - y| \ge \frac12 |x - z|$, and
$$ |K(x, y) - K(x, z)| = \frac{|z - y + i(g(z) - g(y))|}{|x - y + i(g(x) - g(y))| \, |x - z + i(g(x) - g(z))|} \le \frac{2 (1 + N) |y - z|}{|x - z|^2} . $$
Since $K(y, x) = -K(x, y)$, the third condition follows from the second.

So the methods of N13 apply. If the operator is bounded on $L^2(\mathbb{R})$, then @thm:hcz-weak gives the bounds on $L^p$ for $1 < p < \infty$ and the weak bound for $p = 1$. But the bound on $L^2$ is the difficult part here. $K$ is not a function of $x - y$, so there is no multiplier, and @thm:hcz-main does not help. This bound is the theorem of Coifman, McIntosh and Meyer.

## Limits at almost every point {#sec:plem-link-pointwise link=N13}

For $\varphi \in L^p(\Gamma)$ the operator $S$ was defined by an extension. Does the principal value exist? On the line N13 answers this with the maximal Hilbert transform: for $f \in L^p(\mathbb{R})$ with $1 \le p < \infty$ the integrals with the gap $|x - y| \le \varepsilon$ converge for almost every $x$ (@cor:hht-pointwise).

This gives the same on a closed curve $\Gamma$ of class $C^2$. The kernel $\frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)}$ differs from $\frac{1}{\sigma - s}$ by a bounded function for $|\sigma - s| \le \pi$, by @lem:plem-comparison. So the principal value with a gap in the parameter exists for almost every $s$. The gap $|\tau - t| \le \varepsilon$ is an interval of $\sigma$ whose ends differ from $s \pm \frac{\varepsilon}{|\gamma'(s)|}$ by at most $B \varepsilon^2$. On these two short pieces the kernel is at most $\frac{B}{\varepsilon}$. Let $f(\sigma) = \varphi(\gamma(\sigma))$. If $s$ is a Lebesgue point of $f$, the integral of $|f(\sigma) - f(s)|$ over both pieces is $o(\varepsilon)$, and the integral of $|f(s)|$ is $O(\varepsilon^2)$. So the change of the gap gives an error that tends to 0.

For $p > 1$ this principal value, divided by $\pi i$, is $S\varphi$ at almost every point. Indeed, the bound of the maximal function in @cor:hht-pointwise and the bounded difference of the kernels show that it defines a bounded operator on $L^p(\Gamma)$. This operator agrees with $S$ on the Hölder functions, and they are dense in $L^p(\Gamma)$.
