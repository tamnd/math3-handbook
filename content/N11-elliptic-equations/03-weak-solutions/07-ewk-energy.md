---
title: Energy and variable coefficients
---

## The least energy

For symmetric $A$ the weak solution is again the function of least energy, as in Dirichlet's principle (@thm:pne-weak).

::: proposition prop:ewk-minimum (Minimum of the energy)
Let $U$ be bounded, $A$ symmetric, $b = 0$ and $c \ge 0$. Let $\ell \in H^{-1}(U)$ and $g \in H^1(U)$, and let $u$ be the weak solution of $Lu = \ell$ with $u - g \in H_0^1(U)$. For $v \in H^1(U)$ with $v - g \in H_0^1(U)$ let
$$ J(v) = \frac12 a(v, v) - \ell(v - g) . $$ {#eq:ewk-energy-functional}
Then $J(v) = J(u) + \frac12 a(v - u, v - u)$. So $u$ is the only minimum of $J$.
:::

::: proof
Let $w = v - u \in H_0^1(U)$. Since $a$ is symmetric, $\frac12 a(u + w, u + w) = \frac12 a(u, u) + a(u, w) + \frac12 a(w, w)$. Here $a(u, w) = \ell(w)$, and $\ell(v - g) = \ell(u - g) + \ell(w)$. Subtract. The last term is positive for $w \ne 0$ by @eq:ewk-poincare.
:::

If $A$ is not symmetric, or $b \ne 0$, there is in general no such energy: at a minimum of $\frac12 a(v, v) - \ell(v)$ only the symmetric part of $a$ appears. So Lax-Milgram gives more than the direct method. The direct method gives more in another direction: it works for energies that are not quadratic (@prop:wtop-direct-method and N17).

## When the coefficients converge

We cannot measure $A$ exactly. Does a small error in $A$ make a small error in $u$?

::: proposition prop:ewk-stability (Stability)
Let $U$ be bounded and $\ell \in H^{-1}(U)$. Let $A_k$ satisfy @eq:ewk-elliptic with the same $a_0$, $a_1$ for all $k$, and let $A_k \to A$ almost everywhere. Let $u_k, u \in H_0^1(U)$ be the weak solutions of $-\operatorname{div}(A_k \nabla u_k) = \ell$ and $-\operatorname{div}(A \nabla u) = \ell$. Then $u_k \to u$ in $H^1(U)$.
:::

::: proof
The limit $A$ satisfies @eq:ewk-elliptic too. For $v \in H_0^1(U)$ both $\int_U A_k \nabla u_k \cdot \nabla v \, dx$ and $\int_U A \nabla u \cdot \nabla v \, dx$ are $\ell(v)$. So
$$ \int_U A_k \nabla (u_k - u) \cdot \nabla v \, dx = \int_U (A - A_k) \nabla u \cdot \nabla v \, dx . $$
Take $v = u_k - u$. It follows that $a_0 \lVert \nabla (u_k - u) \rVert \le \lVert (A - A_k) \nabla u \rVert$. The right side tends to $0$ by dominated convergence, with the bound $2a_1 |\nabla u|$. Use @eq:ewk-poincare.
:::

This is a tool for later chapters. A bounded measurable $A$ is an almost everywhere limit of smooth matrices $A_k = A * \rho_{1/k}$ with the same bounds, where $A = a_0 I$ outside $U$. So an estimate that is proved for smooth coefficients, with constants that depend only on $a_0$ and $a_1$, passes to all coefficients.

## When the coefficients oscillate

A weaker convergence of $A_k$ is not enough. The best example is a material with thin layers.

::: proposition prop:ewk-harmonic-mean (Thin layers)
Let $A \colon \mathbb{R} \to [a_0, a_1]$ be measurable with the period $1$, and let $\frac{1}{A_h} = \int_0^1 \frac{dy}{A(y)}$. For $f \in L^2(0, 1)$ and $\varepsilon > 0$ let $u_\varepsilon \in H_0^1(0, 1)$ be the weak solution of
$$ -\big( A(\tfrac x\varepsilon) \, u_\varepsilon' \big)' = f . $$ {#eq:ewk-thin-layers}
As $\varepsilon \to 0$, $u_\varepsilon$ converges uniformly and weakly in $H^1(0, 1)$ to the solution $u \in H_0^1(0, 1)$ of $-A_h u'' = f$. The fluxes $A(\frac x\varepsilon) \, u_\varepsilon'$ converge uniformly to $A_h u'$.
:::

::: proof
*An average.* Let $B(y) = \frac{1}{A(y)}$ and $m = \int_0^1 B \, dy = \frac{1}{A_h}$. We claim that for $g \in L^1(0, 1)$
$$ \int_0^x g(t) \, B(\tfrac t\varepsilon) \, dt \to m \int_0^x g(t) \, dt \qquad \text{uniformly in } x \in [0, 1] . $$ {#eq:ewk-average}
Let $g$ be the indicator function of an interval. An interval of the length $s$ consists of whole periods of the length $\varepsilon$ and a rest that is shorter than $\varepsilon$. So the integral of $B(\frac t\varepsilon)$ over it differs from $ms$ by at most $\frac{\varepsilon}{a_0}$. This proves the claim for step functions. Since $0 < B \le \frac{1}{a_0}$, and step functions are dense in $L^1(0, 1)$, it holds for all $g$.

*The solution.* Let $F(x) = \int_0^x f \, dt$. Equation @eq:ewk-thin-layers says that $A(\frac x\varepsilon) \, u_\varepsilon' = c_\varepsilon - F$ with a constant $c_\varepsilon$. So
$$ u_\varepsilon(x) = \int_0^x (c_\varepsilon - F(t)) \, B(\tfrac t\varepsilon) \, dt , $$
and $u_\varepsilon(1) = 0$ gives $c_\varepsilon$. By @eq:ewk-average for $g = F$ and $g = 1$ we have $c_\varepsilon \to c = \int_0^1 F \, dt$, and $u_\varepsilon \to u$ uniformly with $u(x) = m \int_0^x (c - F) \, dt$. This $u$ satisfies $u(0) = u(1) = 0$ and $A_h u' = c - F$, so $-A_h u'' = f$. The flux is $c_\varepsilon - F$, and it converges uniformly to $c - F = A_h u'$.

*Weak convergence.* The derivatives $u_\varepsilon'$ are bounded in $L^2(0, 1)$, and $\int_0^1 u_\varepsilon' \varphi \, dx = -\int_0^1 u_\varepsilon \varphi' \, dx \to \int_0^1 u' \varphi \, dx$ for test functions $\varphi$. Test functions are dense in $L^2(0, 1)$, so $u_\varepsilon' \rightharpoonup u'$.
:::

The number $A_h$ is the harmonic mean of $A$. The proof of @eq:ewk-average works for $A$ in place of $B$ too, so the coefficients $A(\frac x\varepsilon)$ converge weakly to the arithmetic mean, and the solutions do not see it.

::: example ex:ewk-means (Two means)
Let $A = 1$ on one half of each period and $A = 4$ on the other. Then $\frac{1}{A_h} = \frac12 (1 + \frac14) = \frac58$, so $A_h = 1.6$. This is the flux in @ex:ewk-wall. The arithmetic mean is $2.5$. For $f = 1$ the limit is $u = \frac{x(1 - x)}{3.2}$ with the largest value $0.078$. The arithmetic mean would give $0.05$ (@fig:ewk-homogenization). A block of such layers conducts with $1.6$ across the layers. Along the layers the function $u = x_2$ solves the equation, and its flux has the mean $2.5$. So a fine mixture of two materials with $A = k_i I$ behaves like a material in which $A$ is not a multiple of $I$.
:::

::: figure fig:ewk-homogenization {fig=n11-ewk-homogenization width=0.95}
Solutions of @eq:ewk-thin-layers for $f = 1$ and the layers of @ex:ewk-means, with $\varepsilon = \frac14, \frac18, \frac1{16}$, and their limit, in magenta. (a) The functions. The dashed curve belongs to the arithmetic mean. (b) The derivatives for $\varepsilon = \frac18$ and in the limit. Away from the middle they do not come close, but their averages do.
:::

::: check chk:ewk-energy
1. Let $A$ be symmetric, $g = 0$, $b = 0$ and $c \ge 0$, and let $u$ be the weak solution. Express $J(u)$ by $a(u, u)$. Which sign has it?
2. In @prop:ewk-stability let $A_k = A + \delta_k I$ with $\delta_k > 0$ and $\delta_k \to 0$. Estimate $\lVert \nabla(u_k - u) \rVert$ by $|\delta_k| \lVert \nabla u \rVert$.
3. Show that $A_h$ is at most the arithmetic mean. When are they equal?
:::
