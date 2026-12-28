---
title: "The equation and the formula"
---

For a European option the price $e^{-r(T - t)} \, \mathbb{E}_{\mathbb{Q}}[h(S_T) \mid \mathcal{F}_t]$ is a function of $t$ and $S_t$. This section finds the function, proves that it solves a parabolic equation, and computes it for the call. A function $f$ on $(0, \infty)$ has polynomial growth if $\lvert f(x) \rvert \le C(x^m + x^{-m})$ for all $x > 0$, for some constants $C$ and $m \ge 1$. We write $\tau = T - t$ for the time to maturity, $\partial_x$ for the derivative in the price, and $Z$ for a standard normal variable.

::: theorem thm:bsm-pde (The Black-Scholes equation)
Let $h \colon (0, \infty) \to \mathbb{R}$ be continuous with polynomial growth. Put $v(T, x) = h(x)$ and, for $t < T$ and $x > 0$,
$$ v(t, x) = e^{-r \tau} \, \mathbb{E}\, h\Big( x \exp\big( (r - \tfrac12 \sigma^2) \tau + \sigma \sqrt \tau \, Z \big) \Big) . $$ {#eq:bsm-price-function}

1. $v$ is continuous on $(-\infty, T] \times (0, \infty)$, it is in $C^{1,2}((-\infty, T) \times (0, \infty))$, the bound $\lvert v(t, x) \rvert \le C'(x^m + x^{-m})$ holds for $t \in [0, T]$, and
$$ \partial_t v + \frac12 \sigma^2 x^2 \, \partial_{xx} v + r x \, \partial_x v - r v = 0 \qquad (t < T, \ x > 0) . $$ {#eq:bsm-pde}
2. Let $u$ be continuous on $[0, T] \times (0, \infty)$, in $C^{1,2}((0, T) \times (0, \infty))$, a solution of @eq:bsm-pde with $u(T, \cdot) = h$, and $\lvert u(t, x) \rvert \le C''(x^{m'} + x^{-m'})$ for all $t \le T$. Then $u = v$ on $[0, T] \times (0, \infty)$.
3. The replicating strategy of @thm:bsm-complete for the claim $h(S_T)$ has the value $V_t = v(t, S_t)$, and $\xi_t = \partial_x v(t, S_t)$ for almost every $t < T$, almost surely. The strategy with $\xi_t = \partial_x v(t, S_t)$ for all $t < T$ replicates the claim as well.
:::

The equation @eq:bsm-pde is the **Black-Scholes equation**. Its coefficients contain $r$ and $\sigma$, and not $\mu$. The substitution $x = e^y$ turns it into an equation with constant coefficients, and a further change of the variables into the heat equation (@exr:bsm-heat). N9 Chapter 5 solves the Cauchy problem for the heat equation (@thm:pht-cauchy); the proof below does not use it.

::: proof
1. Let $g(z) = h(e^z)$, so that $\lvert g(z) \rvert \le 2C e^{m \lvert z \rvert}$, and let $p(s, y) = (2 \pi \sigma^2 s)^{-1/2} e^{-y^2/(2 \sigma^2 s)}$ for $s > 0$, the density of $N(0, \sigma^2 s)$. A direct computation gives $\partial_s p = \frac12 \sigma^2 \partial_{yy} p$. Put
$$ w(s, a) = \int_{\mathbb{R}} g(z) \, p(s, a - z) \, dz \qquad (s > 0, \ a \in \mathbb{R}) . $$
Given $x$, the variable $\log x + (r - \frac12 \sigma^2) \tau + \sigma \sqrt \tau Z$ is normal with the mean $a = \log x + (r - \frac12 \sigma^2) \tau$ and the variance $\sigma^2 \tau$, so
$$ v(t, x) = e^{-r \tau} w\big( \tau, \log x + (r - \tfrac12 \sigma^2) \tau \big) \qquad (t < T) . $$
Fix $0 < s_1 < s_2$ and $A > 0$. For $s \in (s_1, s_2)$ and $\lvert a \rvert < A$, the functions $p$, $\partial_s p$, $\partial_a p$ and $\partial_{aa} p$ at $(s, a - z)$ are bounded by $c (1 + z^4) e^{-(\lvert z \rvert - A)^2/(2 \sigma^2 s_2)}$ for $\lvert z \rvert > A$, with a constant $c$, and by $c$ for $\lvert z \rvert \le A$. Times $e^{m \lvert z \rvert}$ this bound is integrable. So @thm:mct-parameter-derivative, used once in $s$ and twice in $a$, shows that $w$ has the derivatives $\partial_s w$, $\partial_a w$ and $\partial_{aa} w$ under the integral, and they are continuous by @thm:mct-dominated with the same bound. Then $\partial_s w = \frac12 \sigma^2 \partial_{aa} w$. By the chain rule, with $\partial_t \tau = -1$, $\partial_t a = -(r - \frac12 \sigma^2)$ and $\partial_x a = 1/x$, and with $w$ and its derivatives taken at $(\tau, a)$,
$$ \partial_t v = e^{-r \tau}\big( r w - \partial_s w - (r - \tfrac12 \sigma^2) \partial_a w \big) , \quad \partial_x v = \frac{e^{-r \tau} \partial_a w}{x} , \quad \partial_{xx} v = \frac{e^{-r \tau} (\partial_{aa} w - \partial_a w)}{x^2} . $$
Insert these in @eq:bsm-pde. The terms in $w$ and in $\partial_a w$ cancel, and the rest is $e^{-r \tau}(\frac12 \sigma^2 \partial_{aa} w - \partial_s w) = 0$. This gives @eq:bsm-pde, and $v \in C^{1,2}((-\infty, T) \times (0, \infty))$.

For the bound, let $Y = (r - \frac12 \sigma^2) \tau + \sigma \sqrt \tau Z$. Then $\lvert h(x e^Y) \rvert \le C(x^m e^{mY} + x^{-m} e^{-mY})$, and $\mathbb{E} e^{\pm mY}$ is bounded for $\tau \in [0, T]$. For continuity at a point $(T, x_0)$, let $(t_n, x_n) \to (T, x_0)$ with $t_n < T$. Then $x_n e^{Y_n} \to x_0$ for the variables $Y_n$ with $\tau_n = T - t_n$, and $h(x_n e^{Y_n}) \to h(x_0)$ by the continuity of $h$. The bound $C(x_n^m e^{m \lvert Y_n \rvert} + x_n^{-m} e^{m \lvert Y_n \rvert})$ with $\lvert Y_n \rvert \le \lvert r \rvert T + \sigma^2 T + \sigma \sqrt T \lvert Z \rvert$ is dominated by an integrable variable, and @thm:mct-dominated gives $v(t_n, x_n) \to h(x_0)$.

2. First a bound on the moments under $\mathbb{Q}$. For real $k$, by @eq:bsm-stock-q, $S_t^k = s_0^k e^{c_k t} \mathcal{E}(k \sigma W)_t$ with $c_k = k(r - \frac12 \sigma^2) + \frac12 k^2 \sigma^2$. The process $\mathcal{E}(k \sigma W)$ is a $\mathbb{Q}$-martingale (@prop:itof-exp-bm), and Doob's inequality @eq:ctm-doob-lp with $p = 2$ gives $\mathbb{E}_{\mathbb{Q}} \sup_{t \le T} \mathcal{E}(k \sigma W)_t^2 \le 4 \, \mathbb{E}_{\mathbb{Q}} \mathcal{E}(k \sigma W)_T^2 = 4 e^{k^2 \sigma^2 T}$. So
$$ D_k = \sup_{t \le T} \big( S_t^k + S_t^{-k} \big) \ \text{ is in } L^2(\mathbb{Q}) \text{ for every } k . $$ {#eq:bsm-moments}

Now fix $0 < s < T' < T$, and let $\chi$ be a smooth function on $\mathbb{R}$ equal to $1$ on $[s, T']$ and $0$ outside $(s/2, (T' + T)/2)$. Then $f(t, x) = e^{-rt} \chi(t) u(t, x)$, extended by $0$, is in $C^{1,2}(\mathbb{R} \times (0, \infty))$. Itô's formula @eq:itof-time for $f(t, S_t)$ under $\mathbb{P}$, with $d\langle S \rangle_t = \sigma^2 S_t^2 \, dt$, gives for $s \le t \le T'$
$$ e^{-rt} u(t, S_t) = e^{-rs} u(s, S_s) + \int_s^t e^{-rq} \big( \partial_t u - r u + \tfrac12 \sigma^2 S_q^2 \partial_{xx} u \big) dq + \int_s^t e^{-rq} \partial_x u \, dS_q , $$
with $u$ and its derivatives at $(q, S_q)$. By @eq:bsm-pde the first integrand is $-e^{-rq} r S_q \partial_x u$, and by @eq:bsm-gains the sum of the two integrals is $\int_s^t \partial_x u(q, S_q) \, d\widetilde S_q$. Let $Y_t = e^{-rt} u(t, S_t)$ and
$$ N_t = \int_0^{t \wedge T} \mathbf{1}_{(s, T']}(q) \, \partial_x u(q, S_q) \, d\widetilde S_q , \qquad \text{so that } N_t = Y_{s \vee (t \wedge T')} - Y_s \text{ for } t \ge s . $$
The integrand is progressive and bounded on each path, since $\partial_x u$ is continuous on the compact set $[s, T'] \times [\min S, \max S]$. By part 2 of @prop:bsm-emm, $N$ is a continuous $\mathbb{Q}$-local martingale. It is dominated: $\lvert N_t \rvert \le 2 C'' \max(1, e^{-rT}) D_{m'}$, which is integrable by @eq:bsm-moments. By part 1 of @prop:qvs-supermartingale it is a $\mathbb{Q}$-martingale, and $\mathbb{E}_{\mathbb{Q}}[N_{T'} \mid \mathcal{F}_s] = N_s = 0$, so
$$ e^{-rs} u(s, S_s) = \mathbb{E}_{\mathbb{Q}}\big[ e^{-rT'} u(T', S_{T'}) \bigm| \mathcal{F}_s \big] . $$
Let $T' \uparrow T$. By the continuity of $u$ and $S$, $e^{-rT'} u(T', S_{T'}) \to e^{-rT} h(S_T)$, with the same integrable bound, and @prop:cexp-convergence (part 3) gives
$$ e^{-rs} u(s, S_s) = \mathbb{E}_{\mathbb{Q}}\big[ e^{-rT} h(S_T) \bigm| \mathcal{F}_s \big] \qquad (0 < s < T) . $$ {#eq:bsm-conditional-price}
By part 1, $v$ satisfies the hypotheses on $u$, so @eq:bsm-conditional-price holds for $v$ too, and $u(s, S_s) = v(s, S_s)$ almost surely. The law of $S_s$ has a positive density on $(0, \infty)$, so $u(s, \cdot) = v(s, \cdot)$ almost everywhere, and everywhere by continuity. By continuity in $t$ also $u(0, \cdot) = v(0, \cdot)$, and $u(T, \cdot) = h = v(T, \cdot)$.

3. The claim $h(S_T)$ is in $L^2(\mathbb{Q})$ by @eq:bsm-moments. By @eq:bsm-replicate and @eq:bsm-conditional-price for $v$, $V_t = v(t, S_t)$ for $0 < t < T$. For $v$ the argument of part 2 works with $s = 0$, since $v \in C^{1,2}((-\infty, T) \times (0, \infty))$, so @eq:bsm-conditional-price holds at $s = 0$ as well, and for $t < T$
$$ e^{-rt} v(t, S_t) = v(0, s_0) + \int_0^t \partial_x v(q, S_q) \, d\widetilde S_q = v(0, s_0) + \int_0^t \partial_x v(q, S_q) \, \sigma \widetilde S_q \, dW_q , $$
by part 2 of @prop:bsm-emm. So $V_0 = v(0, s_0)$. In the proof of @thm:bsm-complete, $\widetilde V = M = M_0 + \int K \, dW$. On each $[0, T']$ with $T' < T$ the integrand of $M$ is unique up to a null set (@thm:mrep-martingale), so almost surely $K_q = \partial_x v(q, S_q) \sigma \widetilde S_q$ for almost every $q < T$, and then $\xi_q = K_q/(\sigma \widetilde S_q) = \partial_x v(q, S_q)$. Now put $\xi'_q = \partial_x v(q, S_q)$ for all $q < T$, $\xi'_T = \xi_T$ and $\psi' = M - \xi' \widetilde S$. Then $\xi' = \xi$ for almost every $q$, almost surely, so the integrability conditions and the integral $\int \xi' \, d\widetilde S = \int \xi \, d\widetilde S$ do not change. The value of $(\xi', \psi')$ is again $e^{rt} M_t$, so the proof of @thm:bsm-complete shows that it replicates $h(S_T)$.
:::

The proof did not use the Markov property of Section 5.5. Itô's formula along the solution $u$ and the bound on the moments replaced it. Section 12.4 makes the same argument for general diffusions, in the formula of Feynman and Kac. @fig:bsm-surface draws contour lines of the price of the call in the plane of $t$ and $S$.

::: figure fig:bsm-surface {fig=p6-bsm-surface width=0.95}
Contour lines of the price $v(t, S)$ of the call with the strike $100$, $r = 0.05$ and $\sigma = 0.2$, for the levels $1$, $5$, $10$, $20$, $30$ and $40$. The plane is that of the time $t \in [0, 1]$ and the price $S \in [60, 150]$. Each line is the set of $(t, S)$ where the price has that level. As $t \to 1$ the line of the level $c$ moves to $S = 100 + c$, where the payoff is $c$. The line of the level $1$ rises from about $75$ at $t = 0$ to $101$ at $t = 1$, and it rises steeply near the maturity.
:::

::: theorem thm:bsm-formula (The Black-Scholes formula)
For the call with the strike $K$, the price at the time $t < T$ with $S_t = x$ is
$$ C(t, x) = x \Phi(d_1) - K e^{-r \tau} \Phi(d_2) , \qquad d_1 = \frac{\log(x/K) + (r + \frac12 \sigma^2) \tau}{\sigma \sqrt \tau} , \quad d_2 = d_1 - \sigma \sqrt \tau . $$ {#eq:bsm-formula}
:::

::: proof
Apply @eq:bsm-price-function to $h(x) = (x - K)^+$, which is continuous and has polynomial growth. Let $Y = (r - \frac12 \sigma^2) \tau + \sigma \sqrt \tau Z$. Then $x e^Y > K$ exactly when $Z > -d_2$. So
$$ \mathbb{E}(x e^Y - K)^+ = x e^{(r - \sigma^2/2) \tau} \int_{-d_2}^\infty e^{\sigma \sqrt \tau z} \varphi(z) \, dz - K \, \mathbb{P}(Z > -d_2) . $$
Since $e^{\sigma \sqrt \tau z} \varphi(z) = e^{\sigma^2 \tau/2} \varphi(z - \sigma \sqrt \tau)$, the integral is $e^{\sigma^2 \tau/2} \, \mathbb{P}(Z > -d_2 - \sigma \sqrt \tau) = e^{\sigma^2 \tau/2} \Phi(d_1)$. With $\mathbb{P}(Z > -d_2) = \Phi(d_2)$ and the factor $e^{-r \tau}$ this is @eq:bsm-formula.
:::

The formula @eq:bsm-formula is the **Black-Scholes formula**, and at $t = 0$ it is @eq:bsm-opening.

::: proposition prop:bsm-parity (Put-call parity)
The prices of the call and the put with the same strike $K$ satisfy $C(t, x) - P(t, x) = x - K e^{-r \tau}$, and
$$ P(t, x) = K e^{-r \tau} \Phi(-d_2) - x \Phi(-d_1) . $$ {#eq:bsm-put}
:::

::: proof
$(x - K)^+ - (K - x)^+ = x - K$ for all $x$, and @eq:bsm-price-function is linear in $h$. For $h(x) = x$ it gives $e^{-r \tau} x \, \mathbb{E} e^Y = x$, since $\mathbb{E} e^{\sigma \sqrt \tau Z} = e^{\sigma^2 \tau/2}$, and for $h = K$ it gives $K e^{-r \tau}$. So $C - P = x - K e^{-r \tau}$, and with $1 - \Phi(d) = \Phi(-d)$ this is @eq:bsm-put.
:::

::: example ex:bsm-numbers (Four prices)
With $S_0 = K = 100$, $T = 1$, $r = 0.05$ and $\sigma = 0.2$ the package `examples/P6/blackscholes` gives the following.

1. The call costs $C = 10.4506$ and the put $P = 5.5735$. Their difference is $4.8771 = 100 - 100 e^{-0.05}$, as @prop:bsm-parity says.
2. The digital call pays $\mathbf{1}\{S_T > K\}$. It is bounded, so @cor:bsm-price prices it at $e^{-rT} \mathbb{Q}(S_T > K) = e^{-rT} \Phi(d_2) = 0.95123 \cdot 0.55962 = 0.5323$, without @thm:bsm-pde, whose $h$ must be continuous.
3. With $r = 0$, $d_1 = 0.1$ and $d_2 = -0.1$, so $C = 100 (\Phi(0.1) - \Phi(-0.1)) = 100 (2 \Phi(0.1) - 1) = 7.9656$.
4. In Bachelier's model of 1900, for $r = 0$, the stock is a Brownian motion without drift under $\mathbb{Q}$: $S_t = S_0 + 20 W_t$. It has the same variance per unit of time as the model above at the start, $\sigma^2 S_0^2 = 400$, and the call at the money costs $\mathbb{E}(20 Z)^+ = 20/\sqrt{2 \pi} = 7.9788$ (@exr:bsm-bachelier). The two prices differ by $0.0132$.
:::

::: check chk:bsm-pde
1. Check that $v(t, x) = x$ and $v(t, x) = e^{-r \tau}$ solve @eq:bsm-pde. Which claims do they price?
2. Use @eq:bsm-put to show that the put price tends to $K e^{-r \tau}$ as $x \to 0$.
:::
