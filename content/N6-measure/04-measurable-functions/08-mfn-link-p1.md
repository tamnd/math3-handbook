---
title: "Link: random variables and their laws"
---

P1 built probability on random variables, their laws and their distribution functions. This section reads those three ideas in the language of this chapter. The later chapters do not depend on it.

## Random variables in the language of measure {#sec:mfn-probability link=P1}

### Random variables are measurable functions

A [[random-variable|random variable]] (@def:random-variable) on a probability space $(\Omega, \mathcal{F}, \mathbb{P})$ is a measurable map $X : \Omega \to \mathbb{R}$ in the sense of @def:mfn-measurable, with $\mathcal{F}$ on $\Omega$ and the Borel sets on $\mathbb{R}$. P1 proved that the half-lines are enough, @prop:rv-halflines. This is @prop:mfn-test-sets with the sets $\{X \le x\}$ in place of the sets $\{f > t\}$.

The theorems of this chapter then give P1 its working rules. If $X$ and $Y$ are random variables, so are $X + Y$, $XY$, $\max(X, Y)$ and $g(X)$ for each Borel function $g$, by @thm:mfn-operations and @prop:mfn-composition. If $X_1, X_2, \dots$ are random variables, then $\sup_n X_n$ and $\limsup_n X_n$ are random variables with values in $\overline{\mathbb{R}}$ (@thm:mfn-limits). The set where the sequence converges is an event (@exr:mfn-convergence-set), so the probability in the definition of [[almost-sure-convergence|almost sure convergence]] (@def:almost-sure-convergence) has a meaning.

### The law is the image measure

The [[distribution|law]] of $X$ is $\mu_X(B) = \mathbb{P}(X \in B)$ (@def:distribution). Since $\{X \in B\} = X^{-1}(B)$,
$$ \mu_X = X_*\mathbb{P} , $$
the image of $\mathbb{P}$ under $X$. By @prop:mfn-image-measure it is a probability on the Borel sets of $\mathbb{R}$. By the same proposition, the law of $g(X)$ for a Borel function $g$ is
$$ \mu_{g(X)} = (g \circ X)_*\mathbb{P} = g_*\mu_X . $$
So the law of $g(X)$ depends only on $g$ and the law of $X$, and not on the space $\Omega$. For example, let $U$ be uniform on $[0, 1]$, so $\mu_U = m$ on $[0, 1]$. The law of $U^2$ is the image of $m$ under $x \mapsto x^2$. This is the measure $\nu$ of @fig:mfn-image, with the [[density]] $\frac{1}{2\sqrt{y}}$ on $(0, 1]$ (@def:density).

The [[distribution-function|distribution function]] of $X$ is $F_X(x) = \mu_X((-\infty, x])$ (@def:distribution-function). So it is the distribution function of the measure $\mu_X$, in the sense of Chapter 3. The distribution function $\lambda_X$ of @sec:mfn-image is the tail of $|X|$:
$$ \lambda_X(t) = \mathbb{P}(|X| > t) = 1 - F_{|X|}(t) . $$
The inverse transform of P1 (@thm:inverse-transform) is the statement $G_*m = \mu_F$ of @sec:mfn-image: the quantile function $G$ carries the uniform law on $(0, 1)$ to the law with distribution function $F$.

### Almost sure convergence is nearly uniform

A probability space has finite measure, so Egorov's theorem applies to it. If $X_n \to X$ almost surely, then for each $\varepsilon > 0$ there is an event $A$ with $\mathbb{P}(A) > 1 - \varepsilon$ on which $X_n \to X$ uniformly. Then for each $\delta > 0$ there is an $N$ with $|X_n - X| < \delta$ on $A$ for all $n \ge N$, so $\mathbb{P}(|X_n - X| \ge \delta) \le \varepsilon$ for $n \ge N$. This proves again that almost sure convergence implies convergence in probability (@prop:as-implies-probability). The typewriter sequence of @ex:lln-typewriter converges at no point, so Egorov's theorem says nothing about it.

::: check chk:mfn-link-p1
1. Let $U$ be uniform on $[0, 1]$ and $X = 2U$. Write the law of $X$ as an image measure and find $\mu_X([0, 1])$.
2. Let $X$ take the values $1$ and $-1$ with probability $\frac12$ each. Find the law of $X^2$.
:::
