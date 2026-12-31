---
title: Scaling in high dimension
---

The opening example showed that the step of random walk Metropolis must be neither too short nor too long. In dimension $d$ we can compute the answer. Let $\pi = N(0, I_d)$ and propose $Y = x + (\ell / \sqrt{d}) Z$, with $Z \sim N(0, I_d)$ and a scaled step $\ell > 0$. Let $a_d(\ell) = \mathbb{E}[\alpha(X, Y)]$ with $X \sim \pi$, the mean acceptance rate of the stationary chain.

::: proposition prop:mhgs-gaussian-acceptance (The acceptance rate in high dimension) {lean="none: Mathlib has no Metropolis-Hastings kernel"}
Let $R \sim \chi^2_d$. For all $d \ge 1$ and $\ell > 0$,
$$ \begin{aligned} a_d(\ell) &= \mathbb{E}\Bigl[ 2 \Phi\Bigl( -\frac{\ell}{2} \sqrt{R / d} \Bigr) \Bigr] , \\ \bigl| a_d(\ell) - 2 \Phi(-\ell / 2) \bigr| &\le \frac{\ell}{\sqrt{\pi d}} . \end{aligned} $$ {#eq:mhgs-acceptance-limit}
In particular $a_d(\ell) \to 2 \Phi(-\ell / 2)$ as $d \to \infty$.
:::

::: proof
*A Gaussian identity.* Let $W \sim N(-v/2, v)$ with $v > 0$. We claim that $\mathbb{E} \min(1, e^W) = 2 \Phi(-\sqrt{v}/2)$. First, $\mathbb{P}(W > 0) = \Phi(-\sqrt{v}/2)$. Next, $e^w$ times the density of $W$ is
$$ \frac{1}{\sqrt{2 \pi v}} \exp\Bigl( w - \frac{(w + v/2)^2}{2v} \Bigr) = \frac{1}{\sqrt{2 \pi v}} \exp\Bigl( -\frac{(w - v/2)^2}{2v} \Bigr) , $$
the density of $N(v/2, v)$. So $\mathbb{E}[e^W ; W \le 0]$ is the mass of $(-\infty, 0]$ under $N(v/2, v)$, which is $\Phi(-\sqrt{v}/2)$. The sum is $2 \Phi(-\sqrt{v}/2)$.

*The acceptance rate.* Let $h = \ell / \sqrt{d}$. The proposal is symmetric, so $\alpha(X, Y) = \min(1, e^{W})$ with
$$ W = \log \frac{\pi(Y)}{\pi(X)} = \frac{|X|^2 - |X + hZ|^2}{2} = -h \langle X, Z \rangle - \frac{h^2 |Z|^2}{2} . $$
Given $Z$, the variable $\langle X, Z \rangle$ is $N(0, |Z|^2)$, since $X$ and $Z$ are independent. So given $Z$, $W \sim N(-v/2, v)$ with $v = h^2 |Z|^2 = \ell^2 R / d$ and $R = |Z|^2 \sim \chi^2_d$. The identity and the tower rule give the first claim, since $R > 0$ almost surely.

*The bound.* The function $s \mapsto 2 \Phi(-\ell s / 2)$ has a derivative of absolute value at most $\ell / \sqrt{2 \pi}$. For $s \ge 0$, $|\sqrt{s} - 1| = |s - 1| / (\sqrt{s} + 1) \le |s - 1|$. Since $\mathbb{E} R = d$ and $\operatorname{Var} R = 2d$, the Cauchy-Schwarz inequality gives
$$ \bigl| a_d(\ell) - 2 \Phi(-\ell / 2) \bigr| \le \frac{\ell}{\sqrt{2 \pi}} \, \mathbb{E} \Bigl| \frac{R}{d} - 1 \Bigr| \le \frac{\ell}{\sqrt{2 \pi}} \sqrt{\frac{2}{d}} = \frac{\ell}{\sqrt{\pi d}} . $$
:::

The program computes $a_d(\ell)$ by quadrature against the $\chi^2_d$ density.

| $\ell$ | $2\Phi(-\ell/2)$ | $d = 1$ | $d = 10$ | $d = 100$ | $d = 1000$ | $\ell / \sqrt{1000 \pi}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | $0.6171$ | $0.7048$ | $0.6279$ | $0.6182$ | $0.6172$ | $0.0178$ |
| $2.38$ | $0.2340$ | $0.4449$ | $0.2615$ | $0.2369$ | $0.2343$ | $0.0425$ |
| $4$ | $0.0455$ | $0.2952$ | $0.0734$ | $0.0482$ | $0.0458$ | $0.0714$ |

The true error is far below the bound. A chain of $20000$ steps in dimension $1000$ with $\ell = 2.38$, started from a draw of $\pi$ with the seed $(2026, 78)$, accepts $0.240$ of its proposals, with a standard error of $0.0031$ by batch means.

## The diffusion limit

The step $\ell / \sqrt{d}$ moves each coordinate by about $\ell / \sqrt{d}$, so a coordinate needs about $d$ steps to cross the bulk of $\pi$. Roberts, Gelman and Gilks made this precise.

::: theorem thm:mhgs-optimal-scaling (Optimal scaling) {lean="none: stated without proof; Mathlib has no diffusion limits"}
Let $f$ be a positive $C^2$ density on $\mathbb{R}$ with $f'/f$ Lipschitz, $\mathbb{E}_f[(f'/f)^8] < \infty$ and $\mathbb{E}_f[(f''/f)^4] < \infty$. Let $\pi_d = f^{\otimes d}$, and run random walk Metropolis with the proposal $N(x, \ell^2/(d - 1) \, I_d)$ from a draw of $\pi_d$. Let $U^d_t$ be the first coordinate after $\lfloor d t \rfloor$ steps. Then $U^d$ converges weakly, as $d \to \infty$, to the Langevin diffusion
$$ \begin{aligned} dU_t &= \sqrt{h(\ell)} \, dB_t + h(\ell) \frac{f'(U_t)}{2 f(U_t)} \, dt , \\ h(\ell) &= 2 \ell^2 \Phi\Bigl( -\frac{\ell \sqrt{I}}{2} \Bigr) , \qquad I = \mathbb{E}_f \bigl[ (f'/f)^2 \bigr] . \end{aligned} $$
Here $B$ is a Brownian motion and $U_0 \sim f$. The mean acceptance rate tends to $a(\ell) = 2 \Phi(-\ell \sqrt{I} / 2)$.
:::

This is Theorem 1.1 and Corollary 1.2 of [@roberts1997]; we do not prove it here. The limit runs at the speed $h(\ell)$: in time $t$ it does what the diffusion with $h = 1$ does in time $h(\ell) t$. So the best $\ell$ maximizes $h$. For $f = N(0, 1)$, $I = 1$, and the acceptance limit agrees with @prop:mhgs-gaussian-acceptance. Golden section search gives the maximum at $\hat\ell = 2.381$, with $a(\hat\ell) = 0.2338$ and $h(\hat\ell) = 1.3257$. For a general $f$, let $m = \ell \sqrt{I}$. Then $I h(\ell) = m^2 \cdot 2 \Phi(-m/2)$ and $a(\ell) = 2 \Phi(-m/2)$ do not depend on $f$, so the best acceptance rate is $0.234$ for every such $f$.

::: figure fig:mhgs-scaling {fig=c13-mhgs-scaling width=0.8}
The speed $h = \ell^2 \cdot 2\Phi(-\ell/2)$ of the diffusion limit against the acceptance rate $a = 2\Phi(-\ell/2)$, for $\ell$ from $0$ to $8$. Short steps are almost all accepted but move little; long steps are almost all rejected. The best rate is $0.234$.
:::

The rule "tune the step until about a quarter of the proposals are accepted" comes from this theorem. It is a guide, not a law: the theorem needs a product target, and the best rate differs for other targets and other proposals. In practice one tunes the step during a first run and then fixes it. The chain after this point is a plain Metropolis chain, and all results of this chapter hold for it. *Adaptive* MCMC keeps changing the step with the past of the path. The process is then no longer a Markov chain, and it needs other conditions to converge to $\pi$; this book does not treat them.

::: check chk:mhgs-scaling

1. Show that $a_d(\ell) \to 1$ as $\ell \to 0$ and $a_d(\ell) \to 0$ as $\ell \to \infty$, for fixed $d$.
2. A chain in dimension $d = 1000$ accepts $0.62$ of its proposals. Should the step grow or shrink, and by about what factor?
:::
