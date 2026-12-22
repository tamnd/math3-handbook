---
title: Moment generating functions and limits
---

The proof of de Moivre and Laplace used the exact binomial probabilities. For a sum of general variables, the law of $S_n$ is a convolution of $n$ laws, and no formula for it is available. Chapter 9 gave a tool that turns a sum of independent variables into a product: the moment generating function $M_X(t) = \mathbb{E}[e^{tX}]$ (@def:mgf), with $M_{X+Y} = M_X M_Y$ for independent $X$ and $Y$ (@thm:mgf-sum-independent). A product of $n$ equal factors is a power, and powers have limits that we can compute. The missing link is a theorem that turns the convergence of mgfs into convergence in distribution.

## The continuity theorem

::: theorem thm:mgf-continuity (Continuity theorem for moment generating functions)
Let $Z, Z_1, Z_2, \ldots$ be random variables, and let $t_0 > 0$. Suppose that $M_Z(t)$ and each $M_{Z_n}(t)$ are finite for $|t| < t_0$, and that
$$ M_{Z_n}(t) \to M_Z(t) \quad \text{for each } t \in (-t_0, t_0) . $$
Then $Z_n \xrightarrow{d} Z$.
:::

::: lean thm:mgf-continuity
:::

The proof needs a compactness theorem for distribution functions, Helly's selection theorem, and it belongs to Volume P3. Curtiss gave it in 1942 [@curtiss1942], and Billingsley's book has a complete proof [@billingsley1995]. We describe its two ideas.

1. No mass escapes. Fix $0 < s < t_0$. By Markov's inequality applied to $e^{sZ_n}$ and to $e^{-sZ_n}$,
$$ \mathbb{P}(|Z_n| \ge a) \le e^{-sa} \big(M_{Z_n}(s) + M_{Z_n}(-s)\big) . $$
The bracket converges, so it is bounded in $n$. Thus $\mathbb{P}(|Z_n| \ge a)$ is small for a large $a$, uniformly in $n$.
2. Each limit is the same. Helly's theorem gives, for each subsequence of the $Z_n$, a further subsequence that converges in distribution to some variable $W$. Step 1 shows that $W$ is a proper random variable, with no mass at $\pm\infty$, and that $M_W = M_Z$ near 0. By the uniqueness theorem for mgfs (@thm:mgf-uniqueness), $W$ has the law of $Z$. If a sequence of numbers has the property that each subsequence has a further subsequence with the limit $L$, then the sequence itself tends to $L$. Apply this to $F_{Z_n}(x)$ at each point of continuity $x$ of $F_Z$.

The theorem is also true with the characteristic function $\mathbb{E}[e^{itX}]$ instead of the mgf, and then no condition of finiteness is necessary. That version is Lévy's continuity theorem, and @sec:clt-general uses it.

## A limit of powers

The mgf of a sum of $n$ i.i.d. variables is an $n$th power. Its limit comes from a small extension of @prop:elem-exp-limit.

::: lemma lem:clt-exp-limit (Powers with a moving base)
Let $c_n$ be real numbers with $c_n \to c$. Then $\big(1 + \frac{c_n}{n}\big)^n \to e^c$.
:::

::: proof
For large $n$ we have $|c_n| < \frac n2$, so $1 + \frac{c_n}{n} > \frac12$ and the logarithm is defined. For $|y| \le \frac12$, the Taylor expansion of $\ln(1 + y)$ gives $|\ln(1 + y) - y| \le y^2$. With $y = \frac{c_n}{n}$,
$$ \Big| n \ln\Big(1 + \frac{c_n}{n}\Big) - c_n \Big| \le \frac{c_n^2}{n} \to 0 , $$
because $c_n$ is bounded. So $n \ln(1 + \frac{c_n}{n}) \to c$, and the exponential function is continuous.
:::

::: lean lem:clt-exp-limit
:::

The bound $|\ln(1 + y) - y| \le y^2$ for $|y| \le \frac12$ follows from the series $\ln(1 + y) - y = -\frac{y^2}{2} + \frac{y^3}{3} - \cdots$. Its terms after the first have the absolute values at most $\frac{y^2}{2}(|y| + |y|^2 + \cdots) \le \frac{y^2}{2}$.

## Two examples

::: example ex:clt-poisson-normal (A Poisson variable with a large mean)
Let $X_\lambda$ be Poisson with the mean $\lambda$ (@def:poisson), and let $Z_\lambda = \frac{X_\lambda - \lambda}{\sqrt\lambda}$. The mgf of $X_\lambda$ is $\exp(\lambda(e^t - 1))$, so
$$ \ln M_{Z_\lambda}(t) = -t\sqrt\lambda + \lambda\big(e^{t/\sqrt\lambda} - 1\big) = -t\sqrt\lambda + \lambda\Big(\frac{t}{\sqrt\lambda} + \frac{t^2}{2\lambda} + \frac{t^3}{6\lambda^{3/2}} + \cdots\Big) = \frac{t^2}{2} + \frac{t^3}{6\sqrt\lambda} + \cdots . $$
As $\lambda \to \infty$, the right side tends to $\frac{t^2}{2}$, the logarithm of the mgf of the standard normal law (@prop:mgf-normal). The continuity theorem gives $Z_\lambda \xrightarrow{d} Z$. Thus a Poisson count with a large mean is nearly normal. This also follows from the central limit theorem, because a Poisson variable with the mean $n$ is a sum of $n$ independent Poisson variables with the mean 1.
:::

::: example ex:clt-binomial-poisson (The Poisson limit again)
The same method gives the Poisson limit of the binomial law (@thm:poisson-limit). Let $S_n$ be binomial with the parameters $n$ and $\frac{\lambda}{n}$. Its mgf is
$$ M_{S_n}(t) = \Big(1 + \frac{\lambda(e^t - 1)}{n}\Big)^n \to \exp\big(\lambda(e^t - 1)\big) $$
by @lem:clt-exp-limit, with the constant $c_n = \lambda(e^t - 1)$. The limit is the mgf of the Poisson law with the mean $\lambda$, so $S_n$ converges in distribution to that law. Here the limit is discrete. The rescaling is different from the central limit theorem: $p$ changes with $n$, and $S_n$ is not standardized.
:::

::: pitfall pit:clt-mgf-exists (Not every law has an mgf)
The continuity theorem needs mgfs that are finite near 0. Many laws do not have one. The Cauchy law (@def:cauchy-law) has $\mathbb{E}[e^{tX}] = \infty$ for each $t \ne 0$, and so does a Pareto law with the density $3x^{-4}$ for $x \ge 1$, although the second law has a finite variance. For such laws the proof of the next section does not apply. Characteristic functions always exist, since $|e^{itX}| = 1$, and they remove the problem.
:::

::: check chk:clt-mgf-continuity
1. Let $Z_n$ be uniform on $[-\frac1n, \frac1n]$. Compute $M_{Z_n}(t)$ and its limit. What does the continuity theorem say?
2. Use @lem:clt-exp-limit to find $\lim_{n \to \infty} \big(1 - \frac{2}{n} + \frac{1}{n^2}\big)^n$.
3. Why does the Pareto law with the density $3x^{-4}$ on $[1, \infty)$ have a finite variance but no mgf?
:::
