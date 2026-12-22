---
title: A clamped plate
---

## An equation of the fourth order

The method does not depend on the order of the equation. A thin horizontal plate over a domain $U \subset \mathbb{R}^2$ bends under a load $f$. For small deflections $u$ the bending energy is, up to a factor, $\frac12 \int_U |\Delta u|^2 \, dx - \int_U fu \, dx$. The equation for its minimum is the **biharmonic equation**
$$ \Delta^2 u = \Delta(\Delta u) = f . $$ {#eq:ewk-biharmonic}
If the edge is clamped, then $u = 0$ and $\frac{\partial u}{\partial \nu} = 0$ on $\partial U$. The space for these conditions is $H_0^2(U)$, the closure of $C_c^\infty(U)$ in $H^2(U)$.

The form is $\int_U \Delta u \, \Delta v \, dx$. Is it coercive? The Laplacian is only one combination of the second derivatives. But for functions that vanish at the edge it controls them all. Let $|D^2 u|^2 = \sum_{i,j} |\partial_{ij} u|^2$.

::: lemma lem:ewk-hessian (Second derivatives and the Laplacian)
For $u \in H_0^2(U)$, with any open $U \subseteq \mathbb{R}^n$, we have $\int_U |D^2 u|^2 \, dx = \int_U |\Delta u|^2 \, dx$.
:::

::: proof
For $u \in C_c^\infty(U)$ integrate by parts twice:
$$ \int_U \partial_{ij} u \, \partial_{ij} u \, dx = -\int_U \partial_i u \, \partial_{ijj} u \, dx = \int_U \partial_{ii} u \, \partial_{jj} u \, dx . $$
Sum over $i$ and $j$. Both sides are continuous in $H^2(U)$, so the equality holds for all $u \in H_0^2(U)$.
:::

::: proposition prop:ewk-plate (Clamped plate)
Let $U \subset \mathbb{R}^n$ be bounded and open. For each $f \in L^2(U)$ there is exactly one $u \in H_0^2(U)$ with
$$ \int_U \Delta u \, \Delta v \, dx = \int_U f v \, dx \qquad \text{for all } v \in H_0^2(U) . $$ {#eq:ewk-plate}
We have $\lVert u \rVert_{H^2(U)} \le C \lVert f \rVert$, where $C$ depends only on $d$. The function $u$ is the only minimum of $\frac12 \int_U |\Delta v|^2 \, dx - \int_U f v \, dx$ on $H_0^2(U)$.
:::

::: proof
Let $u \in H_0^2(U)$. Then $u$ and all $\partial_i u$ are in $H_0^1(U)$. By @prop:psv-poincare $\lVert \partial_i u \rVert \le \frac d\pi \lVert \nabla \partial_i u \rVert$, so $\lVert \nabla u \rVert \le \frac d\pi \lVert D^2 u \rVert$ and $\lVert u \rVert \le \frac{d^2}{\pi^2} \lVert D^2 u \rVert$. With @lem:ewk-hessian
$$ \lVert u \rVert_{H^2(U)}^2 \le \Big( 1 + \frac{d^2}{\pi^2} + \frac{d^4}{\pi^4} \Big) \int_U |\Delta u|^2 \, dx . $$
So the form is coercive on $H_0^2(U)$. The Lax-Milgram theorem gives $u$ and the estimate. The form is symmetric, so the claim on the minimum follows as in @prop:ewk-minimum.
:::

If $U$ is a Lipschitz domain, then $u$ and its first derivatives have the trace $0$. So both boundary conditions hold in the sense of traces.

::: example ex:ewk-beam (A beam)
In dimension $1$ the equation is $u'''' = f$, the equation of a beam. For $f = 1$ on $(0, 1)$ and clamped ends $u = \frac{x^2 (1 - x)^2}{24}$. The largest deflection is $u(\frac12) = \frac{1}{384}$.

If the beam only lies on supports at its ends, the space is $H^2(0, 1) \cap H_0^1(0, 1)$. Then $\int_0^1 u'' v'' \, dx = \int_0^1 v \, dx$ for all $v$ in this space gives a natural boundary condition: $u'' = 0$ at both ends, because $v'$ is free there. The solution is $u = \frac{x - 2x^3 + x^4}{24}$ with $u(\frac12) = \frac{5}{384}$. The clamp makes the beam five times as stiff (@fig:ewk-plate).
:::

::: figure fig:ewk-plate {fig=n11-ewk-plate width=0.95}
A strip of a plate under the load $f = 1$, in section. The deflection points down and is not to scale. (a) Clamped at both ends: $u(\frac12) = \frac{1}{384}$. The dots mark the points where $u'' = 0$. (b) Supported at both ends: $u(\frac12) = \frac{5}{384}$, and $u'' = 0$ at the ends.
:::

For a plate that is supported or free at its edge the choice of the energy matters. The integrals of $|\Delta u|^2$ and of $|D^2 u|^2$ are different on $H^2(U) \cap H_0^1(U)$ in general, and the two energies have different natural conditions. A constant of the material, Poisson's ratio, decides between them (@exr:ewk-poisson-ratio).

::: check chk:ewk-plate
1. Compute $\int |D^2 u|^2$ and $\int |\Delta u|^2$ over the unit disc for $u = x^2 - y^2$. Why is this no contradiction to @lem:ewk-hessian?
2. Where are the points with $u'' = 0$ on the clamped beam of @ex:ewk-beam?
3. For $n = 2$ and a clamped plate, is the functional $\ell(v) = v(x_0)$ allowed on the right side? Use an embedding of Chapter 2.
:::
