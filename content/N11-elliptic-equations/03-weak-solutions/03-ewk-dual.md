---
title: Data in the dual space
---

## Which right sides are allowed

In @def:ewk-weak-solution the right side is a bounded linear functional $\ell$ on $H_0^1(U)$. This is the largest class that makes sense: if $u \in H^1(U)$, then $v \mapsto a(u, v)$ is such a functional by @eq:ewk-bounded. So $L$ maps $H^1(U)$ into the dual space of $H_0^1(U)$.

::: definition def:ewk-dual (The dual space of $H_0^1$)
The **negative Sobolev space** $H^{-1}(U)$ is the dual space of $H_0^1(U)$, with the norm
$$ \lVert \ell \rVert_{H^{-1}(U)} = \sup \big\{ \ell(v) : v \in H_0^1(U), \ \lVert v \rVert_{H^1(U)} \le 1 \big\} . $$
:::

What do its elements look like?

::: proposition prop:ewk-dual (The elements of $H^{-1}$)
1. Let $f_0 \in L^2(U)$ and $F \in L^2(U; \mathbb{R}^n)$. Then
$$ \ell(v) = \int_U (f_0 v + F \cdot \nabla v) \, dx $$ {#eq:ewk-dual}
is in $H^{-1}(U)$, with $\lVert \ell \rVert_{H^{-1}(U)}^2 \le \lVert f_0 \rVert^2 + \lVert F \rVert^2$. We write $\ell = f_0 - \operatorname{div} F$.
2. Each $\ell \in H^{-1}(U)$ has this form for some $f_0$ and $F$ with equality of the norms.
3. If $U$ is bounded, each $\ell \in H^{-1}(U)$ has this form with $f_0 = 0$.
:::

::: proof
*Part 1* is the Cauchy-Schwarz inequality in $L^2(U; \mathbb{R}^{n+1})$.

*Part 2.* By the Riesz-Fréchet theorem (@thm:hilb-riesz-frechet) in the Hilbert space $H_0^1(U)$ there is a $w \in H_0^1(U)$ with $\ell(v) = \int_U (w v + \nabla w \cdot \nabla v) \, dx$ and $\lVert w \rVert_{H^1(U)} = \lVert \ell \rVert_{H^{-1}(U)}$. Take $f_0 = w$ and $F = \nabla w$.

*Part 3.* This is the same proof with another inner product. @exr:ewk-dual asks for it.
:::

The name $f_0 - \operatorname{div} F$ agrees with the rule for smooth $F$: then $\int_U F \cdot \nabla v \, dx = -\int_U (\operatorname{div} F) \, v \, dx$ for test functions $v$. The pair $(f_0, F)$ is not unique. For example, if $U$ is bounded, $F$ can be changed by any constant vector.

::: example ex:ewk-surface-charge (A charge on a surface)
Let $U_1$ be a Lipschitz domain with $U_1 \Subset U$, $\Gamma = \partial U_1$ and $\sigma \in L^2(\Gamma)$. The functional
$$ \ell(v) = \int_\Gamma \sigma \, v \, dS $$ {#eq:ewk-charge}
is in $H^{-1}(U)$, because $|\ell(v)| \le \lVert \sigma \rVert_{L^2(\Gamma)} \lVert Tv \rVert_{L^2(\Gamma)} \le C \lVert v \rVert_{H^1(U)}$ by @thm:esb-trace. But no $f \in L^2(U)$ gives $\ell$, unless $\sigma = 0$: test functions outside $\Gamma$ show that $f = 0$ almost everywhere. If $u$ is smooth on both sides of $\Gamma$ and solves $-\Delta u = \ell$, then @eq:ewk-jump gives
$$ \nabla u_1 \cdot \nu - \nabla u_2 \cdot \nu = \sigma \qquad \text{on } \Gamma . $$ {#eq:ewk-charge-jump}
So a surface charge makes a corner in the potential. For the unit sphere in the ball $B_2 \subset \mathbb{R}^3$ with $\sigma = 1$ the solution with $u = 0$ on $\partial B_2$ is $u = \frac12$ inside the sphere and $u = \frac{1}{|x|} - \frac12$ outside. The slope jumps from $0$ to $-1$ (@fig:ewk-dual).
:::

::: figure fig:ewk-dual {fig=n11-ewk-dual width=0.95}
(a) The unit sphere with the charge density $\sigma = 1$ inside the grounded sphere of radius $2$, in section. The arrows show $-\nabla u$, which is $0$ inside. (b) The potential $u$ along a radius, with its corner at $r = 1$. (c) The slope $u_r$, which jumps by $-\sigma$.
:::

A charge at one point is too much for $n \ge 2$. By @exr:esb-point-capacity there are test functions $v_j$ with $v_j(0) = 1$ and $\lVert v_j \rVert_{H^1} \to 0$, so $v \mapsto v(0)$ is not bounded. For $n = 1$ it is bounded (@exr:esb-product).

## Do not identify too much

A Hilbert space can be identified with its dual space, by the Riesz-Fréchet theorem. Here we have two Hilbert spaces, and we can do this for only one of them.

We always identify $L^2(U)$ with its dual space: $f$ is the functional $v \mapsto \int_U fv \, dx$. With this choice
$$ H_0^1(U) \subset L^2(U) \subset H^{-1}(U) . $$ {#eq:ewk-triple}
The second inclusion is injective, since test functions are dense in $L^2(U)$. If we also identified $w \in H_0^1(U)$ with the functional $v \mapsto \int_U (wv + \nabla w \cdot \nabla v) \, dx$, then $w$ would stand for two functionals at once: for itself and for $w - \Delta w$.

::: pitfall pit:ewk-identify (Riesz is an operator here)
The Riesz isomorphism from $H_0^1(U)$ to $H^{-1}(U)$ is not a harmless change of names. It is the differential operator $w \mapsto w - \Delta w$, and its inverse solves a boundary value problem.
:::

::: check chk:ewk-dual
1. Let $U = (-1, 1)$ and $\ell(v) = v(0)$. Find $F$ with $\ell(v) = \int_{-1}^1 F v' \, dx$, and solve $-u'' = \ell$ with $u(\pm 1) = 0$.
2. For which numbers $a$ is the function $|x|^{-a}$ in $H^{-1}(B_1)$ for $n = 1$, if $\ell(v) = \int |x|^{-a} v \, dx$ has to converge for all $v \in H_0^1(-1, 1)$?
3. Let $u \in H_0^1(U)$ with $U$ bounded. Show that $\lVert \nabla u \rVert^2 \le \lVert \Delta u \rVert_{H^{-1}(U)} \lVert u \rVert_{H^1(U)}$.
:::
