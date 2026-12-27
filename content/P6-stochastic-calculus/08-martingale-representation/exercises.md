---
title: Exercises
---

::: exercise exr:mrep-square {level=1}
Find $\mathbb{E}[B_1^2 \mid \mathcal{F}_s]$ and derive $B_1^2 = 1 + \int_0^1 2 B_s \, dB_s$ by the method of Section 8.1. Check the isometry: compute $\mathbb{E} \int_0^1 (2 B_s)^2 \, ds$ and $\operatorname{Var} B_1^2$.
:::

::: exercise exr:mrep-exp-integrand {level=1}
Find the integrand of $e^{B_1}$ in @eq:mrep-ito from $\mathbb{E}[e^{B_1} \mid \mathcal{F}_s]$ and Itô's formula with time, without @eq:mrep-exponential. Then do the same for $e^{\theta B_T}$ with a real $\theta$ and $T > 0$.
:::

::: exercise exr:mrep-second-chaos {level=1}
Let $f$ be a symmetric elementary function of order $2$ as in @eq:mrep-elementary. Show from the definition that $\mathbb{E} I_2(f)^2 = 2 \lVert f \rVert^2$. For disjoint intervals $A, C \subseteq [0, 1]$, find $I_2(\mathbf{1}_{A \times C} + \mathbf{1}_{C \times A})$, and show that $I_2(\mathbf{1}_{[0, 1]^2}) = B_1^2 - 1$ by letting the mesh tend to $0$.
:::

::: exercise exr:mrep-hermite-four {level=1}
Find $\mathrm{He}_4$ from @eq:mrep-hermite-recurrence, check that $\mathbb{E} \mathrm{He}_4(B_1)^2 = 24$ with the moments $\mathbb{E} B_1^{2k} = (2k - 1)!!$, and show that the zeros of $\mathrm{He}_4$ are $\pm \sqrt{3 \pm \sqrt 6}$.
:::

::: exercise exr:mrep-fourth {level=2}
Find the integrand of $B_1^4$ in @eq:mrep-ito, and check the isometry.
:::

::: exercise exr:mrep-digital-level {level=2}
Let $a \in \mathbb{R}$ and $F = \mathbf{1}_{\{B_1 > a\}}$. Find the martingale $\mathbb{E}[F \mid \mathcal{F}_t]$ and the integrand $H$ in @eq:mrep-ito. Show that $\mathbb{E} \int_0^1 H_t^2 \, dt = \Phi(a)(1 - \Phi(a))$ without computing the integral over $t$.
:::

::: exercise exr:mrep-time-integral {level=2}
Show that $\int_0^1 B_s \, ds = \int_0^1 (1 - s) \, dB_s$ by the formula of Clark and Ocone: apply @thm:mrep-clark-ocone to the Riemann sums $F_m = \frac1m \sum_{k=1}^m B_{k/m}$ and let $m \to \infty$. Check the variance $\frac13$.
:::

::: exercise exr:mrep-exp-chaos-theta {level=2}
Let $T > 0$ and $\theta \in \mathbb{R}$. Find the chaos expansion of $e^{\theta B_T - \theta^2 T/2}$: the functions $f_n$, the variance of each chaos, and the sum of the variances. For $\theta = T = 1$ this is @ex:mrep-exp-chaos.
:::

::: exercise exr:mrep-orthogonal {level=2}
Let $f$ and $g$ be step functions on $[0, T]$, $X = \int f \, dB$ and $Y = \int g \, dB$, with $V_t = \int_0^t f^2 \, ds$, $W_t = \int_0^t g^2 \, ds$ and $C_t = \int_0^t f g \, ds$. Use the second equality of @eq:mrep-hermite and the isometry to show, by induction on $n + m$, that
$$ \mathbb{E} H_n(V_t, X_t) H_m(W_t, Y_t) = \delta_{n m} \, n! \, C_t^n . $$
So the chaoses of different orders are orthogonal, without the elementary sums of @def:mrep-multiple-integral.
:::

::: exercise exr:mrep-cadlag-local {level=2}
Show that every local martingale of $(\mathcal{F}_t)$ with càdlàg paths is continuous. Deduce that there is no Poisson process $N$ of rate $1$ for $(\mathcal{F}_t)$, that is, no adapted process whose increments $N_t - N_s$ are independent of $\mathcal{F}_s$ with the Poisson law of mean $t - s$.
:::

::: exercise exr:mrep-two-times {level=2}
Let $0 < s < t$ and $f \in C^1(\mathbb{R}^2)$ with the growth bound of @def:mrep-malliavin. Write the formula of Clark and Ocone for $F = f(B_s, B_t)$ with the function $v$ of its proof. For $F = B_s B_t$, show that $F = s + \int_0^s 2 B_r \, dB_r + \int_s^t B_s \, dB_r$.
:::

::: exercise exr:mrep-coin {level=2}
In @ex:mrep-larger, show that every $F \in L^2(\mathcal{G}_2)$ is $F = F_1 + \xi F_2$ with $F_1, F_2 \in L^2(\mathcal{F}_2)$, and find the representation of $F$ as a constant plus an integral against $B$ plus a multiple of $\xi$. Show that $\tau = 1$ on $\{ \xi = 1 \}$ and $\tau = \infty$ on $\{ \xi = -1 \}$ is a stopping time of $(\mathcal{G}_t)$ that is not predictable.
:::

::: exercise exr:mrep-maximum {level=3}
Let $S_t = \max_{u \le t} B_u$. By the reflection principle, $\mathbb{P}(\max_{u \le r} W_u > y) = 2 \mathbb{P}(W_r > y)$ for a Brownian motion $W$ and $y \ge 0$. Show that
$$ \mathbb{E}[S_1 \mid \mathcal{F}_t] = S_t + \int_{S_t - B_t}^\infty 2 \Big( 1 - \Phi \Big( \frac{y}{\sqrt{1 - t}} \Big) \Big) \, dy , $$
and that the integrand of $S_1$ in @eq:mrep-ito is $H_t = 2 (1 - \Phi((S_t - B_t)/\sqrt{1 - t}))$. Why does the increasing process $S$ leave no term?
:::

::: exercise exr:mrep-cube-chaos {level=3}
Find the chaos expansions of $B_1^3$ and $B_1^4$ on $[0, 1]$, and check $\mathbb{E} B_1^6 = 15$ and $\operatorname{Var} B_1^4 = 96$ against @eq:mrep-chaos. Recover the integrand of @eq:mrep-cube from the expansion of $B_1^3$.
:::

::: exercise exr:mrep-product-rule {level=3}
Let $F$ and $G$ be cylindrical variables. Show that $F G$ is cylindrical and $D_t(F G) = F D_t G + G D_t F$. For $\psi \in C^1(\mathbb{R})$ with $\lvert \psi \rvert + \lvert \psi' \rvert \le C e^{C \lvert x \rvert}$ and $F = f(B_{t_1}, \dots, B_{t_n})$ with bounded $\nabla f$, show that $\psi(F)$ is cylindrical with $D_t \psi(F) = \psi'(F) D_t F$.
:::

::: exercise exr:mrep-ou {level=4}
For $F = g(B_1)$ with $g$ of polynomial growth and $u \ge 0$, let $P_u F = \int_{\mathbb{R}} g(e^{-u} B_1 + \sqrt{1 - e^{-2u}} \, y) \, \varphi(y) \, dy$, the semigroup of Ornstein and Uhlenbeck. Show that $P_u \mathrm{He}_n(B_1) = e^{-n u} \mathrm{He}_n(B_1)$, with the generating function of the Hermite polynomials. Then let $B'$ be a Brownian motion independent of $B$, and for $F = \exp(X_T - V_T/2)$ with $X = \int f \, dB$ for a step function $f$, let $P_u F$ be the mean over $B'$ of $F$ computed from the path $e^{-u} B + \sqrt{1 - e^{-2u}} \, B'$ in place of $B$. Show that $P_u F = \sum_n e^{-n u} I_n(f^{\otimes n})/n!$, so that $P_u$ multiplies the chaos of order $n$ by $e^{-n u}$.
:::

::: exercise exr:mrep-compute {level=2 compute=true}
The expansion of @ex:mrep-exp-chaos cut after the order $n$ has the error $(\sum_{k > n} 1/k!)^{1/2}$ in $L^2$. Estimate this error with `CutError` from $10^6$ values of $B_1$, for $n = 2$, $4$ and $8$, and compare. Which values of $B_1$ carry the error, and what does that mean for the simulation at $n = 8$?
:::

::: exercise exr:mrep-hermite-lean {level=2 lean=true}
Mathlib's `Polynomial.hermite n` is the Hermite polynomial of probability $\mathrm{He}_n$. Prove in Lean with Mathlib that `Polynomial.hermite 3 = X ^ 3 - 3 * X`.
:::

## Talk about it

- @thm:mrep-ito gives an integrand for every $F$, but the proof gives no way to find it. Which proofs in this chapter construct the integrand, and which only show that it exists?
- In a market driven by one Brownian motion, a claim $F$ that is a constant plus an integral can be copied by trading. What does @ex:mrep-larger say about a claim on an event that the price does not see?
- The chaos expansion is an orthogonal expansion like a Fourier series. What plays the role of the frequency, and why do smooth functionals have fast decaying chaoses?
- Project: use `Conditional` in `examples/P6/representation` to estimate the integrand of the formula of Clark and Ocone for $F = \cos(B_1)$ along one path, and compare its left sums with $\cos(B_1) - e^{-1/2}$.
