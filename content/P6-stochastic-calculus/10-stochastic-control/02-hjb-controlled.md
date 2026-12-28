---
title: "Controlled diffusions and the value function"
---

The control takes values in a closed set $U \subseteq \mathbb{R}^k$, the control set. The coefficients $b : \mathbb{R}^n \times U \to \mathbb{R}^n$ and $\sigma : \mathbb{R}^n \times U \to \mathbb{R}^{n \times m}$ are continuous. For every $M > 0$ there is a constant $K_M$ such that for all $x, y \in \mathbb{R}^n$ and all $u \in U$ with $\lvert u \rvert \le M$
$$ \lvert b(x, u) - b(y, u) \rvert + \lvert \sigma(x, u) - \sigma(y, u) \rvert \le K_M \lvert x - y \rvert , \qquad \lvert b(x, u) \rvert + \lvert \sigma(x, u) \rvert \le K_M (1 + \lvert x \rvert) . $$ {#eq:hjb-lipschitz}
This is @eq:ssde-lipschitz for each bounded part of $U$. The wealth @eq:hjb-wealth has $b(x, \pi) = x (r + \pi(\mu - r))$ and $\sigma(x, \pi) = x \pi \sigma$, and it satisfies @eq:hjb-lipschitz with $U = \mathbb{R}$, although no single constant works for all $\pi$.

::: definition def:hjb-controlled-diffusion (Controlled diffusion)
Let $0 \le t < T$ and $x \in \mathbb{R}^n$. A *control* on $[t, T]$ is a progressive process $u = (u_s)_{t \le s \le T}$ with values in $U$. The **controlled diffusion** from $(t, x)$ is the solution of
$$ X_s = x + \int_t^s b(X_r, u_r) \, dr + \int_t^s \sigma(X_r, u_r) \, dB_r \qquad (t \le s \le T) . $$ {#eq:hjb-state}
The control is *admissible* from $(t, x)$ if @eq:hjb-state has a strong solution $X = X^{t, x, u}$, unique up to indistinguishability, with $\mathbb{E} \sup_{t \le s \le T} \lvert X_s \rvert^p < \infty$ for every $p \ge 1$. A *Markov control* is a Borel function $\alpha : [0, T] \times \mathbb{R}^n \to U$. It acts by the feedback $u_s = \alpha(s, X_s)$, where $X$ solves @eq:hjb-state with $u_r$ replaced by $\alpha(r, X_r)$.
:::

A Markov control looks only at the present state. A general control may use the whole past of $B$. The investor of Section 10.1 used the constant Markov control $\alpha = 0.75$.

The costs are continuous functions $f : \mathbb{R}^n \times U \to \mathbb{R}$, the running cost, and $g : \mathbb{R}^n \to \mathbb{R}$, the final cost. For an admissible control $u$ from $(t, x)$ with $\mathbb{E} \int_t^T \lvert f(X_s, u_s) \rvert \, ds + \mathbb{E} \lvert g(X_T) \rvert < \infty$, a control *of finite cost*, put
$$ J(t, x; u) = \mathbb{E} \Big[ \int_t^T f(X_s, u_s) \, ds + g(X_T) \Big] , \qquad X = X^{t, x, u} . $$ {#eq:hjb-cost}

::: definition def:hjb-value-function (Value function)
The **value function** of the problem is
$$ v(t, x) = \inf \{ J(t, x; u) : u \text{ admissible from } (t, x) \text{ and of finite cost} \} \qquad (0 \le t < T), $$
and $v(T, x) = g(x)$. A control with $J(t, x; u) = v(t, x)$ is *optimal* from $(t, x)$.
:::

The value may be $-\infty$, and an optimal control may fail to exist. In the examples of this chapter the value is finite and an optimal Markov control exists. @fig:hjb-controlled shows one equation under two controls.

::: figure fig:hjb-controlled {fig=p6-hjb-controlled width=0.75}
The controlled equation $dX = u \, dt + 0.5 \, dB$ from $X_0 = 1$ on $[0, 2]$, driven by three Brownian paths. Each path is drawn under the constant control $u = 0.5$ (solid) and under the Markov control $\alpha(s, x) = -x$ (dashed), with the same noise. The constant control pushes the state up. The Markov control pulls it back to $0$.
:::

The next result gives the admissible controls that we use.

::: proposition prop:hjb-state (The state equation)
Assume @eq:hjb-lipschitz, and let $0 \le t < T$ and $x \in \mathbb{R}^n$.

1. A bounded control is admissible from $(t, x)$. For $p \ge 2$ and $M > 0$ there is a constant $C$ such that $\mathbb{E} \sup_{t \le s \le T} \lvert X^{t, x, u}_s \rvert^p \le C (1 + \lvert x \rvert^p)$ for all controls with $\lvert u \rvert \le M$.
2. Let $\alpha$ be a Markov control such that the coefficients $(s, y) \mapsto b(y, \alpha(s, y))$ and $(s, y) \mapsto \sigma(y, \alpha(s, y))$ satisfy @eq:ssde-lipschitz. Then the feedback equation has a strong solution from $(t, x)$, unique up to indistinguishability, with $\mathbb{E} \sup_{t \le s \le T} \lvert X_s \rvert^p < \infty$ for every $p$. So the control $u_s = \alpha(s, X_s)$ is admissible.
:::

::: proof
The process $B'_r = B_{t + r} - B_t$ is a Brownian motion for the filtration $(\mathcal{F}_{t + r})_{r \ge 0}$, which satisfies the usual conditions. With $X'_r = X_{t + r}$ and $u'_r = u_{t + r}$, @eq:hjb-state becomes an equation on $[0, T - t]$ that starts at the time $0$. So we may take $t = 0$. For $p \ge 1$ the moments follow from those for $p \ge 2$ by the inequality of Jensen (@prop:lsp-jensen).

(2) The coefficients of the feedback equation are deterministic, Borel and satisfy @eq:ssde-lipschitz. So @thm:ssde-existence gives the strong solution and pathwise uniqueness, and @prop:ssde-moments (1) gives the moments.

(1) Let $\lvert u \rvert \le M$ and $K = K_M$. Put $\beta(s, \omega, y) = b(y, u_s(\omega))$ and $\Sigma(s, \omega, y) = \sigma(y, u_s(\omega))$. For a continuous adapted process $Y$, the processes $\beta(s, Y_s) = b(Y_s, u_s)$ and $\Sigma(s, Y_s)$ are progressive, since $(Y, u)$ is progressive and $b$ and $\sigma$ are continuous. For every $s$ and $\omega$, @eq:hjb-lipschitz gives
$$ \lvert \beta(s, y) - \beta(s, y') \rvert + \lvert \Sigma(s, y) - \Sigma(s, y') \rvert \le K \lvert y - y' \rvert , \qquad \lvert \beta(s, y) \rvert + \lvert \Sigma(s, y) \rvert \le K (1 + \lvert y \rvert) . $$
Now read the proofs of @thm:ssde-existence and @prop:ssde-moments (1) with $\beta$ and $\Sigma$ in the place of $b$ and $\sigma$. They use the coefficients only through these two bounds, applied at a fixed time and a fixed $\omega$ inside the integrals, and through the progressive measurability of the integrands. Step 1 gives the contraction estimate @eq:ssde-contraction with $L = 2 K^2 (T + 4)$, by the inequality of Cauchy and Schwarz for the drift and by Doob's inequality @eq:ctm-doob-lp with the isometry for the noise. Step 2 gives a solution as the limit of the Picard iterates. Step 3 gives pathwise uniqueness by Grönwall's lemma (@lem:ssde-gronwall) after a localization. The proof of the moments uses the growth bound and Grönwall's lemma in the same way, and its constant depends only on $p$, $T$, $K$, $n$ and $m$. So the same steps give a unique strong solution with the bound of (1).
:::

Under the bound of (1), a running cost and a final cost of polynomial growth, $\lvert f(x, u) \rvert + \lvert g(x) \rvert \le C (1 + \lvert x \rvert^\ell)$ for $\lvert u \rvert \le M$, give every bounded control a finite cost.

::: check chk:hjb-controlled
1. For $dX = u \, dt + dB$ from $(0, 0)$ with the constant control $u = 1$, find $J(0, 0; u)$ for $f = x^2 + u^2$, $g = 0$ and $T = 1$.
2. Is the Markov control $\alpha(s, x) = \operatorname{sgn}(x)$ covered by part (2) of @prop:hjb-state for $b(x, u) = u$ and $\sigma = 1$? Why?
:::
