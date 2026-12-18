---
title: The Radon-Nikodym theorem
---

How can we find a density $g$ of $\nu$ with respect to $\mu$, when it exists? On a small interval $I$ around $x$, $\nu(I) = \int_I g \, d\mu \approx g(x) \mu(I)$. So the ratios $\nu(I) / \mu(I)$ on smaller and smaller intervals should tend to $g(x)$. @fig:radn-ratios shows this on the dyadic intervals $I = (k 2^{-n}, (k + 1) 2^{-n}]$.

::: figure fig:radn-ratios {fig=n6-radn-ratios width=0.95}
The measure $\nu = g \cdot m$ on $[0, 1]$, with $g(x) = 1 + 0.8 \sin 2\pi x$. The step functions are the ratios $\nu(I) / m(I)$ on the dyadic intervals of length $2^{-n}$, for $n = 2$, $4$ and $6$. As $n$ grows they come close to $g$, drawn as a thin curve.
:::

::: algorithm alg:radn-dyadic (Dyadic ratios of two measures)
1. given the distribution functions $F$ of $\nu$ and $M$ of $\mu$ on $[0, 1]$, a point $x \in (0, 1]$ and a level $n$
2. set $k = \lceil 2^n x \rceil - 1$, $s = k 2^{-n}$ and $t = (k + 1) 2^{-n}$
3. return $(F(t) - F(s)) / (M(t) - M(s))$, the ratio $\nu(I) / \mu(I)$ on $I = (s, t]$
:::

```go file=examples/N6/radon/radon.go region=dyadic
// x lies in (k w, (k+1) w], with w = 2^-n
w := math.Ldexp(1, -n)
k := math.Ceil(x/w) - 1
s, t := k*w, (k+1)*w
return (F(t) - F(s)) / (M(t) - M(s))
```

For $\mu = m$ and a continuous density the ratios tend to $g(x)$ at every point, by the mean value theorem for integrals. For $\mu = m$ and an integrable density they tend to $g(x)$ at almost every point. This is Lebesgue's differentiation theorem, which Chapter 10 proves. Here we prove that the density exists, by a different road.

::: theorem thm:radn-radon-nikodym (Radon-Nikodym theorem)
Let $\mu$ and $\nu$ be σ-finite measures on $(X, \mathcal{A})$ with $\nu \ll \mu$. Then there is a measurable $g : X \to [0, \infty)$ with
$$ \nu(A) = \int_A g \, d\mu \qquad (A \in \mathcal{A}) , $$ {#eq:radn-rn}
and two such functions are equal $\mu$-almost everywhere. If $\nu$ is a signed measure with $\nu \ll \mu$, then @eq:radn-rn holds for a function $g$ that is integrable for $\mu$ and unique $\mu$-almost everywhere.
:::

::: proof
First let $\mu$ and $\nu$ be finite, and put $\rho = \mu + \nu$. For $f \in L^2(\rho)$, Hölder's inequality (@thm:lsp-holder) gives
$$ \Big| \int f \, d\nu \Big| \le \int |f| \, d\rho \le \rho(X)^{1/2} \Big( \int f^2 \, d\rho \Big)^{1/2} . $$
A $\rho$-null set is $\nu$-null, so $\Lambda f = \int f \, d\nu$ is a bounded linear functional on $L^2(\rho)$. By @prop:lsp-l2-functional there is an $h \in L^2(\rho)$ with $\int f \, d\nu = \int f h \, d\rho$ for every $f \in L^2(\rho)$. For $f = \mathbf{1}_A$ this says $0 \le \nu(A) = \int_A h \, d\rho \le \rho(A)$. With $A = \{h < 0\}$ and $A = \{h > 1\}$ we see that these sets are $\rho$-null, so we may take $0 \le h \le 1$. Since $\rho = \mu + \nu$,
$$ \int f (1 - h) \, d\nu = \int f h \, d\mu . $$ {#eq:radn-von-neumann}
This holds for bounded measurable $f \ge 0$. By @thm:mct-monotone, applied to $\min(f, j)$, it holds for every measurable $f \ge 0$.

Let $Z = \{h = 1\}$. With $f = \mathbf{1}_Z$, @eq:radn-von-neumann gives $0 = \int_Z h \, d\mu = \mu(Z)$, so $\nu(Z) = 0$ too. Now take $f = \mathbf{1}_{A \setminus Z} / (1 - h)$. The left side of @eq:radn-von-neumann is $\nu(A \setminus Z) = \nu(A)$, and the right side is $\int_A g \, d\mu$ for $g = h / (1 - h)$ off $Z$ and $g = 0$ on $Z$.

In the σ-finite case, split $X$ into disjoint sets $X_k$ of finite $\mu$-measure and finite $\nu$-measure. The finite case gives $g_k$ on each $X_k$. Then $g = \sum_k g_k \mathbf{1}_{X_k}$ satisfies @eq:radn-rn, by countable additivity on both sides. The uniqueness and the case of a signed $\nu$ are @exr:radn-rn-proof.
:::

This proof is von Neumann's. @fig:radn-von-neumann follows it for $\mu = m$ and $\nu = 2x \, dx$ on $[0, 1]$. Here $\rho$ has the density $1 + 2x$, the function that represents $\Lambda$ is $h = \frac{2x}{1 + 2x}$, and $g = \frac{h}{1 - h} = 2x$.

::: figure fig:radn-von-neumann {fig=n6-radn-von-neumann width=0.95}
Von Neumann's proof for $\mu = m$ and $\nu = 2x \, dx$ on $[0, 1]$. Left: the densities $1$ of $\mu$, $2x$ of $\nu$ and $1 + 2x$ of $\rho = \mu + \nu$. Right: the function $h = \frac{2x}{1 + 2x}$ with $\int f \, d\nu = \int f h \, d\rho$, which stays between $0$ and $1$, and the density $g = \frac{h}{1 - h} = 2x$.
:::

::: definition def:radn-derivative (Radon-Nikodym derivative)
The function $g$ of @thm:radn-radon-nikodym is the **Radon-Nikodym derivative** of $\nu$ with respect to $\mu$, written $\frac{d\nu}{d\mu}$. It is defined up to equality $\mu$-almost everywhere.
:::

::: pitfall pit:radn-counting (The measure $\mu$ must be σ-finite)
Let $\kappa$ be the counting measure on the Borel sets of $[0, 1]$. Only $\emptyset$ is $\kappa$-null, so $m \ll \kappa$. If $m = g \cdot \kappa$, then $0 = m(\{x\}) = g(x)$ for every $x$, so $m = 0$, which is false. The counting measure on $[0, 1]$ is not σ-finite.
:::

The derivatives obey the rules of the notation.

::: proposition prop:radn-chain-rule (Chain rule)
Let $\lambda$, $\nu$ and $\mu$ be σ-finite measures with $\lambda \ll \nu \ll \mu$.

1. For every measurable $f \ge 0$, $\int f \, d\nu = \int f \frac{d\nu}{d\mu} \, d\mu$.
2. $\lambda \ll \mu$ and $\frac{d\lambda}{d\mu} = \frac{d\lambda}{d\nu} \frac{d\nu}{d\mu}$ $\mu$-almost everywhere.
:::

::: proof
Part 1 is @eq:mct-density for $\nu = \frac{d\nu}{d\mu} \cdot \mu$. For part 2, a $\mu$-null set is $\nu$-null and then $\lambda$-null. By part 1 with $f = \mathbf{1}_A \frac{d\lambda}{d\nu}$, $\lambda(A) = \int_A \frac{d\lambda}{d\nu} \, d\nu = \int_A \frac{d\lambda}{d\nu} \frac{d\nu}{d\mu} \, d\mu$. The uniqueness in @thm:radn-radon-nikodym finishes the proof.
:::

::: check chk:radn-theorem
1. Find $\frac{d\nu}{dm}$ for $\nu(A) = \int_A e^{-x} \, dx$ on $[0, \infty)$, and find $\frac{dm}{d\nu}$.
2. In von Neumann's proof, why is the functional $\Lambda$ well defined on $L^2(\rho)$, whose elements are classes of functions?
3. Let $\mu$ and $\nu$ be finite with $\nu \le \mu$. Show that $0 \le \frac{d\nu}{d\mu} \le 1$ almost everywhere.
:::
