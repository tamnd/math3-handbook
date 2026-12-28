---
title: Principal values
---

Let $\varphi$ be a function on $\Gamma$ and $t \in \Gamma$. The function $\frac{\varphi(\tau)}{\tau - t}$ is in general not integrable near $\tau = t$. As on the segment, we leave out a small piece around $t$ and let it shrink. The piece consists of the points whose distance from $t$ is at most $\varepsilon$ (@fig:plem-principal).

::: definition def:plem-singular-operator (Principal value and singular Cauchy operator) {lean="none: Mathlib has no principal value integrals over curves"}
Let $\psi$ be a function on $\Gamma \setminus \{t\}$ that is integrable over $|\tau - t| > \varepsilon$ for each $\varepsilon > 0$. Its principal value is
$$ \operatorname{PV} \int_\Gamma \psi(\tau) \, d\tau = \lim_{\varepsilon \to 0} \int_{|\tau - t| > \varepsilon} \psi(\tau) \, d\tau , $$ {#eq:plem-principal}
if the limit exists. For $\varphi \in C^\alpha(\Gamma)$ the **singular Cauchy operator** $S$ is
$$ (S\varphi)(t) = \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{\varphi(\tau)}{\tau - t} \, d\tau , \qquad t \in \Gamma . $$ {#eq:plem-singular}
:::

If the integrand has singularities at two points, for example at $t$ and at $\tau_1$, then we leave out a small piece around each of them.

::: figure fig:plem-principal {fig=n24-plem-principal width=0.72}
For the principal value we leave out the part of $\Gamma$ inside a circle around $t$. The left end and the right end of the gap have the same distance $\varepsilon$ from $t$.
:::

The factor $\frac{1}{\pi i}$ makes the formulas simple: we shall find $S1 = 1$ and $S^2 = I$. The first of these is a statement on the curve. The integral of $\frac{d\tau}{\tau - z}$ over $\Gamma$ is $2\pi i$ for $z$ inside and 0 for $z$ outside. For $z = t$ on the curve the principal value is the mean, $\pi i$. The next proposition also contains the fact that the [[index-of-curve|index]] of $\Gamma$ about an inside point is 1, which N5 did not prove.

::: proposition prop:plem-principal-value (Existence of the principal value) {lean="none: Mathlib has no principal value integrals and no Jordan curve theorem"}
1. The index is $n(\Gamma, z) = 1$ for $z \in D$ and $n(\Gamma, z) = 0$ for $z$ in the outside.
2. $S1 = 1$. More generally, let $a, b \to 0$ be positive numbers such that $\frac ab \to \kappa > 0$. If we leave out the parameters between $s - a$ and $s + b$ in place of the points with $|\tau - t| \le \varepsilon$, where $t = \gamma(s)$, then
$$ \int \frac{d\tau}{\tau - t} \to \pi i + \log \kappa . $$ {#eq:plem-unequal}
3. Let $\varphi \in C^\alpha(\Gamma)$ with $0 < \alpha \le 1$. Then $(S\varphi)(t)$ exists for each $t \in \Gamma$, and
$$ (S\varphi)(t) = \varphi(t) + \frac{1}{\pi i} \int_\Gamma \frac{\varphi(\tau) - \varphi(t)}{\tau - t} \, d\tau , $$ {#eq:plem-subtracted}
where the integral converges absolutely. With the gap of part 2, the limit of the integral of $\frac{\varphi(\tau)}{\tau - t}$ is $\pi i \, (S\varphi)(t) + \varphi(t) \log \kappa$.
4. The integrals $\int_{|\tau - t| > \varepsilon} \frac{d\tau}{\tau - t}$ are bounded by one number for all $\varepsilon > 0$ and $t \in \Gamma$.
:::

::: proof
*Part 1.* Put $b_\rho(u) = \frac{\gamma'(s + u)}{\gamma(s + u) - z_\rho(s)} - \frac{1}{u - i\rho}$. By @lem:plem-comparison $|b_\rho(u)| \le M$. For $0 < |\rho| \le \rho_0$ the index about $z_\rho(s)$ is
$$ \begin{aligned} & n(\Gamma, z_\rho(s)) = \frac{1}{2\pi i} \int_{-\pi}^\pi \frac{du}{u - i\rho} + \frac{1}{2\pi i} \int_{-\pi}^\pi b_\rho(u) \, du , \\ & \int_{-\pi}^\pi \frac{du}{u - i\rho} = \int_{-\pi}^\pi \frac{u + i\rho}{u^2 + \rho^2} \, du = 2i \arctan \frac{\pi}{\rho} . \end{aligned} $$ {#eq:plem-index-line}
The first term tends to $\frac12$ for $\rho \to 0+$ and to $-\frac12$ for $\rho \to 0-$. For $u \ne 0$ we have $b_\rho(u) \to b_0(u)$, so by @thm:mct-dominated the second term tends in both cases to the same number $\beta = \frac{1}{2\pi i} \int_{-\pi}^\pi b_0(u) \, du$. By @thm:cint-index-integer the index is constant on $D$, and it is 0 on the outside. For $\rho < 0$ the points are in the outside, so $-\frac12 + \beta = 0$. Hence $\beta = \frac12$, and for $\rho > 0$ we get the index $\frac12 + \beta = 1$ on $D$.

*Part 2.* Without the parameters between $s - a$ and $s + b$ the integral is
$$ \int_{-\pi}^{-a} \frac{du}{u} + \int_b^\pi \frac{du}{u} + \int_{-\pi}^{-a} b_0(u) \, du + \int_b^\pi b_0(u) \, du = \log \frac ab + \pi i + O(a + b) , $$ {#eq:plem-gap}
since $\int_{-\pi}^\pi b_0 \, du = 2\pi i \beta = \pi i$. This proves @eq:plem-unequal. It remains to show that the gap $|\tau - t| \le \varepsilon$ belongs to parameters with $\frac ab \to 1$. By @eq:plem-taylor with $\rho = 0$ we have $|\gamma(s + u) - \gamma(s)| = |\gamma'(s)| \, |u| \, (1 + O(u))$. The derivative of $|\gamma(s + u) - \gamma(s)|^2$ with respect to $u$ is $2u |\gamma'(s)|^2 + O(u^2)$, so it has the sign of $u$ for $0 < |u| \le u_1$, with one $u_1$ for all $s$. For $|u| \ge u_1$ the distance is at least $cu_1$. So for $\varepsilon < cu_1$ the gap is an interval from $s - a$ to $s + b$ with $|\gamma'(s)| \, a \, (1 + O(a)) = \varepsilon = |\gamma'(s)| \, b \, (1 + O(b))$. Hence $\log \frac ab = O(\varepsilon)$, and the limit is $\pi i$.

*Part 4.* All bounds in part 2 hold with the same constants for all $s$. So the integral is bounded for $\varepsilon < \varepsilon_1$, with a number $\varepsilon_1$ that does not depend on $t$. For $\varepsilon \ge \varepsilon_1$ its modulus is at most the length of $\Gamma$, divided by $\varepsilon_1$.

*Part 3.* For each gap
$$ \int \frac{\varphi(\tau)}{\tau - t} \, d\tau = \varphi(t) \int \frac{d\tau}{\tau - t} + \int \frac{\varphi(\tau) - \varphi(t)}{\tau - t} \, d\tau . $$ {#eq:plem-split-value}
The last integrand has a modulus of at most $\lVert \varphi \rVert_\alpha |\tau - t|^{\alpha - 1}$, so the last integral converges absolutely on all of $\Gamma$. Use part 2 for the first integral.
:::

Formula @eq:plem-subtracted shows how to work with $S$: take the value $\varphi(t)$ out of the density. What remains is an ordinary integral.

::: example ex:plem-unequal-ellipse (Equal and unequal gaps)
Let $\Gamma$ be the ellipse $\gamma(s) = 2 \cos s + i \sin s$ and $s = 1$. A program computes $\int \frac{d\tau}{\tau - t}$ without the parameters from $s - a$ to $s + b$.

| $a$ | $b = a$ | $b = 2a$ |
| --- | --- | --- |
| 0.1 | $-0.04366 + 3.07751 i$ | $-0.75445 + 3.04740 i$ |
| 0.01 | $-0.00437 + 3.13519 i$ | $-0.69965 + 3.13201 i$ |
| 0.001 | $-0.00044 + 3.14095 i$ | $-0.69380 + 3.14063 i$ |

The limits are $\pi i$ and $\pi i - \log 2$, where $\log 2 = 0.69315$.
:::

::: example ex:plem-pole (The density with a pole off the curve)
Let $a \notin \Gamma$ and $\varphi(\tau) = \frac{1}{\tau - a}$. For $\tau \ne t$ we have
$$ \frac{1}{(\tau - a)(\tau - t)} = \frac{1}{t - a} \left( \frac{1}{\tau - t} - \frac{1}{\tau - a} \right) . $$
Take the principal value and divide by $\pi i$. The first term gives $\frac{1}{t - a} \, S1 = \frac{1}{t - a}$, and the second one, with its minus sign, gives $-\frac{2 n(\Gamma, a)}{t - a}$. So
$$ S\varphi = -\varphi \quad \text{if } a \in D , \qquad S\varphi = \varphi \quad \text{if } a \text{ is in the outside} . $$ {#eq:plem-pole}
So $S$ multiplies such a function by 1 or by $-1$. @sec:plem-involution shows which functions have this property.
:::

::: pitfall pit:plem-corner (The angle at the point)
In $S1 = 1$ the tangent matters. If $\Gamma$ has a corner at $t$ with the inner angle $\vartheta$, then the small arc inside $D$ around $t$ has the angle $\vartheta$ and not $\pi$, and the principal value of $\int \frac{d\tau}{\tau - t}$ is $i\vartheta$. Then @eq:plem-subtracted must be changed at $t$. In this chapter there are no corners.
:::

::: check chk:plem-principal-value
1. Let $\Gamma$ be the unit circle and $\varphi(\tau) = \tau$. Compute $S\varphi$ from @eq:plem-subtracted.
2. What is $\operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t}$ if we run through $\Gamma$ in the negative direction?
3. In @eq:plem-unequal let $\kappa = 1$, but let $a - b$ be of the size of $a^2$. Does the limit change?
:::
