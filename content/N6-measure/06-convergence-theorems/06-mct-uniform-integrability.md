---
title: Uniform integrability
---

Dominated convergence asks for one integrable function above the whole sequence. This is often too much. On $(0, 1]$, let
$$ u_n = (n + 1) \, \mathbf{1}_{(1/(n + 1), 1/n]} \qquad (n \ge 1). $$
Then $u_n \to 0$ at every point and $\int u_n = (n + 1) \big(\frac1n - \frac{1}{n + 1}\big) = \frac1n \to 0$. So the integrals do converge to the integral of the limit. But the smallest envelope is $k + 1$ on $(\frac{1}{k + 1}, \frac1k]$, which is at least $\frac1x$, with integral $\sum_k \frac1k = \infty$. Dominated convergence cannot see this. The condition of this section can.

## The definition

The mass of $|f|$ above a level $M$ is $\int_{\{|f| > M\}} |f| \, d\mu$. For one integrable $f$ it tends to $0$ as $M \to \infty$, by @thm:mct-dominated with the envelope $|f|$. Uniform integrability asks for this at the same rate for all members of a family.

::: definition def:mct-uniformly-integrable
A family $\mathcal{F}$ of integrable functions on $X$ is **uniformly integrable** if
$$ \tau(M) = \sup_{f \in \mathcal{F}} \int_{\{|f| > M\}} |f| \, d\mu \to 0 \quad \text{as } M \to \infty. $$ {#eq:mct-tail}
We call $\tau$ the tail function of $\mathcal{F}$.
:::

@fig:mct-tails draws the tail functions of the sequence $(u_n)$ above and of the spikes $t_n = n \mathbf{1}_{(0, 1/n)}$ of @sec:mct-escape.

::: figure fig:mct-tails {fig=n6-mct-tails width=0.9}
The tail function $\tau(M)$ of @eq:mct-tail for two sequences on $(0, 1]$. For the spikes $t_n$, the mass above $M$ of every $t_n$ with $n > M$ is all of its mass $1$, so $\tau(M) = 1$. For the sequence $u_n$, only the $u_n$ with $n + 1 > M$ have mass above $M$, and their masses $\frac1n$ are small, so $\tau(M) = \frac{1}{\lfloor M \rfloor}$ for $M \ge 1$.
:::

So $(u_n)$ is uniformly integrable and the spikes are not. Three facts give more examples.

- A family with an integrable envelope $g$ is uniformly integrable, since $\int_{\{|f| > M\}} |f| \le \int_{\{g > M\}} g \to 0$.
- If $\mu(X) < \infty$ and $\sup_f \int |f|^2 = C < \infty$, then the family is uniformly integrable. On $\{|f| > M\}$ we have $|f| \le \frac{|f|^2}{M}$, so $\tau(M) \le \frac{C}{M}$.
- If $\mu(X) < \infty$, a uniformly integrable family is bounded in the integral. Choose $M$ with $\tau(M) \le 1$. Then $\int |f| \le M \mu(X) + 1$ for every $f$ in the family.

The spikes show that a bound on $\int |f|$ does not give uniform integrability.

## Vitali's theorem

::: theorem thm:mct-vitali (Vitali's convergence theorem)
Let $\mu(X) < \infty$, and let $(f_n)$ be a uniformly integrable sequence of measurable functions, and let $f$ be measurable with $f_n \to f$ almost everywhere. Then $f$ is integrable, and
$$ \int |f_n - f| \, d\mu \to 0, \qquad \text{so} \qquad \int f_n \, d\mu \to \int f \, d\mu . $$
:::

::: proof
By the third fact above, $\int |f_n| \le C$ for all $n$. Fatou's lemma (@thm:mct-fatou) applied to $|f_n|$ gives $\int |f| \le \liminf_n \int |f_n| \le C$. So $f$ is integrable.

For $M > 0$, let $\varphi_M(y) = \max(-M, \min(y, M))$ cut a number off at the levels $\pm M$. Then $|y - \varphi_M(y)| \le |y| \mathbf{1}_{\{|y| > M\}}$, and the triangle inequality gives
$$ |f_n - f| \le |f_n| \mathbf{1}_{\{|f_n| > M\}} + |\varphi_M(f_n) - \varphi_M(f)| + |f| \mathbf{1}_{\{|f| > M\}} . $$
Let $\varepsilon > 0$. Choose $M$ so large that $\tau(M) < \varepsilon$ and $\int_{\{|f| > M\}} |f| < \varepsilon$. The second choice is possible because $f$ is integrable. The middle term tends to $0$ almost everywhere, because $\varphi_M$ is continuous, and it is at most $2M$. Since $\mu(X) < \infty$, @cor:mct-bounded gives $\int |\varphi_M(f_n) - \varphi_M(f)| \to 0$. So
$$ \limsup_n \int |f_n - f| \le \varepsilon + 0 + \varepsilon . $$
Since $\varepsilon$ is arbitrary, $\int |f_n - f| \to 0$. Finally, $|\int f_n - \int f| \le \int |f_n - f|$.
:::

The theorem needs $\mu(X) < \infty$. On $[0, \infty)$ the plateaus $w_n = \frac1n \mathbf{1}_{[0, n]}$ have $\tau(M) = 0$ for $M \ge 1$, but $\int w_n = 1$ and $w_n \to 0$. The converse also holds: if $\mu(X) < \infty$, $f_n \to f$ almost everywhere and all are integrable, then $\int |f_n - f| \to 0$ implies that $(f_n)$ is uniformly integrable (@exr:mct-vitali-converse). So on a finite measure space, uniform integrability is exactly the right condition.

::: check chk:mct-uniform-integrability
1. Find the tail function of the family $\{\mathbf{1}_A : A \in \mathcal{A}\}$ on a finite measure space.
2. Is the family $\{n \mathbf{1}_{(0, 1/n^2)} : n \ge 1\}$ on $(0, 1]$ uniformly integrable? Use the second fact above.
3. Why does the proof of @thm:mct-vitali not work for the plateaus $w_n$?
:::
