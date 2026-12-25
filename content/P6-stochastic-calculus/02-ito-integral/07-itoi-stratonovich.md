---
title: "The Stratonovich integral"
---

Section 2.1 found that the midpoint sums of $\int B \, dB$ tend to $B_t^2/2$, the value of ordinary calculus. The Stratonovich integral takes this choice for all semimartingales. It is not a martingale, but it obeys the ordinary chain rule, and it is the limit of ordinary integrals along smooth approximations of the path.

::: definition def:itoi-stratonovich (Stratonovich integral)
Let $X$ and $Y$ be continuous semimartingales. The **Stratonovich integral** of $X$ against $Y$ is
$$ \int_0^t X_s \circ dY_s = \int_0^t X_s \, dY_s + \frac12 \langle X, Y \rangle_t , $$ {#eq:itoi-stratonovich}
where $\langle X, Y \rangle$ is the covariation of the martingale parts (@thm:qvs-semimartingale-bracket). In differentials, $X \circ dY = X \, dY + \frac12 \, d\langle X, Y \rangle$.
:::

::: proposition prop:itoi-stratonovich-sums (Trapezoid sums)
Let $X$ and $Y$ be continuous semimartingales. For partitions of $[0, t]$ whose mesh tends to $0$,
$$ \sum_{k=0}^{n-1} \frac{X_{t_k} + X_{t_{k+1}}}{2} (Y_{t_{k+1}} - Y_{t_k}) \to \int_0^t X_s \circ dY_s \quad \text{in probability}. $$
:::

::: proof
Each term is $X_{t_k} (Y_{t_{k+1}} - Y_{t_k}) + \frac12 (X_{t_{k+1}} - X_{t_k})(Y_{t_{k+1}} - Y_{t_k})$. The sum of the first parts tends to $\int_0^t X \, dY$ by @prop:itoi-riemann, and the sum of the second parts tends to $\frac12 \langle X, Y \rangle_t$ by @thm:qvs-semimartingale-bracket.
:::

For $X = Y = B$, the trapezoid sums telescope: $\frac12 (B_{t_k} + B_{t_{k+1}})(B_{t_{k+1}} - B_{t_k}) = \frac12 (B_{t_{k+1}}^2 - B_{t_k}^2)$. So every trapezoid sum equals $B_t^2/2$, and
$$ \int_0^t B_s \circ dB_s = \frac{B_t^2}{2} , $$ {#eq:itoi-stratonovich-bb}
in agreement with the midpoint sums of Section 2.1 and with @exr:itoi-strat-bb. If $X$ or $Y$ has finite variation, then $\langle X, Y \rangle = 0$ and the two integrals agree. So the difference between Itô and Stratonovich appears only when both processes have a martingale part.

The trapezoid sum is the mean $(L_n + R_n)/2$ of the left and right sums of Section 2.1. On the path of @ex:itoi-three-sums it is $B_1^2/2 = 0.0014$ for every $n$, while the midpoint sums are $-0.0719$, $-0.0779$ and $0.0216$ for $n = 10$, $100$ and $1000$. Both kinds of sums tend to $B_1^2/2$, but the midpoint sums carry the random errors of the three parts in the decomposition of Section 2.1, and the trapezoid sums have none. For a general $X$ the trapezoid sums are not exact, and @prop:itoi-stratonovich-sums gives only their limit.

The two integrals answer different needs. The Itô integral of a bounded process against $B$ is a martingale, and its second moment is given by the isometry; the Stratonovich integral has neither property, since $\mathbb{E} \int_0^t B \circ dB = t/2$. In exchange, Chapter 3 shows that the Stratonovich integral obeys the chain rule $f(Y_t) = f(Y_0) + \int_0^t f'(Y_s) \circ dY_s$ without a second order term, and the next theorem shows that it is what smooth approximations of $B$ give.

Let $B^n$ be the polygon that interpolates $B$ at the dyadic points $k 2^{-n}$. It has finite variation, so for a continuous $f$ the integral $\int_0^t f(B^n_s) \, dB^n_s$ is an ordinary one, and for $f = F'$ it equals $F(B^n_t) - F(0)$. As $n \to \infty$ this tends to $F(B_t) - F(0)$, which is $\int_0^t f(B_s) \circ dB_s$ by the chain rule of Chapter 3 when $f \in C^2$. For $f(x) = x$ this is @eq:itoi-stratonovich-bb, since $(B^n_t)^2/2 \to B_t^2/2$. The same holds for differential equations.

::: theorem thm:itoi-wong-zakai (Wong-Zakai theorem, stated)
Let $b$ and $\sigma$ be functions on $\mathbb{R}$ with bounded continuous derivatives of order $1$ and $2$, and let $\sigma$ be bounded. Let $x^n$ solve the ordinary equation $\frac{d}{dt} x^n_t = b(x^n_t) + \sigma(x^n_t) \frac{d}{dt} B^n_t$ with $x^n_0 = x$. Then $\sup_{t \le T} |x^n_t - X_t| \to 0$ in probability for every $T$, where $X$ solves the Stratonovich equation
$$ X_t = x + \int_0^t b(X_s) \, ds + \int_0^t \sigma(X_s) \circ dB_s . $$ {#eq:itoi-wong-zakai}
The source is [@wongzakai1965]; the form stated here is in [@ikedawatanabe1989, Chapter VI, Section 7].
:::

Wong and Zakai proved this result, the **Wong-Zakai theorem**, in 1965. This chapter does not prove it: the meaning of a solution of @eq:itoi-wong-zakai and its existence come in Chapter 5. In Itô form, $\sigma(X) \circ dB = \sigma(X) \, dB + \frac12 \sigma'(X) \sigma(X) \, dt$, since $\langle \sigma(X), B \rangle = \int \sigma'(X) \sigma(X) \, ds$ by Chapter 3. So a model with smooth noise, solved in the Itô sense, needs the drift correction $\frac12 \sigma \sigma'$. For $\sigma(x) = x$ and $b = 0$ the theorem does not apply, since $\sigma$ is not bounded, but the solutions are explicit and show the same thing. The solution $x^n_t = x e^{B^n_t}$ tends to the Stratonovich solution $x e^{B_t}$, not to the solution $x e^{B_t - t/2}$ of the Itô equation $dX = X \, dB$ (@fig:itoi-wong-zakai).

::: figure fig:itoi-wong-zakai {fig=p6-itoi-wong-zakai width=0.95}
(a) A Brownian path on $[0, 1]$ and its polygons $B^n$ at $4$ and $16$ equal steps. (b) The solutions $e^{B^n_t}$ of $\frac{d}{dt} x = x \frac{d}{dt} B^n$ from $1$, their limit $e^{B_t}$, and the Itô solution $e^{B_t - t/2}$ (dashed).
:::

::: check chk:itoi-stratonovich
1. Compute $\int_0^t s \circ dB_s - \int_0^t s \, dB_s$.
2. On a path with $B_1 = 2$, find $\int_0^1 B \circ dB$ and $\int_0^1 B \, dB$.
:::
