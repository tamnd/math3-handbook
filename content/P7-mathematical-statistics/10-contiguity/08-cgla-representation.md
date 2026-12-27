---
title: The limit experiment
---

By @eq:cgla-lan all likelihood ratios near $\theta_0$ are functions of the one vector $\Delta_n$. What does this say about statistics that are not functions of $\Delta_n$?

Let $I$ be a symmetric $k \times k$ matrix with positive eigenvalues. The **Gaussian shift experiment** is the family of laws $N(h, I^{-1})$, $h \in \mathbb{R}^k$: we observe one vector $X$, and only its mean is unknown. Its likelihood ratios are
$$ \frac{dN(h, I^{-1})}{dN(0, I^{-1})}(x) = \exp \big( h^{\mathsf T} I x - \tfrac12 h^{\mathsf T} I h \big) . $$ {#eq:cgla-gauss-ratio}
This is @eq:cgla-lan with $I X$ in place of $\Delta_n$, and with no error.

We say that experiments $(P_{n,h} : h \in H)$ converge to $(P_h : h \in H)$ if, for every $h_0$ and all $h_1, \ldots, h_J$ in $H$, the vector of the ratios $dP_{n, h_j}/dP_{n, h_0}$ under $P_{n, h_0}$ converges in law to the vector of the $dP_{h_j}/dP_{h_0}$ under $P_{h_0}$. Then $(P_h)$ is the **limit experiment**.

Let the model have local asymptotic normality at $\theta_0$ with an invertible $I$. Then the experiments $(P^n_{\theta_0 + h/\sqrt n} : h \in \mathbb{R}^k)$ converge to the Gaussian shift experiment. To see it, divide two ratios of the form @eq:cgla-lan. Under $\theta_0 + h_0/\sqrt n$ we have
$$ \ln \frac{dP^n_{\theta_0 + h_j/\sqrt n}}{dP^n_{\theta_0 + h_0/\sqrt n}} = (h_j - h_0)^{\mathsf T} \Delta_n - \tfrac12 h_j^{\mathsf T} I h_j + \tfrac12 h_0^{\mathsf T} I h_0 + o_P(1) , $$
because the laws are contiguous. Also $\Delta_n \Rightarrow N(I h_0, I)$ there, by @cor:cgla-linear. This is the law of $I X$ for $X \sim N(h_0, I^{-1})$.

::: figure fig:cgla-limit-experiment {fig=p7-cgla-limit-experiment width=0.98 panels=3}
The laws of $\sqrt n \, (\frac Sn - \frac12)$ for $S$ heads in $n$ tosses with the chance $\frac12 + \frac{h}{\sqrt n}$, for $h = 0$ (solid) and $h = 1$ (dashed), as chances divided by the distance $1/\sqrt n$ of the points. (a) $n = 10$. (b) $n = 100$. (c) The limit: one observation from $N(h, \frac14)$. The information of one toss at $\frac12$ is $4$.
:::

## Every limit is a rule in the limit

A *randomized statistic* of $X$ is a [[probability-kernel|probability kernel]] $\kappa(x, dt)$ from $\mathbb{R}^k$ to $\mathbb{R}^m$, as in Section 2.2: we observe $X = x$ and draw $T$ from the law $\kappa(x, \cdot)$. The next result is the **asymptotic representation theorem**.

::: theorem thm:cgla-representation (Asymptotic representation) {lean="none: not in Mathlib"}
Let the model have local asymptotic normality at $\theta_0$, an inner point of $\Theta \subseteq \mathbb{R}^k$, with an invertible $I$. Let $T_n$ be statistics with values in $\mathbb{R}^m$. For every $h \in \mathbb{R}^k$ let $T_n \Rightarrow L_h$ under $\theta_0 + h/\sqrt n$. Then there is one probability kernel $\kappa$ from $\mathbb{R}^k$ to $\mathbb{R}^m$ with
$$ L_h(B) = E \, \kappa(X, B) , \quad X \sim N(h, I^{-1}) , $$ {#eq:cgla-representation}
for every $h \in \mathbb{R}^k$ and every Borel set $B$.
:::

::: proof
*A joint limit.* Under $\theta_0$ both $T_n$ and $\Delta_n$ converge in law. So the laws of each are tight by @thm:wconv-prokhorov, and so are the laws of the pairs $(T_n, \Delta_n)$. By the same theorem there is a subsequence along which $(T_n, \Delta_n) \Rightarrow (S, \Delta)$ under $\theta_0$. Here $\Delta \sim N(0, I)$.

*Change to $h$.* Fix $h$. By @eq:cgla-lan and the mapping theorem, along the subsequence,
$$ \Big( T_n , \frac{dP^n_{\theta_0 + h/\sqrt n}}{dP^n_{\theta_0}} \Big) \Rightarrow \big( S , \, e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} \big) \quad \text{under } \theta_0 . $$
The laws are contiguous by @cor:cgla-linear. So @thm:cgla-third-lemma gives the limit law of $T_n$ under $\theta_0 + h/\sqrt n$ along the subsequence. It must be $L_h$:
$$ L_h(B) = E \big[ \mathbf{1}_B(S) \, e^{h^{\mathsf T} \Delta - \frac12 h^{\mathsf T} I h} \big] . $$ {#eq:cgla-all-h}
The subsequence and the pair $(S, \Delta)$ do not depend on $h$.

*The kernel.* Let $X = I^{-1} \Delta$, so $X \sim N(0, I^{-1})$ and $h^{\mathsf T} \Delta = h^{\mathsf T} I X$. Let $\kappa$ be a regular conditional law of $S$ given $X$ (@lem:smod-regular-vector). By @thm:cexp-disintegration $L_h(B)$ is the mean of $\kappa(X, B) \, e^{h^{\mathsf T} I X - \frac12 h^{\mathsf T} I h}$. By @eq:cgla-gauss-ratio this is $\int \kappa(x, B) \, N(h, I^{-1})(dx)$.
:::

::: example ex:cgla-median (The median is the observation plus noise)
Take $N(\theta, 1)$ with $\theta_0 = 0$, and let $T_n$ be $\sqrt n$ times the sample median. The error of the median keeps its law under a shift. So by @prop:sdist-quantile-asymptotic $T_n \Rightarrow N(h, \frac\pi2)$ under $h/\sqrt n$. Here $X \sim N(h, 1)$, and the kernel $\kappa(x, \cdot) = N(x, \frac\pi2 - 1)$ gives these laws. In the limit the median is the mean $X$ of the data plus an independent error of the variance $0.571$.
:::

::: example ex:cgla-threshold (An estimator that rounds to zero)
In the same model let $\hat\theta_n = \bar X$ if $\lvert \bar X \rvert \ge n^{-1/4}$, and $\hat\theta_n = 0$ if not. For every $h$ the statistic $\sqrt n \, \hat\theta_n$ goes to $0$ in probability under $h/\sqrt n$. So $L_h$ and $\kappa(x, \cdot)$ are the mass $1$ at $0$. In the limit the estimator ignores the observation. Its squared error $h^2$ is below $1$, the error of $X$, only for $\lvert h \rvert < 1$.
:::

*What the theorem gives.* Let $\hat\theta_n$ be estimators for which $T_n = \sqrt n \, (\hat\theta_n - \theta_0)$ converges in law under every $\theta_0 + h/\sqrt n$. Let $\ell$ be a bounded continuous loss function on $\mathbb{R}^k$. Then for every $h$ the risk $E_{\theta_0 + h/\sqrt n} \, \ell(T_n - h)$ goes to $\int \ell(t - h) \, L_h(dt)$. The limit is the risk at $h$ of the rule $\kappa$ in the Gaussian shift experiment. So such a sequence has no better limit risk than some randomized rule for one normal observation. The theorem says nothing about sequences without a limit law for some $h$. For tests we use subsequences to remove this restriction.

::: check chk:cgla-representation
1. In the model $N(\theta, 1)$ with $\theta_0 = 0$ and an even $n$ let $T_n$ be $\sqrt n$ times the mean of the first $\frac n2$ data. Find $L_h$ and a kernel.
2. Let $L_h = N(0, 1)$ for every $h$. Give a kernel. What does $T_n$ say about $h$ in the limit?
3. Where does the proof use that $I$ is invertible?
:::
