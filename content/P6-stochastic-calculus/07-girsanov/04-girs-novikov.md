---
title: When is $\mathcal{E}(L)$ a martingale?
---

Girsanov's theorem needs $\mathbb{E} \, \mathcal{E}(L)_T = 1$. A positive local martingale is a supermartingale (@thm:itof-exponential), so $\mathcal{E}(L)^T$ is a martingale exactly when its mean at $T$ is $1$, and the mean can be less. For bounded integrands the condition holds by @exr:itof-exp-bounded, and again by the next criterion (@exr:girs-novikov-bounded). The next criterion asks only for an exponential moment of the bracket.

::: theorem thm:girs-novikov (Novikov's criterion)
Let $L$ be a continuous local martingale with $L_0 = 0$ and $T \in (0, \infty)$. If
$$ \mathbb{E} \exp\big( \tfrac12 \langle L \rangle_T \big) < \infty , $$ {#eq:girs-novikov}
then $\mathcal{E}(L)^T$ is a uniformly integrable martingale, and $\mathbb{E} \, \mathcal{E}(L)_T = 1$.
:::

::: proof
Let $S$ run over the stopping times with $S \le T$, and write $\mathcal{E}(L)_S = \exp(L_S - \frac12 \langle L \rangle_S)$.

*Step 1: $\mathbb{E} \, e^{L_S/2} \le C$ with $C = (\mathbb{E} \, e^{\langle L \rangle_T/2})^{1/2}$.* Let $T_n$ reduce $\mathcal{E}(L)$. Then $\mathbb{E} \, \mathcal{E}(L)_{S \wedge T_n} = 1$ by optional stopping, and $\mathbb{E} \, \mathcal{E}(L)_S \le 1$ by Fatou's lemma. Since $e^{L_S/2} = \mathcal{E}(L)_S^{1/2} \, e^{\langle L \rangle_S/4}$, the Cauchy-Schwarz inequality gives
$$ \mathbb{E} \, e^{L_S/2} \le \big( \mathbb{E} \, \mathcal{E}(L)_S \big)^{1/2} \big( \mathbb{E} \, e^{\langle L \rangle_S/2} \big)^{1/2} \le C . $$

*Step 2: for $0 < a < 1$, $\mathcal{E}(aL)^T$ is a uniformly integrable martingale.* Comparing the exponents,
$$ \mathcal{E}(aL)_S = \exp\big( a L_S - \tfrac{a^2}{2} \langle L \rangle_S \big) = \mathcal{E}(L)_S^{a^2} \, \big( e^{a L_S/(1 + a)} \big)^{1 - a^2} . $$ {#eq:girs-novikov-split}
Let $A$ be an event. Hölder's inequality (@thm:lsp-holder) with the exponents $1/a^2$ and $1/(1 - a^2)$ and $\mathbb{E} \, \mathcal{E}(L)_S \le 1$ give
$$ \mathbb{E}\big[ \mathcal{E}(aL)_S \mathbf{1}_A \big] \le \big( \mathbb{E}\big[ e^{a L_S/(1 + a)} \mathbf{1}_A \big] \big)^{1 - a^2} . $$
The variables $Y_S = e^{a L_S/(1 + a)}$ satisfy $\mathbb{E} \, Y_S^p = \mathbb{E} \, e^{L_S/2} \le C$ with $p = (1 + a)/(2a) > 1$, so they are uniformly integrable: by Hölder's inequality $\mathbb{E}[Y_S \mathbf{1}_A] \le C^{1/p} \, \mathbb{P}(A)^{1 - 1/p}$. Hence the family $\{\mathcal{E}(aL)_S : S \le T\}$ is uniformly integrable. If $T_n$ reduces $\mathcal{E}(aL)$, then $\mathbb{E}[\mathcal{E}(aL)_{T_n \wedge t} \mid \mathcal{F}_s] = \mathcal{E}(aL)_{T_n \wedge s}$ for $s \le t \le T$, and uniform integrability lets $n \to \infty$ in $L^1$ (@thm:mct-vitali). So $\mathcal{E}(aL)^T$ is a martingale, and $\mathbb{E} \, \mathcal{E}(aL)_T = 1$.

*Step 3: $a \to 1$.* Apply Hölder's inequality to @eq:girs-novikov-split with $S = T$ and $A = \Omega$, and bound $\mathbb{E} \, Y_T \le (\mathbb{E} \, Y_T^p)^{1/p} \le C^{1/p}$:
$$ 1 = \mathbb{E} \, \mathcal{E}(aL)_T \le \big( \mathbb{E} \, \mathcal{E}(L)_T \big)^{a^2} \, C^{2a(1 - a)} . $$
As $a \to 1$ the right side tends to $\mathbb{E} \, \mathcal{E}(L)_T$. So $\mathbb{E} \, \mathcal{E}(L)_T \ge 1$, and equality holds by the supermartingale property. A martingale on the closed interval $[0, T]$ is closed by its value at $T$, hence uniformly integrable.
:::

This is **Novikov's criterion**. Steps 2 and 3 use only the bound $\sup_{S \le T} \mathbb{E} \, e^{L_S/2} < \infty$, which Step 1 derives from @eq:girs-novikov. **Kazamaki's criterion** asks for this bound in another form: if $e^{L/2}$ is a uniformly integrable submartingale on $[0, T]$, then $\mathcal{E}(L)^T$ is a uniformly integrable martingale. Its proof is Steps 2 and 3, once optional sampling for the submartingale gives $\mathbb{E} \, e^{L_S/2} \le \mathbb{E} \, e^{L_T/2}$. Novikov's condition implies Kazamaki's (@exr:girs-kazamaki), and Kazamaki's applies to more cases.

Without some condition the conclusion fails, as the inverse distance of Chapter 3 shows.

::: example ex:girs-strict (A stochastic exponential with a falling mean)
Let $B$ be a Brownian motion in $\mathbb{R}^3$ from a point at the distance $1$ from $0$, and $N = 1/\lvert B \rvert$. Itô's formula gives $dN = -\lvert B \rvert^{-3} B \cdot dB = N \, dL$ with
$$ L_t = -\int_0^t \frac{B_s}{\lvert B_s \rvert^2} \cdot dB_s , \qquad \langle L \rangle_t = \int_0^t \frac{ds}{\lvert B_s \rvert^2} , $$
so $N = \mathcal{E}(L)$ by @thm:itof-exponential. By @prop:itof-inverse-strict its mean is $2 \Phi(1/\sqrt t) - 1$, which is $0.6827$ at $t = 1$ and falls to $0$. So $\mathcal{E}(L)$ is a strict local martingale (@def:qvs-strict), and by @thm:girs-novikov, $\mathbb{E} \exp(\frac12 \int_0^t \lvert B_s \rvert^{-2} \, ds) = \infty$ for every $t > 0$. Stopped at the first time $\tau$ with $\lvert B_\tau \rvert = \frac14$, the process $N^\tau$ is bounded by $4$, hence a martingale with mean $1$. @fig:girs-strict compares the two.
:::

::: figure fig:girs-strict {fig=p6-girs-strict width=0.95}
(a) Ten paths of $N_t = 1/\lvert B_t \rvert$ on $[0, 4]$ for a Brownian motion in $\mathbb{R}^3$ from $(1, 0, 0)$. A path that comes near $0$ gives a high peak, and most paths sink towards $0$. (b) The mean $2 \Phi(1/\sqrt t) - 1$ of $N_t$ (solid), which falls from $1$, and the mean $1$ of the stopped process $N_{t \wedge \tau}$ (dashed), with the sample means of $N_{t \wedge \tau}$ over $2000$ paths (dots).
:::

::: check chk:girs-novikov
1. Check Novikov's condition for $L = \int_0^\cdot \cos(B_s) \, dB_s$ on $[0, T]$.
2. Is the mean of $\mathcal{E}(L)_t$ in @ex:girs-strict at $t = 4$ larger or smaller than at $t = 1$, and why?
:::
