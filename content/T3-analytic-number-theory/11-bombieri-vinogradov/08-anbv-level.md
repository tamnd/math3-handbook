---
title: The level of distribution
---

How far does the sum of the errors stay small? The answer is a number between 0 and 1.

## A name for the exponent

::: definition def:anbv-level (Level of distribution)
Let $0 < \theta \le 1$. The primes have the [[level-of-distribution|**level of distribution**]] $\theta$ if for all $\varepsilon > 0$ and $A > 0$ and all $x \ge 3$
$$ \sum_{q \le x^{\theta - \varepsilon}} \ \max_{\gcd(a, q) = 1} \Big| \pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)} \Big| = O_{A, \varepsilon}\Big( \frac{x}{(\log x)^A} \Big) . $$ {#eq:anbv-level}
:::

This is a property of $\theta$. If the primes have the level $\theta$, they have every smaller level. In these words the Bombieri-Vinogradov theorem says that *the primes have the level $\frac12$*, by @cor:anbv-pi-form: for each $B$ we have $x^{1/2 - \varepsilon} \le \sqrt x \, (\log x)^{-B}$ when $x$ is large. The generalized Riemann hypothesis gives no better level by @eq:anbv-under-grh.

::: pitfall pit:anbv-level-definitions
Some authors leave out the $\varepsilon$ and ask for the sum over $q \le x^\theta$. Then the theorem says that every $\theta < \frac12$ is a level. Check which form a paper uses before you compare numbers.
:::

## The conjecture

If the errors were random with the size $\sqrt{x / q}$, their sum for $q \le Q$ would be about $\sqrt{xQ}$. This is smaller than $x$ for all $Q$ up to $x$ divided by powers of the logarithm. So we can hope for more than $\frac12$. The [[elliott-halberstam-conjecture|**Elliott-Halberstam conjecture**]] says that *the primes have the level 1* [@elliotthalberstam1970]. In other words, for every fixed $\theta < 1$ the sum over $q \le x^\theta$ is $O_{A, \theta}(x (\log x)^{-A})$.

Could one replace $x^{1 - \varepsilon}$ by $x (\log x)^{-B}$? Elliott and Halberstam had asked about this range, and the random model would allow it. The answer is no. Friedlander and Granville take one integer $a$ and add the errors $|\psi(x; q, a) - \frac{x}{\varphi(q)}|$ over the $q \le x (\log x)^{-B}$ that are prime to $a$. For every fixed $B > 0$ there are arbitrarily large $x$ and $a$ for which this sum is at least a positive constant times $x$ [@friedlandergranville1989]. In such a range a class has only a few primes, a power of $\log x$ of them. Maier's method finds long rows of classes that all have too many primes or too few. The conjecture for each fixed $\theta < 1$ is still open.

::: figure fig:anbv-levels {fig=t3-anbv-levels width=0.95}
Exponents $\theta$ of $Q = x^\theta$. Up to $\frac12$: the Bombieri-Vinogradov theorem. Up to $\frac12 + \frac{1}{584}$: smooth moduli and the classes that Zhang needs. Up to $\frac47$: one fixed class and special weights. Up to 1: the conjecture of Elliott and Halberstam.
:::

## Moduli beyond the square root

No level larger than $\frac12$ is proved. But there are results with moduli beyond $\sqrt x$, if we ask for less than the maximum over all classes and the absolute values. @fig:anbv-levels shows two of them. We state them without proof.

Bombieri, Friedlander and Iwaniec fix one integer $a \ne 0$. They study sums of $\lambda(q) \big( \psi(x; q, a) - \frac{x}{\varphi(q)} \big)$ over $q \le Q$ with $\gcd(a, q) = 1$, where the weights $\lambda(q)$ have special forms. For weights that factor well they reach $Q = x^{4/7 - \varepsilon}$. For the constant weight $\lambda(q) = 1$ the errors may cancel, and they reach $Q = x (\log x)^{-B}$ with $B$ depending on $A$. This gives a second main term in the problem of Titchmarsh and an error smaller than $x$ by any power of $\log x$ [@bfi1986].

## Small gaps between primes

Why does it matter whether the level is larger than $\frac12$? Goldston, Pintz and Yıldırım found a sieve for pairs of primes in which the level decides [@goldston2009]:

- if the primes have a level $\theta > \frac12$, then there is a constant $H(\theta)$ such that infinitely many pairs of primes differ by at most $H(\theta)$;
- under the Elliott-Halberstam conjecture infinitely many pairs of primes differ by at most 16;
- without a hypothesis, $\liminf \frac{p_{n + 1} - p_n}{\log p_n} = 0$, where $p_n$ is the $n$th prime.

The theorem of this chapter stands exactly at the edge of the first statement. Zhang went over the edge. He proved a sum like @eq:anbv-level for moduli up to $x^{1/2 + 1/584}$, but only for squarefree $q$ whose primes are all smaller than a small fixed power of $x$, and only for the classes that the sieve needs. He concluded that infinitely many pairs of primes differ by less than $7 \cdot 10^7$ [@zhang2014].

Maynard changed the weights of the sieve, and then every level $\theta > 0$ is enough. With the Bombieri-Vinogradov theorem he proved that infinitely many pairs differ by at most 600. Under the Elliott-Halberstam conjecture his bound is 12 [@maynard2015].

::: check chk:anbv-level
1. Suppose that the primes have the level $\theta$. Show from @def:anbv-level that they have the level $\theta'$ for every $0 < \theta' < \theta$.
2. Why does @thm:anbv-bdh not prove the level 1?
3. What is conjectured for $Q = x^{0.99}$, and what is known for $Q = x (\log x)^{-10}$?
:::
