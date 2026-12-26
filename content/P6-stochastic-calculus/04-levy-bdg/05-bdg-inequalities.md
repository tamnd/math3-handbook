---
title: "The inequalities of Burkholder, Davis and Gundy"
---

By @thm:bdg-dds a continuous local martingale is a Brownian motion read on the clock $\langle M \rangle$. A Brownian motion run for the time $s$ has a maximum of the size $\sqrt{s}$, so one expects $M^*_\tau = \sup_{t \le \tau} \lvert M_t \rvert$ to have the size $\langle M \rangle_\tau^{1/2}$. The clock is random and need not be independent of $W$, so this is not a proof. @thm:bdg-bdg below makes the comparison exact in every moment, up to constants, and for $p = 2$ it is @eq:bdg-two. Its proof rests on two inequalities between the laws of $X = M^*_\infty$ and $Y = \langle M \rangle_\infty^{1/2}$: if one of them is large while the other is small, the martingale has done something unlikely.

::: lemma lem:bdg-good-lambda (Good-λ inequalities)
Let $M$ be a continuous local martingale with $M_0 = 0$, and put $X = M^*_\infty$ and $Y = \langle M \rangle_\infty^{1/2}$. For $\beta > 1$, $\delta > 0$ and $\lambda > 0$,
$$ \mathbb{P}(X > \beta \lambda, \, Y < \delta \lambda) \le \frac{\delta^2}{(\beta - 1)^2} \, \mathbb{P}(X \ge \lambda) , \qquad \mathbb{P}(Y > \beta \lambda, \, X < \delta \lambda) \le \frac{4 \delta^2}{\beta^2 - 1} \, \mathbb{P}(Y \ge \lambda) . $$ {#eq:bdg-good-lambda}
:::

::: proof
For the first inequality let $S = \inf\{t : \lvert M_t \rvert \ge \lambda\}$, $T = \inf\{t : \lvert M_t \rvert \ge \beta \lambda\}$ and $R = \inf\{t : \langle M \rangle_t \ge \delta^2 \lambda^2\}$, and put
$$ N_t = M_{t \wedge T \wedge R} - M_{t \wedge S \wedge R} = \int_0^t \mathbf{1}_{(S \wedge R, \, T \wedge R]}(s) \, dM_s . $$
By @prop:itoi-stopping, $\langle N \rangle_\infty = \langle M \rangle_{T \wedge R} - \langle M \rangle_{S \wedge R}$. This is $0$ on $\{S = \infty\}$, where also $T = \infty$, and at most $\langle M \rangle_R \le \delta^2 \lambda^2$ elsewhere. So $\mathbb{E} \langle N \rangle_\infty \le \delta^2 \lambda^2 \, \mathbb{P}(S < \infty)$, and $\mathbb{P}(S < \infty) \le \mathbb{P}(X \ge \lambda)$. By @prop:qvs-h2-bracket, $N$ is a martingale bounded in $L^2$ with $\mathbb{E} N_\infty^2 = \mathbb{E} \langle N \rangle_\infty$. On the event $\{X > \beta \lambda, \, Y < \delta \lambda\}$ we have $R = \infty$, $T < \infty$, $\lvert M_S \rvert = \lambda$ and $\lvert M_T \rvert = \beta \lambda$, so $\lvert N_\infty \rvert = \lvert M_T - M_S \rvert \ge (\beta - 1) \lambda$. Chebyshev's inequality gives
$$ \mathbb{P}(X > \beta \lambda, \, Y < \delta \lambda) \le \frac{\mathbb{E} N_\infty^2}{(\beta - 1)^2 \lambda^2} \le \frac{\delta^2}{(\beta - 1)^2} \, \mathbb{P}(X \ge \lambda) . $$

For the second inequality exchange the roles of $\lvert M \rvert$ and $\langle M \rangle^{1/2}$. Let $S = \inf\{t : \langle M \rangle_t \ge \lambda^2\}$, $T = \inf\{t : \langle M \rangle_t \ge \beta^2 \lambda^2\}$ and $R = \inf\{t : \lvert M_t \rvert \ge \delta \lambda\}$, and define $N$ by the same formula. Now $\lvert M \rvert \le \delta \lambda$ up to $R$, so $\lvert N \rvert \le 2 \delta \lambda$, and $N = 0$ on $\{S = \infty\}$. Hence $\mathbb{E} \langle N \rangle_\infty = \mathbb{E} N_\infty^2 \le 4 \delta^2 \lambda^2 \, \mathbb{P}(Y \ge \lambda)$. On the event $\{Y > \beta \lambda, \, X < \delta \lambda\}$ we have $R = \infty$ and $S < T < \infty$, so $\langle N \rangle_\infty = \langle M \rangle_T - \langle M \rangle_S = (\beta^2 - 1) \lambda^2$. Therefore $(\beta^2 - 1) \lambda^2 \, \mathbb{P}(Y > \beta \lambda, \, X < \delta \lambda) \le \mathbb{E} \langle N \rangle_\infty$, which is the claim.
:::

@fig:bdg-good-lambda shows the times of the first part on one path. The martingale $N$ is the part of $M$ between the first passages at $\lambda$ and at $\beta \lambda$, and it stops when the bracket reaches $\delta^2 \lambda^2$. To climb from $\lambda$ to $\beta \lambda$ with less than $\delta^2 \lambda^2$ of bracket, $N$ must travel the distance $(\beta - 1) \lambda$ with a variance budget $\delta^2 \lambda^2$, which Chebyshev's inequality makes unlikely.

::: figure fig:bdg-good-lambda {fig=p6-bdg-good-lambda width=0.95}
(a) A path of $\lvert M \rvert$ for $M = B$ on $[0, 4]$, with the levels $\lambda = 1$ and $\beta \lambda = 2$ (dashed), the first passage times $S$ and $T$, and the interval from $S$ to $T \wedge R$ (shaded). (b) The bracket $\langle M \rangle_t = t$ with the level $\delta^2 \lambda^2$ for $\delta = 1.5$ and the time $R$. The martingale $N$ of the proof is $M$ between $S$ and $T \wedge R$.
:::

The name comes from the shape of @eq:bdg-good-lambda: for a good choice of $\delta$, the event $\{X > \beta \lambda\}$ costs little more than $\{Y \ge \delta \lambda\}$. Integration in $\lambda$ turns this into an inequality between moments.

::: theorem thm:bdg-bdg (Burkholder, Davis and Gundy)
For each $p \in (0, \infty)$ there are constants $0 < c_p \le C_p < \infty$ such that, for every continuous local martingale $M$ with $M_0 = 0$ and every stopping time $\tau$,
$$ c_p \, \mathbb{E} \, \langle M \rangle_\tau^{p/2} \le \mathbb{E} \, (M^*_\tau)^p \le C_p \, \mathbb{E} \, \langle M \rangle_\tau^{p/2} , $$ {#eq:bdg-bdg}
where both means may be $\infty$.
:::

The pair of inequalities @eq:bdg-bdg is the **Burkholder-Davis-Gundy inequality**. The constants do not depend on $M$ or $\tau$.

::: proof
Since $(M^\tau)^*_\infty = M^*_\tau$ and $\langle M^\tau \rangle_\infty = \langle M \rangle_\tau$, it suffices to take $\tau = \infty$. First let $M$ be bounded with a bounded bracket, so that $X = M^*_\infty$ and $Y = \langle M \rangle_\infty^{1/2}$ are bounded. For a variable $V \ge 0$, Tonelli's theorem gives $\mathbb{E} V^p = \int_0^\infty p \lambda^{p-1} \, \mathbb{P}(V > \lambda) \, d\lambda$, and the same with $\ge$ in place of $>$.

Upper inequality. By the first part of @eq:bdg-good-lambda with $\beta = 2$,
$$ \mathbb{P}(X > 2 \lambda) \le \mathbb{P}(X > 2 \lambda, \, Y < \delta \lambda) + \mathbb{P}(Y \ge \delta \lambda) \le \delta^2 \, \mathbb{P}(X \ge \lambda) + \mathbb{P}(Y \ge \delta \lambda) . $$
Multiply by $p \lambda^{p-1}$ and integrate over $\lambda > 0$. The substitutions $\mu = 2 \lambda$ and $\mu = \delta \lambda$ give
$$ 2^{-p} \, \mathbb{E} X^p \le \delta^2 \, \mathbb{E} X^p + \delta^{-p} \, \mathbb{E} Y^p . $$
Choose $\delta^2 = 2^{-p-1}$. Since $\mathbb{E} X^p < \infty$, it can be subtracted, and $\mathbb{E} X^p \le 2^{p+1} \delta^{-p} \, \mathbb{E} Y^p$. This is the upper inequality with $C_p = 2^{p + 1 + p(p+1)/2}$.

Lower inequality. The second part of @eq:bdg-good-lambda with $\beta = 2$ gives in the same way $2^{-p} \, \mathbb{E} Y^p \le \frac43 \delta^2 \, \mathbb{E} Y^p + \delta^{-p} \, \mathbb{E} X^p$. With $\frac43 \delta^2 = 2^{-p-1}$ this is $\mathbb{E} Y^p \le 2^{p+1} \delta^{-p} \, \mathbb{E} X^p$, the lower inequality with $c_p = 2^{-p-1} \delta^p$.

General $M$. Let $T_n = \inf\{t : \lvert M_t \rvert \ge n \text{ or } \langle M \rangle_t \ge n\}$. Then $M^{T_n}$ and its bracket $\langle M \rangle^{T_n}$ are bounded, so @eq:bdg-bdg holds for $M^{T_n}$ with $\tau = \infty$. As $n \to \infty$, $T_n \uparrow \infty$, so $M^*_{T_n} \uparrow X$ and $\langle M \rangle_{T_n} \uparrow \langle M \rangle_\infty$. Monotone convergence (@thm:mct-monotone) gives @eq:bdg-bdg for $M$.
:::

The constants of the proof are far from the best ones. For $p = 1$ it gives $C_1 = 8$ and $c_1 = \sqrt{3}/16 = 0.1083$, while Section 4.6 finds the ratio $\mathbb{E} B^*_1 / \mathbb{E} \langle B \rangle_1^{1/2} = 1.2533$ for $M = B$ and $\tau = 1$.

For $p \ge 2$, Itô's formula gives a direct proof of the upper inequality with a better constant. Let $M$ be bounded with a bounded bracket, as in the proof. The function $\lvert x \rvert^p$ is in $C^2$, with the second derivative $p (p - 1) \lvert x \rvert^{p-2}$, so @thm:itof-ito gives
$$ \lvert M_t \rvert^p = \int_0^t p \lvert M_s \rvert^{p-1} \operatorname{sgn}(M_s) \, dM_s + \frac{p (p - 1)}{2} \int_0^t \lvert M_s \rvert^{p-2} \, d\langle M \rangle_s . $$
The stochastic integral has a bounded integrand and a bounded bracket, so it is a martingale in $\mathbb{H}^2$ with mean $0$. Doob's inequality @eq:ctm-doob-lp on $[0, T]$, with $\mathbb{E} \lvert M_T \rvert^p \le \mathbb{E} \lvert M_\infty \rvert^p$, and monotone convergence as $T \to \infty$, then Hölder's inequality (@thm:lsp-holder) with the exponents $\frac{p}{p-2}$ and $\frac{p}{2}$, give
$$ \mathbb{E} X^p \le \Bigl( \frac{p}{p - 1} \Bigr)^p \mathbb{E} \lvert M_\infty \rvert^p \le \Bigl( \frac{p}{p - 1} \Bigr)^p \frac{p (p - 1)}{2} \, \mathbb{E} \bigl[ X^{p-2} \, Y^2 \bigr] \le K_p \, \bigl( \mathbb{E} X^p \bigr)^{1 - 2/p} \bigl( \mathbb{E} Y^p \bigr)^{2/p} , $$ {#eq:bdg-ito-bound}
with $K_p = (p/(p - 1))^p \, p (p - 1)/2$. Dividing by $(\mathbb{E} X^p)^{1 - 2/p}$ gives the upper inequality with the constant $K_p^{p/2}$ (@exr:bdg-upper-constant). For $p = 2$ it is $K_2 = 4$, the constant of @eq:bdg-two.

Burkholder, Davis and Gundy proved the inequalities first for martingales in discrete time, where the bracket is replaced by the square function. For a martingale $(X_n)$ with $X_0 = 0$, let $X^* = \sup_n \lvert X_n \rvert$ and $S = (\sum_{k \ge 1} (X_k - X_{k-1})^2)^{1/2}$. For $p > 1$, $\mathbb{E} (X^*)^p$ and $\mathbb{E} S^p$ are comparable, with constants that depend on $p$ only. For $p = 1$ Davis proved that there are universal constants $0 < c \le C$ with $c \, \mathbb{E} S \le \mathbb{E} X^* \le C \, \mathbb{E} S$ for every such martingale [@davis1970b]. For $p < 1$ the discrete inequalities can fail, because the jumps of $X$ can be large. Continuity is what makes @thm:bdg-bdg hold for all $p > 0$.

::: check chk:bdg-inequalities
1. Let $M = B$ and let $\tau$ be the exit time of $(-1, 1)$. What is $M^*_\tau$, and what does @eq:bdg-bdg say about $\mathbb{E} \tau^{p/2}$?
2. Why can the proof not subtract $\delta^2 \, \mathbb{E} X^p$ from both sides without the first step, where $M$ is bounded?
:::
