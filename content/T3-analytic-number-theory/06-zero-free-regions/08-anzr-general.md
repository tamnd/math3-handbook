---
title: From growth to larger regions
---

The proof of @thm:anzr-zeta used only $|\zeta(s)| \le 2.4 |t|^{7/16}$ in a disc of radius $\frac12$. A better bound nearer to the line gives a larger region. But the disc must then be smaller, and the error $\frac{16M}{R}$ has $R$ in the denominator.

## The general theorem

::: theorem thm:anzr-general-region (A region from a bound)
Let $t_0 \ge 2$, and let $\varphi$ and $\theta$ be functions on $[t_0, \infty)$ with these properties: $\varphi$ is nondecreasing and $\varphi \ge 1$, $\theta$ is nonincreasing with $0 < \theta \le \frac12$, and $\log \frac1\theta \le \varphi$. Suppose that
$$ |\zeta(\sigma + it)| \le e^{\varphi(t)} \qquad \big( t \ge t_0 , \ \sigma \ge 1 - \theta(t) \big) . $$ {#eq:anzr-growth}
Then $\zeta(\sigma + it) \neq 0$ for $t \ge \max(t_0 + 1, 14)$ and
$$ \sigma \ge 1 - \frac{1}{5600} \cdot \frac{\theta(2t + 1)}{\varphi(2t + 1)} . $$ {#eq:anzr-general-region}
:::

::: proof
Let $\beta + i\gamma$ be a zero with $\gamma \ge \max(t_0 + 1, 14)$, and write $\theta = \theta(2\gamma + 1)$ and $\varphi = \varphi(2\gamma + 1)$. We may assume $1 - \beta \le \frac\theta8$. We follow the proof of @thm:anzr-zeta with smaller discs: $R = \theta$ and the centers $1 + \frac\theta8 + i\gamma$ and $1 + \frac\theta8 + 2i\gamma$.

*The discs.* Their points have heights between $\gamma - \frac12 \ge t_0$ and $2\gamma + \frac12$, and real parts at least $1 - \frac78 \theta$. Since $\theta(t)$ falls and $\varphi(t)$ grows, @eq:anzr-growth gives $|\zeta| \le e^\varphi$ in both discs. At a center, $\frac{1}{|\zeta(s_0)|} \le \zeta(1 + \frac\theta8) \le 1 + \frac8\theta \le \frac9\theta$. So we can take $M = \varphi + \log\frac9\theta \le 2\varphi + \log 9 \le 5\varphi$, and $\frac{16M}{R} \le \frac{80 \varphi}{\theta}$.

*The inequality.* The zero is within $\frac\theta4$ of the first center. So for $0 < \delta \le \frac{3\theta}{8}$ the local formula and @eq:anzr-three-four-one give, as before,
$$ \frac{4}{\delta + 1 - \beta} < \frac3\delta + 5 \cdot \frac{80 \varphi}{\theta} = \frac3\delta + \frac{400 \varphi}{\theta} . $$
Put $\delta = \frac{u \theta}{400 \varphi}$ with $u = \sqrt{12} - 3$. As in @eq:anzr-choice, $1 - \beta > \frac{0.0717 \, \theta}{400 \varphi} > \frac{\theta}{5600 \varphi}$.
:::

So the width is a constant times $\frac\theta\varphi$.

| bound for $\zeta$ | $\theta(t)$ | $\varphi(t)$ | width |
|---|---|---|---|
| a power of $t$ (@cor:anzf-polynomial-growth) | $\frac12$ | $C \log t$ | $\frac{c}{\log t}$ |
| a power of $\log t$ (Littlewood) | $\frac{(\log\log t)^2}{\log t}$ | $C \log\log t$ | $\frac{c \log\log t}{\log t}$ |
| @eq:anzr-richert (Vinogradov, Korobov) | $\big( \frac{\log\log t}{\log t} \big)^{2/3}$ | $C \log\log t$ | $\frac{c}{(\log t)^{2/3} (\log\log t)^{1/3}}$ |

In each row the hypotheses hold for $t \ge t_0$ with a suitable $t_0$: for large $t$ the function $\theta$ is at most $\frac12$ and does not grow, and $\log \frac1\theta \le \varphi$. In the second row we assume that $\zeta(s)$ is at most a power of $\log t$ for $\sigma \ge 1 - \theta(t)$. Chapter 9 proves this with exponential sums. The step from the bound to the region is @exr:anzr-littlewood.

## The largest known region

Vinogradov and Korobov found in 1958 a method for exponential sums that leads to
$$ |\zeta(\sigma + it)| \le A \, t^{B (1 - \sigma)^{3/2}} (\log t)^{2/3} \qquad \big( \tfrac12 \le \sigma \le 1 , \ t \ge 3 \big) . $$ {#eq:anzr-richert}
Ford proved it with $A = 76.2$ and $B = 4.45$ [@ford2002]. We state this without proof. For $\sigma \ge 1$ use @prop:anzf-near-one. For $0 \le 1 - \sigma \le \theta(t)$ the power of $t$ is at most $e^{B \log\log t}$. So $\varphi(t) = (B + 1) \log\log t + C$ works, and @thm:anzr-general-region gives the last row of the table. Here also Ford has a number: $\zeta(s) \neq 0$ for
$$ \sigma \ge 1 - \frac{1}{57.54 \, (\log|t|)^{2/3} (\log\log|t|)^{1/3}} , \qquad |t| \ge 3 $$ {#eq:anzr-vinogradov-korobov}
[@ford2002b]. No better shape has a refereed proof as of December 2026. A preprint of OpenAI, dated September 30, 2026, claims that $\zeta(s)$ and each Dirichlet L-function have no zero with $\sigma > \frac78$ [@openai2026m]. It does not claim the Riemann hypothesis. A later preprint of OpenAI, dated December 11, 2026, claims the Riemann hypothesis for $\zeta(s)$ and for each Dirichlet L-function [@openai2026da]. Neither preprint is refereed at the time of writing, and this volume does not use them. The three widths are compared in @fig:anzr-regions.

::: figure fig:anzr-regions {fig=t3-anzr-regions width=0.8}
The widths $\frac{1}{\log t}$ (solid), $\frac{\log\log t}{\log t}$ (dashed) and $\frac{1}{(\log t)^{2/3} (\log\log t)^{1/3}}$ (dotted) against $\log t$ on logarithmic scales. All constants are $1$. The dashed curve is the highest one up to the dot at $\log t = 5504$. From there the dotted one wins.
:::

The constants decide who wins at a given height. The region @eq:anzr-vinogradov-korobov is larger than Kadiri's only if $\big( \frac{\log t}{\log\log t} \big)^{1/3} > \frac{57.54}{5.69693}$. This means $\log t > 9429$.

::: check chk:anzr-general
1. What does the theorem give if $|\zeta(s)| \le C \log t$ for $\sigma \ge 1 - \theta$ with a constant $\theta > 0$? (No such bound is known.)
2. Why must $\theta$ and $\varphi$ be taken at $2t + 1$ and not at $t$?
:::
