---
title: The basic identity
---

In one variable everything came from @lem:dbar-identity-one. For $(0, 1)$-forms in $n$ variables the identity has one more term, the norm of $\bar\partial f$.

Let $\Omega \subseteq \mathbb{C}^n$ be open and $\varphi \in C^\infty(\Omega)$ real. We write $\varphi_{j \bar k} = \partial_j \bar\partial_k \varphi$ and, for a function $v$,
$$ \delta_j v = e^{\varphi} \, \partial_j (e^{-\varphi} v) = \partial_j v - (\partial_j \varphi) \, v . $$ {#eq:dbar-delta}
The integral of $\bar\partial_j (\bar v w e^{-\varphi})$ or $\partial_j (\bar v w e^{-\varphi})$ is 0 if $v, w \in C^1(\Omega)$ and one of them has compact support. By the product rule
$$ (v, \bar\partial_j w)_\varphi = - (\delta_j v, w)_\varphi , \qquad (v, \delta_j w)_\varphi = - (\bar\partial_j v, w)_\varphi , $$ {#eq:dbar-parts}
and for functions of class $C^2$, since $\delta_j = \partial_j - \partial_j \varphi$,
$$ \delta_j \bar\partial_k - \bar\partial_k \delta_j = \varphi_{j \bar k} . $$ {#eq:dbar-commutator-n}

## The identity

::: proposition prop:dbar-identity (The basic identity) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, $\varphi \in C^\infty(\Omega)$ real, and let $f = \sum f_j \, d\bar z_j$ have coefficients in $C^2(\Omega)$ with compact support. With $\delta_j$ of @eq:dbar-delta
$$ \int_\Omega \Big\lvert \sum_{j=1}^n \delta_j f_j \Big\rvert^2 e^{-\varphi} \, d\lambda + \int_\Omega \lvert \bar\partial f \rvert^2 e^{-\varphi} \, d\lambda = \sum_{j,k=1}^n \int_\Omega \lvert \bar\partial_k f_j \rvert^2 e^{-\varphi} \, d\lambda + \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_j \bar f_k \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-identity}
:::

This is the **basic identity for the $\bar\partial$-complex**. Here $\lvert \bar\partial f \rvert^2$ is the sum over $j < k$, as in @eq:dbar-pointwise. The last integrand is the Levi form $L_\varphi(z; f(z))$ with the weight. @fig:dbar-identity shows the four terms.

::: figure fig:dbar-identity {fig=n15-dbar-identity width=0.9}
The four terms of the basic identity as two bars of the same length. If $\bar\partial f = 0$, the first part of the upper bar is at least the part with the Levi form.
:::

::: proof
*The first term.* By @eq:dbar-parts, first the left formula, then @eq:dbar-commutator-n and the right formula,
$$ (\delta_k f_k, \delta_j f_j)_\varphi = - (f_k, \bar\partial_k \delta_j f_j)_\varphi = - (f_k, \delta_j \bar\partial_k f_j)_\varphi + (f_k, \varphi_{j \bar k} \, f_j)_\varphi = (\bar\partial_j f_k, \bar\partial_k f_j)_\varphi + (f_k, \varphi_{j \bar k} \, f_j)_\varphi . $$
We sum over $j$ and $k$:
$$ \Big\lVert \sum_{j=1}^n \delta_j f_j \Big\rVert_\varphi^2 = \sum_{j,k=1}^n (\bar\partial_j f_k, \bar\partial_k f_j)_\varphi + \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_j \bar f_k \, e^{-\varphi} \, d\lambda . $$ {#eq:dbar-first-term}

*The second term.* The square $\lvert \bar\partial_j f_k - \bar\partial_k f_j \rvert^2$ does not change if we exchange $j$ and $k$, and it is 0 for $j = k$. So the sum over $j < k$ is half of the sum over all pairs:
$$ \lvert \bar\partial f \rvert^2 = \frac12 \sum_{j,k=1}^n \lvert \bar\partial_j f_k - \bar\partial_k f_j \rvert^2 = \sum_{j,k=1}^n \lvert \bar\partial_k f_j \rvert^2 - \sum_{j,k=1}^n \overline{\bar\partial_j f_k} \; \bar\partial_k f_j . $$ {#eq:dbar-half-sum}
In the last step, both squares $\lvert \bar\partial_j f_k \rvert^2$ and $\lvert \bar\partial_k f_j \rvert^2$ give the same sum. The two mixed terms also give the same sum, by the exchange of $j$ and $k$. We integrate @eq:dbar-half-sum with the weight and add it to @eq:dbar-first-term. The mixed sums cancel.
:::

::: example ex:dbar-identity-two (Both sides for a form on $\mathbb{C}^2$)
Let $n = 2$, $\varphi = \lvert z \rvert^2$ and $f = a \bar z_2 \, d\bar z_1 + b \bar z_1 \, d\bar z_2$ with $a, b \in \mathbb{C}$. The form does not have compact support, but against the weight there are no boundary terms at infinity. We use $\int \lvert z_j \rvert^2 e^{-\lvert z \rvert^2} d\lambda = \int \lvert z_1 z_2 \rvert^2 e^{-\lvert z \rvert^2} d\lambda = \pi^2$.

We have $\delta_1(\bar z_2) = - \bar z_1 \bar z_2$ and $\delta_2(\bar z_1) = - \bar z_1 \bar z_2$. So the first term is $\lvert a + b \rvert^2 \pi^2$. Next $\bar\partial f = (b - a) \, d\bar z_1 \wedge d\bar z_2$, and the second term is $\lvert a - b \rvert^2 \pi^2$. On the right the derivatives $\bar\partial_2 f_1 = a$ and $\bar\partial_1 f_2 = b$ give $(\lvert a \rvert^2 + \lvert b \rvert^2) \pi^2$. The Levi form is $\lvert f \rvert^2$, and it gives the same number again. So the identity is the parallelogram law
$$ \lvert a + b \rvert^2 + \lvert a - b \rvert^2 = 2 \lvert a \rvert^2 + 2 \lvert b \rvert^2 . $$
For $a = 2$ and $b = i$ all four terms are $5 \pi^2$. For $a = b$ the form is closed, and the first term is twice the last one.
:::

## The estimate with three weights

We need the estimate for the norms of $T^* f$ and $S f$ with the weights of @eq:dbar-three-weights. The function $\psi$ then enters by its first derivatives. Let $\lvert \partial \psi \rvert^2 = \sum_j \lvert \partial_j \psi \rvert^2$.

::: corollary cor:dbar-estimate (The basic estimate) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $\varphi \in C^\infty(\Omega)$ real. Let $\eta_\nu$ and $\psi$ be as in @lem:dbar-cutoffs, let $T$ and $S$ be the operators for $q = 1$ and the weights $\varphi_1 = \varphi - 2\psi$, $\varphi_2 = \varphi - \psi$, $\varphi_3 = \varphi$, and let $\varepsilon > 0$.

1. For each $(0, 1)$-form $f$ with coefficients in $C^\infty_c(\Omega)$
$$ \int_\Omega \sum_{j,k=1}^n \varphi_{j \bar k} \, f_j \bar f_k \, e^{-\varphi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* f \rVert_{\varphi_1}^2 + \lVert S f \rVert_{\varphi_3}^2 + \Big( 1 + \frac1\varepsilon \Big) \int_\Omega \lvert f \rvert^2 \lvert \partial \psi \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:dbar-estimate}
2. Let $A(z; w) = \sum_{j,k} \varphi_{j \bar k}(z) \, w_j \bar w_k - (1 + \frac1\varepsilon) \, \lvert \partial \psi(z) \rvert^2 \, \lvert w \rvert^2$, and suppose that $A(z; w) \ge 0$ for all $z \in \Omega$ and $w \in \mathbb{C}^n$. Then for each $f \in \operatorname{dom} T^* \cap \operatorname{dom} S$
$$ \int_\Omega A(z; f(z)) \, e^{-\varphi} \, d\lambda \le (1 + \varepsilon) \, \lVert T^* f \rVert_{\varphi_1}^2 + \lVert S f \rVert_{\varphi_3}^2 . $$ {#eq:dbar-estimate-all}
:::

::: proof
Part 1. By @eq:dbar-adjoint-formula with $e^{-\varphi_2} = e^{\psi} e^{-\varphi}$ and $e^{\varphi_1} = e^{-2\psi} e^{\varphi}$
$$ T^* f = - e^{\varphi - 2 \psi} \sum_{j=1}^n \partial_j \big( e^{\psi} e^{-\varphi} f_j \big) = - e^{-\psi} \sum_{j=1}^n \big( \delta_j f_j + (\partial_j \psi) \, f_j \big) . $$ {#eq:dbar-adjoint-psi}
So $\sum \delta_j f_j = - e^{\psi} \, T^* f - \sum (\partial_j \psi) \, f_j$. By $\lvert x + y \rvert^2 \le (1 + \varepsilon) \lvert x \rvert^2 + (1 + \frac1\varepsilon) \lvert y \rvert^2$ and the Cauchy-Schwarz inequality
$$ \Big\lvert \sum_{j=1}^n \delta_j f_j \Big\rvert^2 e^{-\varphi} \le (1 + \varepsilon) \, \lvert T^* f \rvert^2 e^{2 \psi - \varphi} + \Big( 1 + \frac1\varepsilon \Big) \lvert \partial \psi \rvert^2 \lvert f \rvert^2 e^{-\varphi} , $$
and $e^{2 \psi - \varphi} = e^{-\varphi_1}$. We integrate, use @prop:dbar-identity and drop the term with $\lvert \bar\partial_k f_j \rvert^2$.

Part 2. For smooth $f$ with compact support this is part 1. For $f \in \operatorname{dom} T^* \cap \operatorname{dom} S$ take the forms $g_i$ of @prop:dbar-density. By @thm:lsp-riesz-fischer a subsequence converges to $f$ almost everywhere, and then $A(z; g_i(z)) \to A(z; f(z))$. These functions are $\ge 0$, so by Fatou's lemma, @thm:mct-fatou, the left side for $f$ is at most the lower limit of the left sides for $g_i$. The right sides converge by @eq:dbar-graph-norm.
:::

For a general $f$ the last integral of @eq:dbar-estimate can be infinite, so in part 2 this term is on the left side. In the proof of Hörmander's theorem we make $\varphi$ so convex near the boundary that $A \ge 0$. There pseudoconvexity enters.

::: check chk:dbar-identity
1. Write @eq:dbar-identity for $n = 1$ and compare it with @lem:dbar-identity-one.
2. Let $\varphi = 0$ and $f$ smooth with compact support, with $\bar\partial f = 0$ and $\sum \partial_j f_j = 0$. What follows from the identity?
3. In @eq:dbar-adjoint-psi let $\psi = 0$. Which formula for $T^* f$ do we get, and what is @eq:dbar-estimate then for $\varepsilon \to 0$?
:::
