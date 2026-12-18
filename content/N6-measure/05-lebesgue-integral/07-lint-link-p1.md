---
title: "Link: expectation as an integral"
---

Volume P1 defined the expectation of a random variable through staircases and left one step to this volume. With the integral of this chapter, that step is now a short proof.

## Expectation in the language of measure {#sec:lint-probability link=P1}

### The expectation is an integral

A [[random-variable|random variable]] $X$ on a probability space $(\Omega, \mathcal{F}, \mathbb{P})$ is a measurable function, and $\mathbb{P}$ is a measure with $\mathbb{P}(\Omega) = 1$. P1 defines the [[expectation]] of $X \ge 0$ in @def:expectation-general as $\lim_n \mathbb{E}[\psi_n(X)]$, with $\psi_n(x) = \min(n, 2^{-n} \lfloor 2^n x \rfloor)$. The function $\psi_n(X)$ is the staircase $\varphi_n$ of @thm:mfn-simple-approx, and its expectation $\sum_v v \, \mathbb{P}(\psi_n(X) = v)$ is the integral of a simple function of @def:lint-simple-integral. The staircases increase to $X$, so @thm:lint-simple-increasing gives
$$ \mathbb{E}[X] = \lim_{n \to \infty} \int \varphi_n \, d\mathbb{P} = \int_\Omega X \, d\mathbb{P} . $$
P1 calls $X$ [[integrable-random-variable|integrable]] when $\mathbb{E}[|X|] < \infty$, and sets $\mathbb{E}[X] = \mathbb{E}[X^+] - \mathbb{E}[X^-]$. This is @def:lint-integrable and @def:lint-integral for the measure $\mathbb{P}$.

### The step left open in P1

Part 1 of @thm:exp-general-agrees says that $\mathbb{E}[Y_n] \to \mathbb{E}[X]$ when $Y_n \ge 0$ have finitely many values and increase to $X$. Each $Y_n$ is a simple function, and $\mathbb{E}[Y_n] = \int Y_n \, d\mathbb{P}$. So part 1 is @thm:lint-simple-increasing with $\mu = \mathbb{P}$, and the expectation does not depend on the choice of the staircases. The proof of @thm:linearity-expectation in P1 used this part, so the linearity of the expectation for all integrable random variables is now proved. It is also @thm:lint-linear.

### Distributions and inequalities

The [[distribution]] $\mu_X$ of $X$ is the image measure $X_*\mathbb{P}$ of @def:mfn-image. Part 1 of @prop:lint-translation gives
$$ \mathbb{E}[g(X)] = \int_\Omega g(X) \, d\mathbb{P} = \int_{\mathbb{R}} g \, d\mu_X $$
for measurable $g \ge 0$, and for every $g$ with $\mathbb{E}[|g(X)|] < \infty$. So the expectation of $g(X)$ depends only on the distribution of $X$, as P1 noted. Markov's inequality of P1 (@thm:markov-inequality) is @prop:lint-markov with $\mu = \mathbb{P}$. A random variable with values in $[-\infty, \infty]$ and $\mathbb{E}[|X|] < \infty$ is finite almost surely by @prop:lint-finite-ae.

::: check chk:lint-link-p1
1. Let $X$ take the values $1, 2, 3$ with probabilities $\frac12, \frac13, \frac16$. Write $\mathbb{E}[X]$ as the integral of a simple function.
2. Let $X$ be uniform on $[0, 1]$, so $\mu_X$ is Lebesgue measure on $[0, 1]$. Compute $\mathbb{E}[X^2]$ with @prop:lint-translation.
3. If $\mathbb{E}[X^2] = 0$, what can you say about $X$?
:::
