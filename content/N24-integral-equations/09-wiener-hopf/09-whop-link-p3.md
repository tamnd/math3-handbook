---
title: "Link: random walks"
---

This section connects the factors of this chapter with random walks from P3. Nothing later depends on it.

## The first time above the start {#sec:whop-link-walk link=P3}

Let $X_1, X_2, \dots$ be independent real random variables with the same density $f$. The random walk $S_n = X_1 + \cdots + X_n$ starts at $S_0 = 0$. Its [[characteristic-function]] is $\mathbb{E}[e^{i\omega S_n}] = \varphi(\omega)^n$ with $\varphi = \hat f$. In our notation $\varphi$ is the transform @eq:whop-transform of the density, with the same sign in the exponent as in P3 (@def:chf-characteristic).

Let $N$ be the first $n \ge 1$ with $S_n > 0$, and $N = \infty$ if there is no such $n$. At what time does the walk come above its start for the first time, and how high is it then? The function
$$ \alpha(\omega) = \mathbb{E} \big[ \zeta^N e^{i\omega S_N} ; \, N < \infty \big] , \qquad 0 < \zeta < 1 , $$ {#eq:whop-walk}
contains the answer to both questions. Here $\mathbb{E}[Y; A]$ is the mean of $Y$ on the event $A$ and 0 outside. We can imagine that the walk stops at each step with the probability $1 - \zeta$, as in @sec:whop-opening.

::: proposition prop:whop-walk (The factors of a random walk) {lean="none: rests on thm:whop-factorization"}
For $0 < \zeta < 1$ the symbol $\sigma = 1 - \zeta\varphi$ has the winding number 0, and its factors are
$$ \sigma_+(\omega) = 1 - \alpha(\omega) , \qquad \frac{1}{\sigma_-(\omega)} = \sum_{n=0}^\infty \zeta^n \, \mathbb{E} \big[ e^{i\omega S_n} ; \, N > n \big] . $$ {#eq:whop-walk-factors}
Moreover
$$ 1 - \mathbb{E} \big[ \zeta^N e^{i\omega S_N} ; \, N < \infty \big] = \exp \Big( {-\sum_{n=1}^\infty \frac{\zeta^n}{n} \, \mathbb{E} \big[ e^{i\omega S_n} ; \, S_n > 0 \big]} \Big) . $$ {#eq:whop-spitzer}
:::

::: proof
Since $|\zeta\varphi| \le \zeta < 1$, the values of $\sigma$ are in a disc with the center 1 that does not contain 0. So $\kappa = 0$, and the factorization $\sigma = \sigma_- \sigma_+$ exists. Let $Q(\omega)$ be the sum in @eq:whop-walk-factors. The step $X_{n+1}$ is independent of $S_1, \dots, S_n$, and the event $N > n$ depends only on these. So
$$ \zeta\varphi(\omega) \, \zeta^n \, \mathbb{E} \big[ e^{i\omega S_n} ; N > n \big] = \zeta^{n+1} \, \mathbb{E} \big[ e^{i\omega S_{n+1}} ; N > n \big] , $$
and this is the sum of the parts with $N = n + 1$ and with $N > n + 1$:
$$ \zeta^{n+1} \, \mathbb{E} \big[ e^{i\omega S_{n+1}} ; N = n + 1 \big] + \zeta^{n+1} \, \mathbb{E} \big[ e^{i\omega S_{n+1}} ; N > n + 1 \big] . $$
The sum over $n \ge 0$ is $\zeta\varphi Q = \alpha + Q - 1$, that is, $\sigma Q = 1 - \alpha$.

For $N = n$ the value $S_n$ is positive, and its law on this event has a density. So $\alpha$ is the transform of an integrable function on $(0, \infty)$ with the integral at most $\zeta$. Hence $1 - \alpha \in \mathcal{W}_+$. For $N > n$ we have $S_n \le 0$, so $Q \in \mathcal{W}_-$ with the limit 1. From $\sigma Q = 1 - \alpha$ we get $\sigma_- Q = \frac{1 - \alpha}{\sigma_+}$. The left side is in $\mathcal{W}_-$ and the right side is in $\mathcal{W}_+$, so both are constant, and the constant is 1. This is @eq:whop-walk-factors.

For the last formula we use the logarithm. The series $\ell = -\sum_{n \ge 1} \frac1n (\zeta\varphi)^n$ converges in $\mathcal{W}$, and $e^\ell = \sigma$. As in the proof of @thm:whop-factorization, $\sigma_+$ is the exponential of the part of $\ell$ on $(0, \infty)$. The function $\varphi^n$ is the transform of the density of $S_n$. So its part on $(0, \infty)$ has the transform $\mathbb{E}[e^{i\omega S_n}; S_n > 0]$.
:::

The formula @eq:whop-spitzer is an identity of Spitzer [@spitzer1956; @feller1971]. The left side asks for the *first* time above 0, and this is a question about the whole path. The right side needs only the law of $S_n$ for each single $n$.

## A law that does not depend on the density {#sec:whop-link-symmetric}

Let the density $f$ be even. Then $\mathbb{P}(S_n > 0) = \frac12$ for each $n$. We put $\omega = 0$ in @eq:whop-spitzer. The exponent is $-\frac12 \sum \frac{\zeta^n}{n} = \frac12 \log(1 - \zeta)$, so
$$ \mathbb{E}[\zeta^N; \, N < \infty] = 1 - \sqrt{1 - \zeta} = \frac\zeta2 + \frac{\zeta^2}{8} + \frac{\zeta^3}{16} + \frac{5\zeta^4}{128} + \cdots $$
So $\mathbb{P}(N = 1) = \frac12$, $\mathbb{P}(N = 2) = \frac18$ and $\mathbb{P}(N = 3) = \frac1{16}$ for *each* even density. For $\zeta \to 1$ we get $\mathbb{P}(N < \infty) = 1$. The derivative of $1 - \sqrt{1 - \zeta}$ is not bounded, so the mean of $N$ is infinite.

This explains the edge value of @sec:whop-opening once more. The particle there starts at $x = 0$ and goes on with the probability $\zeta = \frac34$. The mean number of its visits is $\sum_n \zeta^n \, \mathbb{P}(S_1, \dots, S_n > 0)$. By symmetry this is $\sum_n \zeta^n \, \mathbb{P}(N > n) = \frac{1}{\sigma_-(0)}$, and
$$ \frac{1}{\sigma_-(0)} = \frac{1 - \mathbb{E}[\zeta^N; \, N < \infty]}{1 - \zeta} = \frac{1}{\sqrt{1 - \zeta}} = 2 . $$
The jumps can have any even density. In a test with 300 000 particles for each of two laws, the mean number of visits was 1.9951 for the density $\frac12 e^{-|t|}$ and 1.9965 for normal jumps. The standard error of these means is about 0.004.

Milne's equation is the case $\zeta = 1$ of this picture. A light particle that starts at the depth $x$ and goes from one absorption to the next one makes a random walk with the density $\frac12 E_1(|x|)$. It leaves the star with the probability 1, but the mean number of its steps is infinite. The relation between the equation of the half-line and random walks is the subject of a paper of Spitzer [@spitzer1957].
