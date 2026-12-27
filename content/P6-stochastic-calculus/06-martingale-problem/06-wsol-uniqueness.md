---
title: "Uniqueness"
---

A solution of the martingale problem is a law on paths, and two laws on $C^d$ agree as soon as their finite-dimensional laws agree. The laws at one time are fixed by a backward equation, as $\mathbb{E} f(B_t)$ is fixed by the heat equation in @prop:itof-heat. Conditioning then fixes the rest.

::: theorem thm:wsol-uniqueness (Uniqueness from the backward equation)
Let $a$ be bounded and $b$ bounded on compact sets. Suppose that for each $f \in C_c^\infty(\mathbb{R}^d)$ there is a bounded $u_f \in C^{1, 2}([0, \infty) \times \mathbb{R}^d)$ with
$$ \partial_t u_f = \mathcal{L} u_f \quad \text{on } (0, \infty) \times \mathbb{R}^d , \qquad u_f(0, \cdot) = f , $$ {#eq:wsol-backward}
whose first and second derivatives in $y$ are bounded on $[0, T] \times \mathbb{R}^d$ for each $T$. Then for each $x$ the martingale problem for $(a, b)$ has at most one solution from $x$, and each solution $\mathbb{P}$ satisfies
$$ \mathbb{E}^{\mathbb{P}} [ f(X_t) \mid \mathcal{C}_s ] = u_f(t - s, X_s) \qquad \text{for } s \le t . $$ {#eq:wsol-conditional}
:::

::: proof
Let $\mathbb{P}$ solve the martingale problem from $x$. By @thm:wsol-equivalence, part 2, whose proof uses only $a$ and $b$, $X = x + M + \int b(X) \, ds$ with a continuous local martingale $M$ and $\langle M^i, M^j \rangle = \int a_{ij}(X) \, ds$. Fix $f$ and $t$, and let $g(r, y) = u_f(t - r, y)$ for $r \le t$. By Itô's formula with time (@cor:itof-time),
$$ g(r, X_r) = g(0, x) + \sum_i \int_0^r \partial_i g(q, X_q) \, dM^i_q + \int_0^r (\partial_q g + \mathcal{L} g)(q, X_q) \, dq . $$
The last integrand is $-\partial_t u_f + \mathcal{L} u_f = 0$. The stochastic integral has the bracket $\int_0^r \nabla g^{\mathsf T} a \nabla g \, dq$, bounded for $r \le t$, so it is a martingale on $[0, t]$ (@prop:qvs-h2-bracket). Hence $\mathbb{E}[g(t, X_t) \mid \mathcal{C}_s] = g(s, X_s)$, which is @eq:wsol-conditional since $g(t, \cdot) = f$.

Let $\mathbb{P}'$ be a second solution, and let $0 \le t_1 < \dots < t_n$ and $f_1, \dots, f_n \in C_c^\infty$. By @eq:wsol-conditional with $s = t_{n-1}$,
$$ \mathbb{E}^{\mathbb{P}} \prod_{k=1}^n f_k(X_{t_k}) = \mathbb{E}^{\mathbb{P}} \Bigl[ \prod_{k=1}^{n-1} f_k(X_{t_k}) \; u_{f_n}(t_n - t_{n-1}, X_{t_{n-1}}) \Bigr] , $$
and the same for $\mathbb{P}'$. The function inside is bounded and continuous in $(X_{t_1}, \dots, X_{t_{n-1}})$. So if the laws of this vector under $\mathbb{P}$ and $\mathbb{P}'$ agree, the two sides agree for $\mathbb{P}$ and $\mathbb{P}'$. For $n = 1$ both sides are $u_{f_1}(t_1, x)$. The indicator of a product of open boxes is an increasing limit of products $f_1(y_1) \cdots f_n(y_n)$ with $f_k \in C_c^\infty$, and these boxes form a π-system that generates the Borel sets of $(\mathbb{R}^d)^n$. So by induction on $n$ and @thm:salg-pi-lambda, $\mathbb{P}$ and $\mathbb{P}'$ have the same finite-dimensional laws. The finite-dimensional laws determine a law on $\mathcal{C}$, since the cylinder sets form a π-system that generates $\mathcal{C}$, so $\mathbb{P} = \mathbb{P}'$.
:::

::: example ex:wsol-ou-backward (The Ornstein-Uhlenbeck process)
Let $d = m = 1$, $b(y) = -y$ and $a = 1$, so $\mathcal{L} f = -y f' + \frac12 f''$. For $f \in C_c^\infty$ put $s_t^2 = (1 - e^{-2t})/2$ and
$$ u_f(t, y) = \mathbb{E} f(y e^{-t} + s_t Z) , \qquad Z \sim N(0, 1) . $$
Differentiation under the mean gives $\partial_y u_f = e^{-t} \, \mathbb{E} f'(\cdot)$ and $\partial_{yy} u_f = e^{-2t} \, \mathbb{E} f''(\cdot)$, both bounded. By Gaussian integration by parts, $\mathbb{E} [Z \varphi(Z)] = \mathbb{E} \varphi'(Z)$,
$$ \partial_t u_f = -y e^{-t} \, \mathbb{E} f'(\cdot) + s_t s_t' \, \mathbb{E} f''(\cdot) = -y \, \partial_y u_f + \tfrac12 \partial_{yy} u_f , $$
since $s_t s_t' = \frac12 e^{-2t}$. Although $s_t'$ is not defined at $t = 0$, the formula $\partial_t u_f = -y e^{-t} \, \mathbb{E} f'(\cdot) + \frac12 e^{-2t} \, \mathbb{E} f''(\cdot)$ extends continuously to $t = 0$, so $u_f \in C^{1, 2}([0, \infty) \times \mathbb{R})$. So @thm:wsol-uniqueness applies, and with the solution of @prop:ssde-ou and part 1 of @thm:wsol-equivalence the problem is well posed. By @eq:wsol-conditional, given $\mathcal{C}_s$ the law of $X_t$ is normal with the mean $X_s e^{-(t - s)}$ and the variance $s_{t-s}^2$. @fig:wsol-marginals shows the densities from $x = 1$. As $t \to \infty$ they tend to $N(0, \frac12)$, the stationary law of @prop:ssde-ou.
:::

::: figure fig:wsol-marginals {fig=p6-wsol-marginals width=0.95}
The densities of $X_t$ for the Ornstein-Uhlenbeck process from $1$ of @ex:wsol-ou-backward, at $t = 0.1$, $0.3$, $1$ and $3$, and the stationary density of $N(0, \frac12)$ (dashed). The peak falls from $1.33$ at $t = 0.1$ to near $1/\sqrt\pi = 0.564$, and the centre $e^{-t}$ moves to $0$.
:::

For smooth coefficients the backward equation can be solved by the theory of parabolic equations [@stroockvaradhan1979, Chapter 3], and then @thm:wsol-uniqueness applies. For merely measurable coefficients no classical solution is available, and estimates of $u$ in $L^p$ take its place. This is the content of the following theorem, which we state without proof.

::: theorem thm:wsol-stroock-varadhan (Stroock and Varadhan, stated)
Let $a$ be bounded, continuous and uniformly elliptic, and let $b$ be bounded and Borel. Then the martingale problem for $(a, b)$ is well posed. The source is [@stroockvaradhan1969]; the theorem is proved in [@stroockvaradhan1979, Chapter 7].
:::

This is the **Stroock-Varadhan theorem**. With @thm:wsol-equivalence it gives, for such coefficients, a weak solution from each $x$ and uniqueness in law. The drift may jump: $dX_t = -\operatorname{sgn}(X_t) \, dt + dB_t$ has exactly one law. In dimension one even more holds. Zvonkin proved pathwise uniqueness for $dX_t = b(X_t) \, dt + dB_t$ with a bounded Borel $b$ [@zvonkin1974], so by @thm:wsol-yamada-watanabe its solutions are strong.

::: check chk:wsol-uniqueness
1. For $b = 0$ and $a = 1$, what is $u_f$, and what does @eq:wsol-conditional say?
2. Why is the continuity of $u_{f_n}(t, \cdot)$ not needed in the induction, only its boundedness and measurability?
:::
