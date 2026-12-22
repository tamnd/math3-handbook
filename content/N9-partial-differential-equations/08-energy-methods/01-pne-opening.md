---
title: One identity
---

## Multiply and integrate by parts

Let $w$ be of class $C^2$ on $\bar U \times [0, T]$. The product rule gives
$$ \operatorname{div}(w \nabla w) = w \, \Delta w + |\nabla w|^2 , \qquad \operatorname{div}(w_t \nabla w) = w_t \, \Delta w + \partial_t \, \tfrac12 |\nabla w|^2 . $$
We integrate over $U$. The derivative in $t$ goes in front of the integral, since the integrand and its derivative are continuous on a compact set (@thm:mct-parameter-derivative). The divergence theorem gives
$$ \int_U |\nabla w|^2 \, dx = -\int_U w \, \Delta w \, dx + \int_{\partial U} w \, \partial_\nu w \, dS , $$ {#eq:pne-by-u}
$$ \frac{d}{dt} \, \frac12 \int_U |\nabla w|^2 \, dx = -\int_U w_t \, \Delta w \, dx + \int_{\partial U} w_t \, \partial_\nu w \, dS . $$ {#eq:pne-by-ut}
The first line is one identity for each time, and it holds also for a function of $x$ only. Now we put in the equations. For a solution of the Laplace equation, of the heat equation $w_t = \Delta w$, and of the wave equation $w_{tt} = \Delta w$ we get in turn
$$ \int_U |\nabla w|^2 \, dx = \int_{\partial U} w \, \partial_\nu w \, dS , $$ {#eq:pne-laplace-energy}
$$ \frac{d}{dt} \, \frac12 \int_U w^2 \, dx = -\int_U |\nabla w|^2 \, dx + \int_{\partial U} w \, \partial_\nu w \, dS , $$ {#eq:pne-heat-energy}
$$ \frac{d}{dt} \, \frac12 \int_U \big( w_t^2 + |\nabla w|^2 \big) \, dx = \int_{\partial U} w_t \, \partial_\nu w \, dS . $$ {#eq:pne-wave-energy}
For the heat equation the left side is $\int_U w \, w_t \, dx = \int_U w \, \Delta w \, dx$. For the wave equation it is $\int_U w_t w_{tt} \, dx$ plus the left side of @eq:pne-by-ut, and the integrals of $w_t \, \Delta w$ cancel.

The integrals over $\partial U$ are $0$ if $w = 0$ on $\partial U$ for all $t$, and also if $\partial_\nu w = 0$ there. What remains has a sign.

::: definition def:pne-energy-method (Energy method)
The **energy method** multiplies a differential equation by the unknown function, by its derivative in $t$, or by another expression in it. Then it integrates by parts and draws its conclusions from the sign of the integrals that remain.
:::

For uniqueness take the difference $w$ of two solutions with the same data. The equations are linear, so $w$ solves the equation with the data $0$.

| Equation | Energy | With the value $0$ on $\partial U$ it | Consequence |
| --- | --- | --- | --- |
| $\Delta w = 0$ | $\int \lvert \nabla w \rvert^2$ | is $0$ | $w$ is constant on each component |
| $w_t = \Delta w$ | $\frac12 \int w^2$ | does not grow | $w = 0$ if $w = 0$ at $t = 0$ |
| $w_{tt} = \Delta w$ | $\frac12 \int (w_t^2 + \lvert \nabla w \rvert^2)$ | is constant | $w = 0$ if $w = w_t = 0$ at $t = 0$ |

The energy sees less than the maximum principle: it bounds an integral of $w$, not the values. But it needs no comparison function, it treats normal derivatives as easily as values, and it works for waves, which have no maximum principle.

::: example ex:pne-first (One shape, three energies)
Let $U = (0, 1)$. The function $e^{-\pi^2 t} \sin \pi x$ solves the heat equation, and $\frac12 \int_0^1 u^2 \, dx = \frac14 e^{-2\pi^2 t}$. The derivative of this number is $-\frac{\pi^2}{2} e^{-2\pi^2 t}$, and this is $-\int_0^1 u_x^2 \, dx$, as @eq:pne-heat-energy says. The function $\cos \pi t \, \sin \pi x$ solves the wave equation. Its energy is $\frac{\pi^2}{4} ( \sin^2 \pi t + \cos^2 \pi t ) = \frac{\pi^2}{4}$ at each time.
:::

::: pitfall pit:pne-boundary (The boundary can feed the energy)
The function $u = x^2 + 2t$ solves the heat equation on $(0, 1)$, and $\int_0^1 u^2 \, dx$ grows. No sign is wrong here. The boundary integral at $x = 1$ is $u \, u_x = 2(1 + 2t)$, and this heat enters through the end. Before you say that an energy falls, look at the boundary terms.
:::

::: check chk:pne-opening
1. Which boundary conditions other than $w = 0$ and $\partial_\nu w = 0$ make the boundary integral in @eq:pne-heat-energy at most $0$?
2. Let $w_t = \Delta w - w$ on $U$ with $w = 0$ on $\partial U$. What is the derivative of $\frac12 \int_U w^2 \, dx$?
3. Compute both sides of @eq:pne-laplace-energy for $w = xy$ on the unit disc.
:::
