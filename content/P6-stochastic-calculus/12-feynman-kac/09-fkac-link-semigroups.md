---
title: "Link: the Trotter product formula"
---

This section reads the formula of Feynman and Kac as a product formula for semigroups of N12. Nothing later depends on it.

## Products of two semigroups {#sec:fkac-trotter link=N12}

The equation $\partial_t u = \frac12 \Delta u - V u$ has two parts. The heat part gives the semigroup $P_h f(x) = \mathbb{E} f(x + B_h)$, the operator $e^{h \Delta / 2}$, and the potential part gives $M_h f = e^{-h V} f$. Run each part for the time $h = t/n$, one after the other, $n$ times. For a bounded continuous $V$ the limit solves the whole equation.

::: proposition prop:fkac-product (The product formula for a bounded potential)
Let $V$ be bounded and continuous on $\mathbb{R}^d$, $f$ bounded and Borel, $t > 0$ and $h = t/n$. Then
$$ \begin{aligned} &(P_h M_h)^n f(x) \\ &\qquad = \mathbb{E} \, \exp\Big( -h \sum_{k = 1}^n V(x + B_{kh}) \Big) \, f(x + B_t) , \end{aligned} $$ {#eq:fkac-trotter}
and as $n \to \infty$ this tends to $u(t, x) = \mathbb{E} \big[ \exp \big( -\int_0^t V(x + B_s) \, ds \big) f(x + B_t) \big]$ for every $x$. If $V$ is uniformly continuous, the limit is uniform in $x$.
:::

::: proof
*The mean.* For $n = 1$ this is the definition. If @eq:fkac-trotter holds for $n - 1$ with the right side $g(y)$ for the start $y$, then $(P_h M_h)^n f(x) = \mathbb{E}[e^{-h V(x + B_h)} g(x + B_h)]$. As $B'_s = B_{h + s} - B_h$ is a Brownian motion independent of $B_h$ (@prop:brown-increments), Fubini's theorem (@thm:fub-fubini) gives @eq:fkac-trotter for $n$, since $x + B_h + B'_{kh} = x + B_{(k + 1) h}$.

*The limit.* Both exponents are at least $-t \lVert V \rVert$, and $\lvert e^{-\alpha} - e^{-\beta} \rvert \le e^{t \lVert V \rVert} \lvert \alpha - \beta \rvert$ for such $\alpha$ and $\beta$. With $v_s = V(x + B_s)$, the difference of the exponents satisfies
$$ \begin{aligned} &\Big\lvert h \sum_{k = 1}^n v_{kh} - \int_0^t v_s \, ds \Big\rvert \\ &\qquad \le \sum_{k = 1}^n \int_{(k - 1) h}^{kh} \lvert v_{kh} - v_s \rvert \, ds . \end{aligned} $$
For each path, $s \mapsto v_s$ is uniformly continuous on $[0, t]$, so the right side tends to $0$, and dominated convergence (@thm:mct-dominated) gives the limit for each $x$. If $V$ is uniformly continuous with the modulus $\omega$, let $\rho_h = \sup \{ \lvert B_s - B_r \rvert : r, s \le t, \ \lvert s - r \rvert \le h \}$. The right side above is at most $t \, \omega(\rho_h)$, so
$$ \begin{aligned} &\lvert (P_h M_h)^n f(x) - u(t, x) \rvert \\ &\qquad \le \lVert f \rVert \, e^{t \lVert V \rVert} \, t \, \mathbb{E} \, \omega(\rho_h) \end{aligned} $$
for every $x$, and $\mathbb{E} \, \omega(\rho_h) \to 0$ by dominated convergence, since $\omega \le 2 \lVert V \rVert$.
:::

For $V$ and $f$ in $C^2_b$, $u$ solves $\partial_t u = \frac12 \Delta u - V u$ (@thm:fkac-existence), so @prop:fkac-product writes the solution as the limit of $(e^{t \Delta/(2n)} e^{-t V/n})^n f$, a product formula of Trotter's kind. @thm:ston-trotter is its form for unitary groups: for self-adjoint $A$ and $B$ with $A + B$ self-adjoint on $D(A) \cap D(B)$, $(e^{itA/n} e^{itB/n})^n x \to e^{it(A + B)} x$. After it N12 states Kato's form: for $A, B \ge 0$ with a densely defined form sum $A \dotplus B$, $(e^{-tA/n} e^{-tB/n})^n \to e^{-t(A \dotplus B)}$ strongly [@kato1978]. With $A = -\frac12 \Delta$ and $B = V \ge 0$ this covers unbounded potentials. Trotter proved the product formula for contraction semigroups on a Banach space when the closure of $A + B$ generates one [@trotter1959]. We use neither result.

Feynman found the same product in 1948 for the Schrödinger equation, which is the heat equation with the time $t$ replaced by $it$ [@feynman1948]. The Schrödinger equation $i \, \partial_t \psi = H \psi$, with $H = -\frac12 \Delta + V$ self-adjoint for a bounded real $V$, has the solution $e^{-itH} \psi$, and @thm:ston-trotter writes it as the limit of $(e^{it\Delta/(2n)} e^{-itV/n})^n$. Feynman wrote each product as an integral over the positions at the times $kt/n$ with the weight $e^{i S}$, for a sum $S$ that approximates the classical action. Cameron proved in 1960 that these weights do not come from a complex measure of bounded variation on paths [@cameron1960]. When $it$ is replaced by the real time $t$ again, they become the Gaussian weights of Brownian motion, and the limit is a mean over paths.
