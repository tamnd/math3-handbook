---
title: Zeros on the line
---

The real function $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ of @eq:gz-hardy-z has the same modulus as $\zeta$ on the critical line. Each sign change of $Z$ is a zero of $\zeta$ on the line. How can we prove that $Z$ changes its sign infinitely often? We compare two integrals.

| $T$ | $\int_T^{2T} Z(t) \, dt$ | $\int_T^{2T} \lvert Z(t) \rvert \, dt$ |
| --- | --- | --- |
| 100 | $-10.43$ | 159.89 |
| 200 | 17.01 | 329.65 |
| 400 | $-22.06$ | 683.31 |

If $Z$ had one sign on $[T, 2T]$, the two numbers in a row would have the same modulus. In the table the second integral grows at least like $T$, and the first one stays small. @fig:anrh-hardy shows why: the areas above and below the axis almost cancel.

::: figure fig:anrh-hardy {fig=t3-anrh-hardy width=0.95}
The function $Z(t)$ for $100 \le t \le 120$. The areas above the axis add up to 22.615 and the areas below it to 8.924.
:::

::: theorem thm:anrh-hardy (Hardy)
The function $\zeta(s)$ has infinitely many zeros with the real part $\frac12$. For all large $T$ the interval $[T, 2T]$ contains a $t$ at which $Z(t)$ changes its sign.
:::

The proof needs a bound for integrals of waves. It is the counterpart of @thm:anex-second-derivative for integrals.

::: lemma lem:anrh-oscillation (An integral of a wave)
Let $F$ be a real function of class $C^2$ on $[a, b]$ with $F'' \ge \lambda > 0$, or with $F'' \le -\lambda < 0$. Let $G \ge 0$ be of class $C^1$ and nondecreasing on $[a, b]$. Then
$$ \Big| \int_a^b G(t) \, e^{iF(t)} \, dt \Big| \le \frac{12 \, G(b)}{\sqrt\lambda} . $$ {#eq:anrh-oscillation}
:::

::: proof
Conjugation changes the sign of $F$, so let $F'' \ge \lambda$. Then $F'$ increases. The set where $|F'| < \sqrt\lambda$ is an interval of length at most $\frac{2}{\sqrt\lambda}$, and it contributes at most this number to $\int e^{iF}$. At most two intervals remain, one on each side, where $|F'| \ge \sqrt\lambda$. On such an interval $[c, d]$
$$ \int_c^d e^{iF} \, dt = \Big[ \frac{e^{iF}}{iF'} \Big]_c^d + \int_c^d \frac{F''}{i(F')^2} \, e^{iF} \, dt , $$
and the modulus is at most $\frac{1}{|F'(c)|} + \frac{1}{|F'(d)|} + \big| \frac{1}{F'(c)} - \frac{1}{F'(d)} \big| \le \frac{2}{\sqrt\lambda}$. In total $I(x) = \int_a^x e^{iF} dt$ satisfies $|I(x)| \le \frac{6}{\sqrt\lambda}$ for all $x$ in $[a, b]$. Now $\int_a^b G e^{iF} dt = G(b) I(b) - \int_a^b G'(x) I(x) \, dx$, and $\int_a^b G' = G(b) - G(a) \le G(b)$.
:::

::: proof (Proof of Hardy's theorem)
Let $T \ge 2$. All constants are absolute.

*Step 1: the integral of $|Z|$ is large.* We have $\int_T^{2T} |Z| \, dt \ge \big| \int_T^{2T} \zeta(\frac12 + it) \, dt \big|$. By Cauchy's theorem we move the path from $\sigma = \frac12$ to $\sigma = 2$. On the horizontal sides $\zeta(s) = O(T^{1/2})$ by @thm:anzf-convexity and @prop:anzf-near-one. On $\sigma = 2$
$$ \int_T^{2T} \zeta(2 + it) \, dt = T + \sum_{n = 2}^\infty \frac{n^{-iT} - n^{-2iT}}{i \, n^2 \log n} = T + O(1) . $$
Hence $\int_T^{2T} |Z(t)| \, dt \ge T - O(T^{1/2})$.

*Step 2: Z as a holomorphic function.* For $t > 0$ let
$$ \Phi(s) = \exp\Big( -\tfrac12 \big( s - \tfrac12 \big) \log \pi - \tfrac12 \log \Gamma\big( \tfrac{1 - s}{2} \big) + \tfrac12 \log \Gamma\big( \tfrac s2 \big) \Big) $$
with the branch of $\log \Gamma$ in @thm:anzf-stirling. By @eq:anzf-factor-symmetric $\Phi(s)^{-2} = X(s)$, the factor in $\zeta(s) = X(s) \zeta(1 - s)$. For $s = \frac12 + it$ the two values of $\log\Gamma$ are conjugate, and $\Phi(\frac12 + it) = e^{i\vartheta(t)}$. So
$$ \int_T^{2T} Z(t) \, dt = \frac1i \int_{\frac12 + iT}^{\frac12 + 2iT} \Phi(s) \zeta(s) \, ds . $$

*Step 3: the path moves to $\sigma = \frac54$.* By @prop:anzf-factor-size $|\Phi(s)| = O(t^{\frac12(\sigma - \frac12)})$ for $\frac12 \le \sigma \le \frac54$. Together with $\zeta(s) = O_\varepsilon(t^{\frac12(1 - \sigma) + \varepsilon})$ for $\sigma \le 1$ and $O(\log t)$ for $\sigma \ge 1$, the horizontal sides give $O_\varepsilon(T^{\frac38 + \varepsilon})$. Stirling's formula gives on the new line
$$ \Phi\big( \tfrac54 + it \big) = e^{-\pi i/8} \Big( \frac{t}{2\pi} \Big)^{3/8} e^{\frac{it}{2} \log \frac{t}{2\pi e}} \Big( 1 + O\Big( \frac1t \Big) \Big) . $$ {#eq:anrh-phi}
The modulus comes from @prop:anzf-factor-size. For the argument use $\operatorname{Im} \log\Gamma(\frac{\sigma + it}{2}) = \frac t2 \log \frac{t}{2e} + \frac\pi4 (\sigma - 1) + O(\frac1t)$ for $\sigma = \frac54$ and $\sigma = -\frac14$.

*Step 4: a wave for each n.* The error in @eq:anrh-phi contributes $O(T^{3/8})$, since $\zeta(\frac54 + it)$ is bounded. We insert $\zeta(\frac54 + it) = \sum n^{-5/4 - it}$, which converges uniformly in $t$. The term of $n$ is $n^{-5/4}$ times an integral as in @lem:anrh-oscillation with
$$ G(t) = \Big( \frac{t}{2\pi} \Big)^{3/8} , \qquad F(t) = \frac t2 \log \frac{t}{2\pi e} - t \log n , \qquad F''(t) = \frac{1}{2t} \ge \frac{1}{4T} . $$
So it is at most $12 \, n^{-5/4} (\frac T\pi)^{3/8} \cdot 2 T^{1/2}$. The sum over $n$ converges, and
$$ \int_T^{2T} Z(t) \, dt = O(T^{7/8}) . $$ {#eq:anrh-hardy-upper}

*Step 5: the conclusion.* If $Z$ has no sign change in $[T, 2T]$, then $T - O(T^{1/2}) \le O(T^{7/8})$. This is false for all large $T$. Each sign change is a zero, and the intervals $[T, 2T]$, $[4T, 8T]$, $\dots$ give infinitely many.
:::

The proof gives about one zero in each interval $[T, 2T]$, but the table on $N(T)$ in Section 7.3 has hundreds of them. The same method works for much shorter intervals (@exr:anrh-hardy-interval).

## What share of the zeros?

Let $N_0(T)$ be the number of zeros with $\beta_\rho = \frac12$ and $0 < \gamma_\rho \le T$. We compare it with $N(T)$, which is about $\frac{T}{2\pi} \log T$. We state the following results without proof.

| Year | Result for large $T$ | Source |
| --- | --- | --- |
| 1921 | $N_0(T) > KT$ for some $K > 0$ | Hardy and Littlewood [@hardylittlewood1921] |
| 1942 | $N_0(T) > c \, N(T)$ for some $c > 0$ | Selberg [@selberg1942] |
| 1974 | $N_0(T) > \frac13 N(T)$ | Levinson [@levinson1974] |
| 1989 | $N_0(T) \ge \frac25 N(T)$ | Conrey [@conrey1989] |
| 2020 | $N_0(T) > \frac{5}{12} N(T)$ | Pratt, Robles, Zaharescu, Zeindler [@prattetal2020] |

So more than 41 percent of the zeros are on the line. These proofs multiply $\zeta$ by a short Dirichlet polynomial that is close to $\frac1\zeta$. We use this idea in the next section for zeros that are not on the line. Even a share of 100 percent would not prove the hypothesis, because a limit does not see single zeros.

::: check chk:anrh-hardy
1. Compute $\int_{100}^{120} |Z(t)| \, dt$ from @fig:anrh-hardy. Why does it follow that $Z$ has a sign change there?
2. Where does the proof use that $Z$ is real?
3. For which terms $n^{-5/4 - it}$ does the phase $F$ have a point with $F'(t) = 0$ in $[T, 2T]$?
:::
