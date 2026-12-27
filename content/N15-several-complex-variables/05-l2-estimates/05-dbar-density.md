---
title: Smooth forms are dense
---

We can integrate by parts for smooth forms with compact support. @lem:dbar-functional needs an inequality for all forms in $\operatorname{dom} T^* \cap \ker S$. To pass from the first class to the second, we approximate a form $f$ together with $T^* f$ and $S f$. By @ex:dbar-boundary-condition this cannot work for arbitrary weights. For the right three weights it does.

## Cut-off functions and a function ψ

::: lemma lem:dbar-cutoffs (Cut-off functions with a common bound) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $K \subset \Omega$ compact. There are functions $\eta_1, \eta_2, \ldots \in C^\infty_c(\Omega)$ and $\psi \in C^\infty(\Omega)$ with these properties.

1. $0 \le \eta_\nu \le 1$. For each compact $L \subset \Omega$ there is $\nu_0$ such that $\eta_\nu = 1$ on a neighborhood of $L$ for all $\nu \ge \nu_0$.
2. $\psi \ge 0$, and $\psi = 0$ on $K$.
3. $\lvert \bar\partial \eta_\nu \rvert^2 = \sum_j \lvert \bar\partial_j \eta_\nu \rvert^2 \le e^{\psi}$ on $\Omega$ for all $\nu$.
:::

::: proof
As in @lem:pou-compact-exhaustion, there are compact sets $K = K_0, K_1, K_2, \ldots$ in $\Omega$ with union $\Omega$ such that each lies in the interior of the next. By @prop:pou-cutoff choose $\eta_\nu \in C^\infty_c(\Omega)$ with $0 \le \eta_\nu \le 1$ and $\eta_\nu = 1$ on a neighborhood of $K_\nu$, for $\nu \ge 1$.

For $m \ge 2$ let $c_m$ be the maximum of the functions $\lvert \bar\partial \eta_\nu \rvert^2$ with $\nu < m$ over $\Omega$. It is finite, since they have compact support. Choose $\theta_m \in C^\infty(\Omega)$ with values in $[0, 1]$, with $\theta_m = 0$ on $K_{m-2}$ and $\theta_m = 1$ outside the interior of $K_{m-1}$. We put
$$ \psi = \sum_{m=2}^\infty \theta_m \, \log(1 + c_m) . $$ {#eq:dbar-psi}
On $K_l$ only the terms with $m < l + 2$ are not 0. So the sum is locally finite, $\psi$ is smooth, and $\psi = 0$ on $K_0 = K$.

For property 3 let $z \in \Omega$, and let $m \ge 0$ be the least index with $z \in K_m$. For $\nu \ge m$ and $\nu \ge 1$ the function $\eta_\nu$ is 1 near $z$. So only $\nu < m$ matters, and then $m \ge 2$. Since $z \notin K_{m-1}$, we have $\theta_m(z) = 1$ and $\lvert \bar\partial \eta_\nu(z) \rvert^2 \le c_m \le e^{\psi(z)}$.
:::

In @fig:dbar-cutoffs the function $\psi$ grows near the boundary of $\Omega$, where the $\eta_\nu$ fall from 1 to 0 on shorter and shorter ways.

::: figure fig:dbar-cutoffs {fig=n15-dbar-cutoffs width=0.85 panels=2}
Left: three cut-off functions $\eta_1, \eta_2, \eta_3$ on the interval from 0 to 1, where 1 is a boundary point of $\Omega$. Right: the squares of their slopes, and a function $e^\psi$ that lies above all of them and is 1 on the set $K$.
:::

For a real function $\varphi \in C^\infty(\Omega)$ we take the three weights
$$ \varphi_1 = \varphi - 2 \psi , \qquad \varphi_2 = \varphi - \psi , \qquad \varphi_3 = \varphi . $$ {#eq:dbar-three-weights}

## The lemma of Friedrichs

Convolution with a mollifier $\kappa_\varepsilon$ makes the coefficients smooth. It commutes with $\partial_j$, but not with the multiplication by a function. The next lemma says that the error is small. It is stated for real coordinates $x \in \mathbb{R}^N$ with $D_j = \frac{\partial}{\partial x_j}$, and for $\partial_j$ and $\bar\partial_j$ we take combinations.

::: lemma lem:dbar-friedrichs (Friedrichs' lemma on commutators) {lean="none: not in Mathlib"}
Let $a \in C^\infty_c(\mathbb{R}^N)$, let $\kappa$ be a mollifier and $1 \le j \le N$. For $v \in L^2(\mathbb{R}^N)$ let
$$ R_\varepsilon v = a \, D_j (v * \kappa_\varepsilon) - (a \, D_j v) * \kappa_\varepsilon , $$ {#eq:dbar-commutator}
where $D_j v$ is the derivative as a distribution. Then $R_\varepsilon v \in L^2(\mathbb{R}^N)$, and $\lVert R_\varepsilon v \rVert \to 0$ as $\varepsilon \to 0$.
:::

::: proof
The value at $x$ of the convolution of a distribution with $\kappa_\varepsilon$ is its value on the test function $y \mapsto \kappa_\varepsilon(x - y)$. So $(a \, D_j v) * \kappa_\varepsilon (x)$ is $- \int v(y) \, \frac{\partial}{\partial y_j} \big( a(y) \, \kappa_\varepsilon(x - y) \big) dy$, and
$$ R_\varepsilon v(x) = \int v(y) \Big( \big( a(x) - a(y) \big) \, (D_j \kappa_\varepsilon)(x - y) + (D_j a)(y) \, \kappa_\varepsilon(x - y) \Big) dy . $$ {#eq:dbar-commutator-kernel}

*A uniform bound.* Let $M = \sup \lvert \nabla a \rvert$. Where the integrand is not 0, $\lvert x - y \rvert \le \varepsilon$ and $\lvert a(x) - a(y) \rvert \le M \varepsilon$. So $\lvert R_\varepsilon v \rvert \le \lvert v \rvert * k_\varepsilon$ with $k_\varepsilon = M \varepsilon \, \lvert D_j \kappa_\varepsilon \rvert + M \kappa_\varepsilon$. The integral of $k_\varepsilon$ is $C = M \int \lvert D_j \kappa \rvert + M$ for all $\varepsilon$, since $D_j \kappa_\varepsilon(x) = \varepsilon^{-N-1} (D_j \kappa)(x / \varepsilon)$. By the Cauchy-Schwarz inequality $(\lvert v \rvert * k_\varepsilon)^2 \le C \, (\lvert v \rvert^2 * k_\varepsilon)$. We integrate over $x$ and get $\lVert R_\varepsilon v \rVert \le C \, \lVert v \rVert$.

*Smooth functions.* Let $w \in C^\infty_c(\mathbb{R}^N)$. Both terms of $R_\varepsilon w$ tend to $a \, D_j w$ uniformly, and for $\varepsilon \le 1$ they are 0 outside one compact set. So $\lVert R_\varepsilon w \rVert \to 0$.

*All functions.* Given $v$ and $\delta > 0$, choose $w \in C^\infty_c(\mathbb{R}^N)$ with $\lVert v - w \rVert < \delta$ by @thm:lcvx-mollifier-density. Then $\lVert R_\varepsilon v \rVert \le C \delta + \lVert R_\varepsilon w \rVert$, and the last term is less than $\delta$ for small $\varepsilon$.
:::

The result is called **Friedrichs' lemma on commutators** [@friedrichs1944]. The single terms of @eq:dbar-commutator need not be bounded in $L^2$. Only the difference is small.

::: corollary cor:dbar-mollify (First order operators) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{R}^N$ be open and $A f = \sum_{i,j} a_{ij} D_j f_i + \sum_i b_i f_i$ with coefficients in $C^\infty(\Omega)$. Let $f_1, \ldots, f_r \in L^2(\Omega)$ be 0 outside a compact subset of $\Omega$, and let $A f \in L^2(\Omega)$. Then $A(f * \kappa_\varepsilon) \to A f$ in $L^2(\Omega)$.
:::

::: proof
For small $\varepsilon$ only the coefficients on a compact set matter, and we may multiply them by a cut-off function. By @lem:dbar-friedrichs and @prop:lsp-mollify, $A(f * \kappa_\varepsilon) - (A f) * \kappa_\varepsilon \to 0$ in $L^2$. For the terms of order zero, $b_i (f_i * \kappa_\varepsilon)$ and $(b_i f_i) * \kappa_\varepsilon$ both tend to $b_i f_i$. And $(A f) * \kappa_\varepsilon \to A f$ by @prop:lsp-mollify.
:::

## The approximation

::: proposition prop:dbar-density (Smooth forms are dense) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $\varphi \in C^\infty(\Omega)$ real. Let $\eta_\nu$ and $\psi$ be as in @lem:dbar-cutoffs, and let $T$ and $S$ be the operators of @def:dbar-weighted for $q = 1$ and the weights @eq:dbar-three-weights. Then for each $f \in \operatorname{dom} T^* \cap \operatorname{dom} S$ there are $(0, 1)$-forms $g_i$ with coefficients in $C^\infty_c(\Omega)$ such that for $i \to \infty$
$$ \lVert g_i - f \rVert_{\varphi_2} + \lVert T^* g_i - T^* f \rVert_{\varphi_1} + \lVert S g_i - S f \rVert_{\varphi_3} \to 0 . $$ {#eq:dbar-graph-norm}
:::

::: proof
**Step 1: cut off.** We show that $\eta_\nu f$ satisfies @eq:dbar-graph-norm for $\nu \to \infty$. By part 3 of @prop:dbar-adjoint-formula $\eta_\nu f \in \operatorname{dom} T^*$, and
$$ \lVert T^*(\eta_\nu f) - \eta_\nu T^* f \rVert_{\varphi_1}^2 = \int_\Omega \Big\lvert \sum_{j=1}^n (\partial_j \eta_\nu) \, f_j \Big\rvert^2 e^{\varphi_1 - 2 \varphi_2} \, d\lambda \le \int_\Omega \lvert \bar\partial \eta_\nu \rvert^2 \, \lvert f \rvert^2 e^{- \varphi} \, d\lambda , $$ {#eq:dbar-error-t}
because $2(\varphi_1 - \varphi_2) - \varphi_1 = \varphi_1 - 2 \varphi_2 = - \varphi$ and $\lvert \partial_j \eta_\nu \rvert = \lvert \bar\partial_j \eta_\nu \rvert$ for a real function. Also $\bar\partial(\eta_\nu f) = \eta_\nu \, \bar\partial f + \bar\partial \eta_\nu \wedge f$. For numbers $a_j$ and $f_j$ we have
$$ \sum_{j < k} \lvert a_j f_k - a_k f_j \rvert^2 = \lvert a \rvert^2 \lvert f \rvert^2 - \Big\lvert \sum_{j=1}^n \bar a_j f_j \Big\rvert^2 \le \lvert a \rvert^2 \lvert f \rvert^2 , $$ {#eq:dbar-lagrange}
as we see if we multiply out. So $\eta_\nu f \in \operatorname{dom} S$, and
$$ \lVert S(\eta_\nu f) - \eta_\nu S f \rVert_{\varphi_3}^2 \le \int_\Omega \lvert \bar\partial \eta_\nu \rvert^2 \, \lvert f \rvert^2 e^{- \varphi} \, d\lambda . $$ {#eq:dbar-error-s}

Now $\lvert \bar\partial \eta_\nu \rvert^2 e^{-\varphi} \le e^{\psi - \varphi} = e^{-\varphi_2}$. So the integrands in both errors are at most $\lvert f \rvert^2 e^{-\varphi_2}$, which is integrable. At each point they are 0 for large $\nu$. By @thm:mct-dominated both errors tend to 0. In the same way $\eta_\nu f \to f$, $\eta_\nu T^* f \to T^* f$ and $\eta_\nu S f \to S f$ in the three spaces.

**Step 2: mollify.** By Step 1 we may assume that $f$ is 0 outside a compact set $L \subset \Omega$. For small $\varepsilon$ the forms $f * \kappa_\varepsilon$, with the convolution in each coefficient, are smooth, and they are 0 outside one compact subset of $\Omega$. There all weights are bounded, so convergence in the weighted norms is convergence in $L^2$. We have $f * \kappa_\varepsilon \to f$. By @eq:dbar-adjoint-formula $T^*$ is a first order operator with smooth coefficients, and so is each coefficient of $S$. So $T^*(f * \kappa_\varepsilon) \to T^* f$ and $S(f * \kappa_\varepsilon) \to S f$ by @cor:dbar-mollify.
:::

The three weights are made for the two error terms: the factor $\lvert \bar\partial \eta_\nu \rvert^2$ is paid by the difference between $\varphi_2$ and $\varphi$. The price is that $\psi$ stays in the weights.

::: check chk:dbar-density
1. In which places does the proof of @prop:dbar-density use that $\lvert \bar\partial \eta_\nu \rvert^2 \le e^\psi$ with the same $\psi$ for all $\nu$?
2. Compute $R_\varepsilon v$ in @eq:dbar-commutator for a constant function $a$ in the place of $a \in C^\infty_c(\mathbb{R}^N)$.
3. Which of the three terms in @eq:dbar-graph-norm would cause trouble with $\varphi_1 = \varphi_2 = \varphi_3 = 0$ and $\Omega = \Delta$, if we take $\eta_\nu$ as before?
:::
