---
title: Distributions
---

Functions, measures, the delta and the principal value of $1/x$ all give linear maps on test functions with a bound on each compact set.

::: definition def:lcvx-distribution (Distribution)
A **Schwartz distribution** on $\Omega$ is a linear functional $u$ on $C_c^\infty(\Omega)$ with the following property. For each compact set $K \subseteq \Omega$ there are a constant $C$ and an integer $m \ge 0$ with
$$ |\langle u, \varphi \rangle| \le C \, p_m(\varphi) \qquad (\varphi \in \mathcal{D}_K) . $$ {#eq:lcvx-distribution-bound}
Here $\langle u, \varphi \rangle$ is the value of $u$ at $\varphi$, and $p_m$ is the norm @eq:lcvx-pm. The distributions on $\Omega$ form the vector space $\mathcal{D}'(\Omega)$.
:::

::: lean def:lcvx-distribution
:::

By @prop:lcvx-continuity, the bound says that $u$ is continuous on each Fréchet space $\mathcal{D}_K$. Equivalently, $\langle u, \varphi_j \rangle \to \langle u, \varphi \rangle$ for each sequence $\varphi_j \to \varphi$ in $\mathcal{D}(\Omega)$. Indeed, if the bound fails on $K$, there are $\varphi_m \in \mathcal{D}_K$ with $|\langle u, \varphi_m \rangle| > m \, p_m(\varphi_m)$. Then $\theta_m = \varphi_m / (m \, p_m(\varphi_m))$ has $p_k(\theta_m) \le 1/m$ for $k \le m$, so $\theta_m \to 0$, while $|\langle u, \theta_m \rangle| > 1$.

## Functions and measures

Let $g \in L^1_{\mathrm{loc}}(\Omega)$, that is, $g$ is integrable on each compact subset of $\Omega$. Then
$$ \langle u_g, \varphi \rangle = \int_\Omega g(x) \, \varphi(x) \, dx $$
defines a distribution, with $|\langle u_g, \varphi \rangle| \le \big( \int_K |g| \big) \, p_0(\varphi)$ on $\mathcal{D}_K$. By the next proposition $u_g$ determines $g$, so we write $g$ for $u_g$. Let $K_j$ be as in the proof of @thm:lcvx-mollifier-density.

::: proposition prop:lcvx-function-determined (A distribution determines the function)
Let $g \in L^1_{\mathrm{loc}}(\Omega)$ with $\int g \varphi \, dx = 0$ for each $\varphi \in C_c^\infty(\Omega)$. Then $g = 0$ almost everywhere. So $u_{g_1} = u_{g_2}$ exactly when $g_1 = g_2$ almost everywhere.
:::

::: proof
Fix $j$, let $G = g \, \mathbf{1}_{K_{j+1}}$, extended by $0$, and let $0 < \varepsilon \le 1/(j (j + 1))$. For $x \in K_j$, the ball $B(x, \varepsilon)$ lies in $K_{j+1}$, and $y \mapsto \rho_\varepsilon(x - y)$ is a test function on $\Omega$. So
$$ G * \rho_\varepsilon(x) = \int g(y) \, \rho_\varepsilon(x - y) \, dy = 0 . $$
By @prop:ldiff-approximate-identity, $G * \rho_\varepsilon(x) \to G(x) = g(x)$ for almost every $x \in K_j$. So $g = 0$ almost everywhere on $K_j$, and on the union $\Omega$ of the $K_j$.
:::

::: lean prop:lcvx-function-determined
:::

For $a \in \Omega$, the **Dirac delta distribution** $\delta_a$ is
$$ \langle \delta_a , \varphi \rangle = \varphi(a) , $$
with $|\langle \delta_a, \varphi \rangle| \le p_0(\varphi)$. We write $\delta$ for $\delta_0$. It is the Dirac measure of N6 acting on test functions, and it is not a function. If $g \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ had $\int g \varphi \, dx = \varphi(0)$ for all $\varphi$, then @prop:lcvx-function-determined on $\mathbb{R}^n \setminus \{0\}$ would give $g = 0$ almost everywhere, and then $\psi(0) = 0$, which is false.

A Radon measure $\mu$ on $\Omega$ (@def:rmk-radon) gives $\langle \mu, \varphi \rangle = \int \varphi \, d\mu$, with $|\langle \mu, \varphi \rangle| \le \mu(K) \, p_0(\varphi)$. Two Radon measures with the same distribution agree on $C_c(\Omega)$, by part 3 of @thm:lcvx-mollifier-density, so they are equal by @thm:rmk-riesz.

## The principal value of 1/x

The function $1/x$ is not integrable near $0$, but its odd symmetry gives a distribution.

::: proposition prop:lcvx-principal-value (The principal value of 1/x)
Let $\varphi \in C_c^\infty(\mathbb{R})$ with support in $[-R, R]$. The limit
$$ \Big\langle \operatorname{pv} \frac{1}{x} , \varphi \Big\rangle = \lim_{\varepsilon \to 0} \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx $$ {#eq:lcvx-pv}
exists, it equals $\int_0^\infty \frac{\varphi(x) - \varphi(-x)}{x} \, dx$, and its absolute value is at most $2 R \sup |\varphi'|$. So @eq:lcvx-pv defines a distribution on $\mathbb{R}$.
:::

::: proof
The change of variable $x \mapsto -x$ on $(-\infty, -\varepsilon]$ gives
$$ \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x} \, dx = \int_\varepsilon^R \frac{\varphi(x) - \varphi(-x)}{x} \, dx . $$
By the mean value theorem, $|\varphi(x) - \varphi(-x)| \le 2 x \sup |\varphi'|$. So the integrand is bounded by $2 \sup |\varphi'|$, and the limit exists with the stated bound, which is @eq:lcvx-distribution-bound with $C = 2 R$ and $m = 1$.
:::

::: lean prop:lcvx-principal-value
:::

This distribution is the **principal value of 1/x**. @fig:lcvx-principal-value shows the idea: near the gap, the large values on the two sides nearly cancel.

::: figure fig:lcvx-principal-value {fig=n7-lcvx-principal-value width=0.95}
Left: the graph of $1/x$ with the interval $(-\varepsilon, \varepsilon)$ removed, for $\varepsilon = 0.2$. Right: the products $\varphi(x)/x$ for a test function $\varphi$ with $\varphi(0) \ne 0$. The shaded areas on the two sides of the gap have opposite signs.
:::

## The order of a distribution

In @eq:lcvx-distribution-bound the integer $m$ may depend on $K$. A distribution has order at most $m$ if the bound holds with this $m$ on each $K$, with $C$ depending on $K$. The **order of a distribution** is the least such $m$, or $\infty$. The principal value of $1/x$ has order at most $1$.

For a compact $K \subseteq \Omega$ and $s > 0$ with $K_{2 s} \subseteq \Omega$, the function $\chi = \mathbf{1}_{K_s} * \rho_s$ is a test function with $0 \le \chi \le 1$, $\chi = 1$ on $K$ and support in $K_{2 s}$, by part 1 of @thm:lcvx-mollifier-density. We call it a cutoff.

::: proposition prop:lcvx-order (Distributions of order 0 and of infinite order)
1. The distribution of a function in $L^1_{\mathrm{loc}}(\Omega)$, of a Radon measure, or of a delta $\delta_a$ has order $0$.
2. The distribution $\langle u, \varphi \rangle = \sum_{k \ge 1} \varphi^{(k)}(k)$ on $\mathbb{R}$ has infinite order.
:::

::: proof
Part 1 is the bounds above. In part 2, if $K \subseteq [-N, N]$, then $|\langle u, \varphi \rangle| \le N \, p_N(\varphi)$ on $\mathcal{D}_K$. Suppose that $u$ has order at most $m$, with the constant $C$ on $[k - 1, k + 1]$ for $k = m + 1$. Let $\theta(x) = \chi(x) \, x^k / k!$ for a cutoff $\chi$ with $\chi = 1$ near $0$ and support in $(-1, 1)$. For $0 < r \le 1$, the test function $\varphi_r(x) = r^k \theta((x - k)/r)$ has support in $(k - 1, k + 1)$, so $\langle u, \varphi_r \rangle = \theta^{(k)}(0) = 1$. Its derivatives of order $j \le m$ are $r^{k - j} \theta^{(j)}((x - k)/r)$, so $p_m(\varphi_r) \le r \, p_m(\theta)$. Then $1 \le C r \, p_m(\theta)$ for all $r$, which is false.
:::

::: lean prop:lcvx-order
:::

## The support of a distribution

A distribution $u$ vanishes on an open set $V \subseteq \Omega$ if $\langle u, \varphi \rangle = 0$ for each $\varphi$ with support in $V$. The **support of a distribution** $u$, written $\operatorname{supp} u$, is the closed set of the points of $\Omega$ with no open neighbourhood on which $u$ vanishes.

::: lemma lem:lcvx-local (Vanishing is local)
If $u \in \mathcal{D}'(\Omega)$ vanishes on each set of a family of open sets, then it vanishes on their union. In particular, $u$ vanishes on $\Omega \setminus \operatorname{supp} u$.
:::

::: proof
Let $\varphi$ have support $K$ in the union. Each $x \in K$ has a ball $B(x, 2 r)$ inside a set of the family, and finitely many balls $B(x_l, r_l)$ cover $K$. The test functions $\eta_l(y) = \psi((y - x_l)/r_l)$ have supports inside sets of the family, and $\eta = \sum_l \eta_l$ is positive on the union $U$ of the balls. Let $\varphi_l = \varphi \, \eta_l / \eta$ on $U$ and $\varphi_l = 0$ on $\Omega \setminus K$. The formulas agree on $U \setminus K$, so $\varphi_l$ is smooth. Then $\varphi = \sum_l \varphi_l$, and $\langle u, \varphi_l \rangle = 0$.
:::

::: lean lem:lcvx-local
:::

For continuous $g$, @prop:lcvx-function-determined shows that $u_g$ vanishes on $V$ exactly when $g = 0$ on $V$. So $\operatorname{supp} u_g = \operatorname{supp} g$.

::: proposition prop:lcvx-point-support (Distributions supported at a point) {lean="none: the proof needs the Taylor formula in several variables with bounds for all the derivatives of the remainder, which Mathlib does not have"}
Let $u \in \mathcal{D}'(\mathbb{R}^n)$ with $\operatorname{supp} u \subseteq \{0\}$. Then there are an $m$ and constants $c_\alpha$ with
$$ \langle u, \varphi \rangle = \sum_{|\alpha| \le m} c_\alpha \, \partial^\alpha \varphi(0) \qquad (\varphi \in C_c^\infty(\mathbb{R}^n)) . $$
:::

::: proof
Let $C$ and $m$ be the constants of @eq:lcvx-distribution-bound for $K = \overline{B}(0, 1)$. Take a cutoff $\chi$ with $\chi = 1$ on $B(0, \frac12)$ and support in $K$, and $\chi_r(x) = \chi(x/r)$ for $0 < r \le 1$.

First let $\partial^\alpha \varphi(0) = 0$ for all $|\alpha| \le m$. By @lem:lcvx-local, $\langle u, (1 - \chi_r) \varphi \rangle = 0$. Hence $|\langle u, \varphi \rangle| = |\langle u, \chi_r \varphi \rangle| \le C \, p_m(\chi_r \varphi)$. For $|\beta| \le m$, the Leibniz rule writes $\partial^\beta (\chi_r \varphi)$ as a sum of terms $\partial^{\beta - \gamma} \chi_r \, \partial^\gamma \varphi$, which vanish for $|x| > r$. Here $|\partial^{\beta - \gamma} \chi_r| \le r^{-|\beta - \gamma|} p_m(\chi)$. The derivatives of $\partial^\gamma \varphi$ of order at most $m - |\gamma|$ vanish at $0$. Taylor's formula of order $m - |\gamma|$ (@thm:taylor-higher-order-rn), or the mean value theorem if $|\gamma| = m$, for the real and imaginary parts gives $|\partial^\gamma \varphi(x)| \le A |x|^{m + 1 - |\gamma|}$ for $|x| \le 1$, with $A$ depending on $n$, $m$ and $p_{m+1}(\varphi)$. So each term is at most a constant times $r^{m + 1 - |\beta|} \le r$. Hence $p_m(\chi_r \varphi) \to 0$ as $r \to 0$, and $\langle u, \varphi \rangle = 0$.

For a general $\varphi$, apply this to $\varphi - \chi \sum_{|\alpha| \le m} \partial^\alpha \varphi(0) \, x^\alpha / \alpha!$. So $\langle u, \varphi \rangle = \sum_{|\alpha| \le m} c_\alpha \, \partial^\alpha \varphi(0)$ with $c_\alpha = \langle u, \chi x^\alpha \rangle / \alpha!$.
:::

## Pairing on a computer

On a computer we pair by quadrature. For the principal value we use the symmetric form of @prop:lcvx-principal-value, which has no singular point.

::: algorithm alg:lcvx-pairing (Pair a distribution with a test function)
1. given a test function $\varphi$ with support in $[-R, R]$, a number $N$ of subintervals, and a distribution: a density $g$, a point mass $c \, \delta_a$, or $\operatorname{pv} \frac{1}{x}$
2. for a point mass, return $c \, \varphi(a)$
3. for a density, let $h = 2 R / N$ and $x_i = -R + (i + \frac12) h$, and return $h \sum_{i < N} g(x_i) \varphi(x_i)$
4. for the principal value, let $h = R/N$ and $x_i = (i + \frac12) h$, and return $h \sum_{i < N} (\varphi(x_i) - \varphi(-x_i)) / x_i$
:::

```go file=examples/N7/distrib/distrib.go region=pairing
switch d.Kind {
case Point:
    return d.C * phi(d.A)
case Density:
    h := 2 * r / float64(n)
    s := 0.0
    for i := range n {
        x := -r + (float64(i)+0.5)*h
        s += d.G(x) * phi(x)
    }
    return h * s
default:
    h := r / float64(n)
    s := 0.0
    for i := range n {
        x := (float64(i) + 0.5) * h
        s += (phi(x) - phi(-x)) / x
    }
    return h * s
}
```

In step 4 the midpoints are positive, so the quotient is never taken at $x = 0$.

::: check chk:lcvx-distributions
1. Is $\varphi \mapsto \varphi'(0)^2$ a distribution? Is $\varphi \mapsto \int_0^1 \varphi'(x) \, dx$?
2. Find the support of the distribution $\varphi \mapsto \int_0^1 \varphi(x) \, dx + \varphi(3)$.
3. Compute $\langle \operatorname{pv} \frac1x, \varphi \rangle$ for an even test function $\varphi$.
:::
