---
title: "Martingales of the Brownian filtration"
---

A variable $F \in L^2(\mathcal{F}_T)$ and its martingale $\mathbb{E}[F \mid \mathcal{F}_t]$ carry the same information, so @thm:mrep-ito is also a statement about martingales. It reaches every martingale, and every continuous local martingale, of the Brownian filtration.

::: theorem thm:mrep-martingale (Martingales are integrals)
Let $M$ be a martingale of $(\mathcal{F}_t)$ with càdlàg paths, or a continuous local martingale of $(\mathcal{F}_t)$. Then $M_0$ is constant almost surely, the paths of $M$ are continuous, and there is a progressive process $H$ with $\int_0^t H_s^2 \, ds < \infty$ for all $t$, almost surely, such that
$$ M_t = M_0 + \int_0^t H_s \, dB_s \quad \text{for all } t \ge 0, \text{ almost surely}. $$ {#eq:mrep-martingale}
The process $H$ is unique up to a set of measure $0$ for $ds \otimes \mathbb{P}$. If $\mathbb{E} M_t^2 < \infty$ for all $t$, then $\mathbb{E} \int_0^t H_s^2 \, ds = \mathbb{E} (M_t - M_0)^2$.
:::

This is the **martingale representation theorem**. By @thm:ctm-cadlag every martingale of $(\mathcal{F}_t)$ has a càdlàg modification, so every martingale of the Brownian filtration has a continuous modification.

::: proof
The variable $M_0$ is measurable for $\mathcal{F}_0$, so it is constant almost surely by @thm:mrep-ito.

Step 1: $\mathbb{E} M_t^2 < \infty$ for all $t$. For each $n \ge 1$, @thm:mrep-ito gives $M_n = M_0 + \int_0^n H^n \, dB$ with $H^n \in L^2(B^n)$, since $\mathbb{E} M_n = M_0$. Both sides are martingales in $t \le n$, so $M_t = \mathbb{E}[M_n \mid \mathcal{F}_t] = M_0 + \int_0^t H^n \, dB$ almost surely for $t \le n$. The same with $n + 1$ at $t = n$ is a second representation of $M_n$, so $H^{n+1} = H^n$ on $[0, n]$ up to a null set, by uniqueness in @thm:mrep-ito. Let $H = H^n$ on $(n - 1, n]$. Then $M_t = M_0 + (H \cdot B)_t$ almost surely for each $t$. Both sides are right-continuous, and they agree at all rational $t$ at once, so they agree for all $t$. The isometry @eq:itoi-isometry gives $\mathbb{E} \int_0^t H^2 \, ds = \mathbb{E} (M_t - M_0)^2$.

Step 2: martingales. Let $M$ be a càdlàg martingale and $T > 0$. Let $F^k = \max(-k, \min(M_T, k))$, and let $M^k_t = \mathbb{E}[F^k \mid \mathcal{F}_t]$. By @thm:ctm-cadlag and Step 1 we may take each $M^k$ continuous. The process $\lvert M^k - M \rvert$ is a right-continuous submartingale, and Doob's inequality (@prop:ctm-doob) gives, for $\lambda > 0$,
$$ \mathbb{P} \Big( \sup_{t \le T} \lvert M^k_t - M_t \rvert \ge \lambda \Big) \le \frac{\mathbb{E} \lvert F^k - M_T \rvert}{\lambda} , $$
which tends to $0$ as $k \to \infty$ by dominated convergence. Choose $k_j$ with probability at most $2^{-j}$ for $\lambda = 2^{-j}$. By the lemma of Borel and Cantelli, $\sup_{t \le T} \lvert M^{k_j}_t - M_t \rvert \to 0$ almost surely. A uniform limit of continuous functions is continuous, so the paths of $M$ are continuous on $[0, T]$, for every $T$. Then $M$ is a continuous local martingale, and Step 3 applies.

Step 3: continuous local martingales. Let $(T_n)$ localize $M$, let $\tau_n = \inf \{ t : \lvert M_t - M_0 \rvert \ge n \}$ and $\sigma_n = T_n \wedge \tau_n$. Then $\sigma_n \uparrow \infty$, and $N^n = M^{\sigma_n} - M_0$ is a martingale bounded by $n$. By Step 1, $N^n = K^n \cdot B$ with $\mathbb{E} \int_0^t (K^n)^2 \, ds < \infty$ for all $t$. By @prop:itoi-stopping, $(N^{n+1})^{\sigma_n} = (K^{n+1} \mathbf{1}_{[0, \sigma_n]}) \cdot B$, and this is $N^n$. So $K^{n+1} \mathbf{1}_{[0, \sigma_n]} = K^n$ by uniqueness, and in the same way $K^n \mathbf{1}_{[0, \sigma_n]} = K^n$. Let $H = K^n$ on $(\sigma_{n-1}, \sigma_n]$, with $\sigma_0 = 0$ and $H_0 = K^1_0$. Then $H \mathbf{1}_{[0, \sigma_n]} = K^n$, so $\int_0^t H^2 \, ds < \infty$ for all $t$, and the integral of @eq:itoi-localization has $(H \cdot B)^{\sigma_n} = K^n \cdot B = M^{\sigma_n} - M_0$ for every $n$. This is @eq:mrep-martingale. If $H'$ is a second integrand, then $(H - H') \cdot B = 0$, and its bracket $\int_0^t (H_s - H'_s)^2 \, ds$ is $0$ for all $t$.
:::

The theorem gives integrands but no formula for them. For a function of $B_1$ the best guess is often explicit, and then Itô's formula gives the integrand, as in Section 8.1.

::: example ex:mrep-digital (The sign of $B_1$)
Let $F = \mathbf{1}_{\{B_1 > 0\}}$. For $t < 1$ write $B_1 = B_t + W$ as in Section 8.1. Then $M_t = \mathbb{E}[F \mid \mathcal{F}_t] = \mathbb{P}(W > -x)$ at $x = B_t$, that is,
$$ M_t = \Phi \Big( \frac{B_t}{\sqrt{1 - t}} \Big) \qquad (0 \le t < 1) . $$
The function $u(t, x) = \Phi(x/\sqrt{1 - t})$ solves @eq:itof-backward-heat on $[0, 1) \times \mathbb{R}$: with $z = x/\sqrt{1 - t}$, $\partial_t u = z \varphi(z)/(2 (1 - t))$ and $\frac12 \partial_{xx} u = -z \varphi(z)/(2 (1 - t))$. Itô's formula with time (@cor:itof-time) on $[0, t]$ gives
$$ M_t = \frac12 + \int_0^t H_s \, dB_s , \qquad H_s = \frac{1}{\sqrt{1 - s}} \, \varphi \Big( \frac{B_s}{\sqrt{1 - s}} \Big) . $$ {#eq:mrep-digital}
As $t \uparrow 1$, $M_t \to F$ almost surely, since $B_1 \ne 0$ almost surely, and in $L^2$, since $0 \le M_t \le 1$. By monotone convergence and the isometry, $\mathbb{E} \int_0^1 H_s^2 \, ds = \lim_t \mathbb{E} (M_t - \frac12)^2 = \mathbb{E} (F - \frac12)^2 = \frac14$. So $H \in L^2(B^1)$, and $F = \frac12 + \int_0^1 H \, dB$ is the representation of @thm:mrep-ito. @fig:mrep-martingale shows $M$ on six paths.
:::

::: figure fig:mrep-martingale {fig=p6-mrep-martingale width=0.95 panels=2}
(a) Six paths of $B$ on $[0, 1]$ from the seed $81$; four end above $0$ and two below. (b) The martingale $M_t = \Phi(B_t/\sqrt{1 - t})$ of @ex:mrep-digital on each path. Each curve starts at $\frac12$ and is pushed to $1$ or to $0$ as $t \to 1$, by the sign of $B_1$.
:::

The integrand is large only late and near $0$. At $B_t = 0$ it is $1/\sqrt{2 \pi (1 - t)}$, which is $1.2616$ at $t = 0.9$, $3.9894$ at $t = 0.99$ and $12.6157$ at $t = 0.999$. Its mean square stays integrable. Since $\mathbb{E} e^{-B_t^2/(1 - t)} = (1 + 2t/(1 - t))^{-1/2} = \sqrt{(1 - t)/(1 + t)}$,
$$ \mathbb{E} H_t^2 = \frac{1}{2 \pi (1 - t)} \, \mathbb{E} e^{-B_t^2/(1 - t)} = \frac{1}{2 \pi \sqrt{1 - t^2}} , $$
and $\int_0^1 dt / (2 \pi \sqrt{1 - t^2}) = \frac{1}{2\pi} \cdot \frac{\pi}{2} = \frac14$, as found above. With $200000$ values of $B_t$ from the seed $181$, the package gives $\mathbb{E} H_t^2 = 0.16683$ at $t = 0.3$, against $0.16684$, and $0.26539$ at $t = 0.8$, against $0.26526$ (@fig:mrep-digital).

::: figure fig:mrep-digital {fig=p6-mrep-digital width=0.95 panels=2}
(a) The integrand $\varphi(x/\sqrt{1 - t})/\sqrt{1 - t}$ of @eq:mrep-digital as a function of the position $x$, for $t = 0.5$, $0.9$ and $0.99$: a bump at $0$ that grows taller and thinner. (b) Its mean square $\mathbb{E} H_t^2 = 1/(2 \pi \sqrt{1 - t^2})$, which blows up at $t = 1$ but has the area $\frac14 = \operatorname{Var} F$ under it.
:::

::: check chk:mrep-martingales
1. Step 2 of the proof uses that $M$ has right-continuous paths. Why, and why does the theorem still say something about a martingale that is only given up to modification?
2. Find $H$ in @eq:mrep-martingale for $M_t = B_t^2 - t$ and for $M_t = \exp(\theta B_t - \theta^2 t/2)$.
:::
