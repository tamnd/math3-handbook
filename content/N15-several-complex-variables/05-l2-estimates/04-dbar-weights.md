---
title: Forms with weights
---

Now we choose the Hilbert spaces and the operators for an open set $\Omega \subseteq \mathbb{C}^n$. We use three weights, one for each space. This freedom makes the proof work on a domain with a boundary.

## The spaces and the operators

A $(0, q)$-form on $\Omega$ is a sum $f = \sum_{\lvert J \rvert = q}' f_J \, d\bar z_J$. The prime means that $J = (j_1, \ldots, j_q)$ runs through the increasing multi-indices only. At each point let
$$ \lvert f \rvert^2 = {\sum_{\lvert J \rvert = q}}' \lvert f_J \rvert^2 , \qquad \text{in particular} \quad \lvert f \rvert^2 = \sum_{j=1}^n \lvert f_j \rvert^2 \ \text{ for } f = \sum_{j=1}^n f_j \, d\bar z_j . $$ {#eq:dbar-pointwise}

If the coefficients are integrable on compact sets, they are distributions. Then $\bar\partial f$ is the $(0, q + 1)$-form of distributions that we get from the usual formula, with derivatives of distributions. So for a function $u$ the equation $\bar\partial u = f$ means that for all $j$
$$ - \int_\Omega u \, \bar\partial_j \beta \, d\lambda = \int_\Omega f_j \, \beta \, d\lambda \qquad \text{for all } \beta \in C^\infty_c(\Omega) . $$ {#eq:dbar-weak}
For a $(0, 1)$-form $f$ the coefficient of $d\bar z_j \wedge d\bar z_k$ in $\bar\partial f$, with $j < k$, is $\bar\partial_j f_k - \bar\partial_k f_j$. Derivatives of distributions commute, so $\bar\partial \bar\partial = 0$ as in @prop:hsev-dbar.

::: definition def:dbar-weighted (Weighted spaces and the operators T and S) {lean="none: Mathlib has no differential forms with coefficients in weighted spaces"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, and let $\varphi \colon \Omega \to [-\infty, \infty)$ be a measurable function that is finite almost everywhere and bounded above on each compact subset of $\Omega$. The **weighted $L^2$ space of forms** $L^2_{(0,q)}(\Omega, \varphi)$ consists of the $(0, q)$-forms $f$ with measurable coefficients and
$$ \lVert f \rVert_\varphi^2 = \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty . $$
Its inner product is $(g, f)_\varphi = \int_\Omega \sum_J' \bar g_J f_J \, e^{-\varphi} \, d\lambda$. For $q = 0$ we write $L^2(\Omega, \varphi)$.

Let $\varphi_1, \varphi_2, \varphi_3 \in C^\infty(\Omega)$ be real and $q \ge 1$. The operators
$$ L^2_{(0,q-1)}(\Omega, \varphi_1) \xrightarrow{\ T \ } L^2_{(0,q)}(\Omega, \varphi_2) \xrightarrow{\ S \ } L^2_{(0,q+1)}(\Omega, \varphi_3) $$ {#eq:dbar-complex}
are both $\bar\partial$ in the sense of distributions. Here $\operatorname{dom} T$ is the set of all $u$ in the first space for which $\bar\partial u$ lies in the second space, and $\operatorname{dom} S$ is defined in the same way.
:::

The space is a finite sum of $L^2$ spaces for the measure $e^{-\varphi} \lambda$. So it is a Hilbert space by @thm:lsp-riesz-fischer. On a compact set $e^{-\varphi}$ is at least a positive constant. So each $f \in L^2_{(0,q)}(\Omega, \varphi)$ has coefficients in $L^2_{\mathrm{loc}}(\Omega)$, that is, in $L^2(K)$ for each compact $K \subset \Omega$.

::: proposition prop:dbar-closed (T and S are closed) {lean="none: not in Mathlib"}
The operators $T$ and $S$ are closed and densely defined, and $\operatorname{ran} T \subseteq \ker S$.
:::

::: proof
Let $u_k \to u$ and $T u_k \to g$ in the weighted spaces. Then the coefficients converge in $L^2(K)$ for each compact $K$, and we can pass to the limit in @eq:dbar-weak with $u_k$ and $T u_k$, or in the same equation for the coefficients of a form. So $\bar\partial u = g$, and $T$ is closed. The proof for $S$ is the same.

Each form with coefficients in $C^\infty_c(\Omega)$ is in the domain. These forms are dense: if $g$ is orthogonal to all of them in $L^2_{(0,q-1)}(\Omega, \varphi_1)$, then $\int \bar g_J \beta \, e^{-\varphi_1} d\lambda = 0$ for all $\beta \in C^\infty_c(\Omega)$, and $g_J = 0$ almost everywhere by @prop:lcvx-function-determined. The last claim is $\bar\partial \bar\partial = 0$.
:::

::: definition def:dbar-minimal (Minimal solution) {lean="none: not in Mathlib"}
Let $f$ be a $(0, q)$-form with coefficients in $L^2_{\mathrm{loc}}(\Omega)$, and suppose that $\bar\partial u = f$ has a solution in $L^2_{(0,q-1)}(\Omega, \varphi)$. The **minimal solution of the $\bar\partial$-equation** for the weight $\varphi$ is the solution $u$ in this space that is orthogonal to all $h \in L^2_{(0,q-1)}(\Omega, \varphi)$ with $\bar\partial h = 0$.
:::

It exists, and it is unique. The forms $h$ with $\bar\partial h = 0$ are a closed subspace $Z$, by the argument of the last proof. If $v$ is any solution and $P$ the projection onto $Z$, then $u = v - P v$ is a solution orthogonal to $Z$. All solutions are $u + h$ with $h \in Z$, and $\lVert u + h \rVert^2 = \lVert u \rVert^2 + \lVert h \rVert^2$. So $u$ is the only solution orthogonal to $Z$, and it is the one of least norm. This norm is the distance from $v$ to $Z$. For $q = 1$ the space $Z$ consists of the holomorphic functions in $L^2(\Omega, \varphi)$, by @lem:dbar-weyl. On $\mathbb{C}$ with $\varphi = \lvert z \rvert^2$ the function $\bar z$ is the minimal solution for $f = d\bar z$.

## The adjoint of T

::: proposition prop:dbar-adjoint-formula (The formula for the adjoint) {lean="none: not in Mathlib"}
Let $q = 1$ and $f \in L^2_{(0,1)}(\Omega, \varphi_2)$.

1. If $f \in \operatorname{dom} T^*$, then in the sense of distributions
$$ T^* f = - e^{\varphi_1} \sum_{j=1}^n \partial_j \big( e^{-\varphi_2} f_j \big) . $$ {#eq:dbar-adjoint-formula}
2. If the $f_j$ are of class $C^1$ with compact support in $\Omega$, then $f \in \operatorname{dom} T^*$.
3. If $f \in \operatorname{dom} T^*$ and $\eta \in C^\infty_c(\Omega)$ is real, then $\eta f \in \operatorname{dom} T^*$ and
$$ T^*(\eta f) = \eta \, T^* f - e^{\varphi_1 - \varphi_2} \sum_{j=1}^n (\partial_j \eta) \, f_j . $$ {#eq:dbar-adjoint-cutoff}
:::

::: proof
Part 1. Let $\beta \in C^\infty_c(\Omega)$ and $u = \bar\beta$. The conjugate of $(T^* f, u)_{\varphi_1} = (f, T u)_{\varphi_2}$ is
$$ \int_\Omega (T^* f) \, \beta \, e^{-\varphi_1} \, d\lambda = \sum_{j=1}^n \int_\Omega f_j \, (\partial_j \beta) \, e^{-\varphi_2} \, d\lambda , $$
because $\bar\partial_j \bar\beta$ is the conjugate of $\partial_j \beta$. The right side is the value of the distribution $- \sum \partial_j(e^{-\varphi_2} f_j)$ at $\beta$. This is the claim.

Part 2. Let $u \in \operatorname{dom} T$. The functions $\beta_j = \bar f_j \, e^{-\varphi_2}$ are of class $C^1$ with compact support. Mollified functions $\beta_j * \kappa_\varepsilon$ converge to $\beta_j$ uniformly with their first derivatives (@thm:lcvx-mollifier-density). So @eq:dbar-weak holds for $\beta_j$, and
$$ (f, T u)_{\varphi_2} = \sum_{j=1}^n \int_\Omega \beta_j \, \bar\partial_j u \, d\lambda = - \int_\Omega u \sum_{j=1}^n \bar\partial_j \beta_j \, d\lambda . $$
The sum in the last integral is bounded with compact support, so the integral is at most $C \, \lVert u \rVert_{\varphi_1}$.

Part 3. Let $u \in \operatorname{dom} T$. Then $\eta u \in \operatorname{dom} T$, since $\bar\partial(\eta u) = \eta \, \bar\partial u + u \, \bar\partial \eta$ and $\eta$ has compact support. So
$$ (\eta f, T u)_{\varphi_2} = (f, T(\eta u))_{\varphi_2} - (f, u \, \bar\partial \eta)_{\varphi_2} = (\eta \, T^* f, u)_{\varphi_1} - \int_\Omega \sum_{j=1}^n \bar f_j \, (\bar\partial_j \eta) \, u \, e^{-\varphi_2} \, d\lambda . $$
The function $\bar\partial_j \eta$ is the conjugate of $\partial_j \eta$. So the last integral is the product of $e^{\varphi_1 - \varphi_2} \sum (\partial_j \eta) f_j$ and $u$ in $L^2(\Omega, \varphi_1)$. This function has a finite norm, since $\eta$ has compact support.
:::

The formula is a necessary condition, and it is not sufficient. A form for which the right side of @eq:dbar-adjoint-formula is in $L^2(\Omega, \varphi_1)$ need not be in $\operatorname{dom} T^*$.

::: example ex:dbar-boundary-condition (A boundary condition)
Let $\Omega = \Delta$ in $\mathbb{C}$, let all weights be 0, and let $f = d\bar z$. The formula gives $- \partial 1 = 0$. If $f$ were in $\operatorname{dom} T^*$, then $(f, T u) = (0, u) = 0$ for all $u \in \operatorname{dom} T$. But for $u = \bar z$ we have $(f, T u) = \int_\Delta 1 \, d\lambda = \pi$. So $f \notin \operatorname{dom} T^*$.
:::

So $\operatorname{dom} T^*$ contains a condition at the boundary of $\Omega$, which the formula does not show. We choose weights for which these difficulties disappear.

::: check chk:dbar-weights
1. Let $n = 2$ and $f = \bar z_2 \, d\bar z_1$. Compute $\lvert f \rvert^2$, $\bar\partial f$ and $\lvert \bar\partial f \rvert^2$.
2. Let $\varphi_1 = \varphi_2 = \lvert z \rvert^2$. Write the right side of @eq:dbar-adjoint-formula for a form $f$ with coefficients in $C^1$.
3. In @ex:dbar-boundary-condition take $f = (1 - \lvert z \rvert^2) \, d\bar z$. What does the formula give, and what is $(f, T \bar z)$?
:::
