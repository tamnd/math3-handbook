---
title: Hilbert's seventh problem
---

Is the number $2^{\sqrt2} = 2.66514\ldots$ algebraic? The function $2^x$ has algebraic values at all fractions. At $x = p/q$ the value is a root of $y^q - 2^p$. The point $\sqrt2$ is algebraic too, but no polynomial for $2^{\sqrt2}$ comes to mind. @fig:dgsc-power shows the graph.

In 1900 Hilbert put this question on his list of problems. **Hilbert's seventh problem** asks for a proof that $\alpha^\beta$ is transcendental, or at least irrational, if $\alpha$ is algebraic and $\beta$ is algebraic and irrational. He named $2^{\sqrt2}$ and $e^\pi$ as examples [@hilbert1902b]. It is told that he still thought it harder than the Riemann hypothesis in a lecture of about 1920 [@reid1970]. The order was different: $2^{\sqrt2}$ was settled in 1930 and the general case in 1934.

## The theorem

A power with a complex exponent has many values. Let $\alpha \neq 0$. A value of $\alpha^\beta$ is a number $e^{\beta\lambda}$, where $\lambda$ is a complex number with $e^\lambda = \alpha$. Each such $\lambda$ is a value of $\log\alpha$, and two of them differ by a multiple of $2\pi i$. For $\alpha > 0$ we write $\log\alpha$ for the real value unless we say something else.

::: theorem thm:dgsc-main (Gelfond-Schneider theorem) {lean="none: not in Mathlib; the integral formulas and Siegel's lemma are there"}
Let $\alpha$ and $\beta$ be algebraic numbers with $\alpha \neq 0, 1$ and $\beta \notin \mathbb{Q}$. Then each value of $\alpha^\beta$ is transcendental.
:::

This is the **Gelfond-Schneider theorem**. All conditions are necessary. For $\alpha = 0$ there is no logarithm. The value $1^\beta = e^{\beta \cdot 0} = 1$ is algebraic, and for rational $\beta = p/q$ each value $w$ of $\alpha^\beta$ satisfies $w^q = \alpha^p$. The proof takes the rest of the chapter up to @sec:dgsc-proof. It works with the logarithm $\lambda$ and not with $\alpha$, and it needs only $\lambda \neq 0$.

::: proposition prop:dgsc-logarithms (The form with logarithms) {lean="none: a restatement of a theorem that is not in Mathlib"}
@thm:dgsc-main is equivalent to the following statement. Let $\lambda \neq 0$ be a complex number for which $e^\lambda$ is algebraic, and let $\beta$ be an algebraic number that is not rational. Then $e^{\beta\lambda}$ is transcendental.
:::

::: proof
Suppose that the statement is true, and let $\alpha \neq 0, 1$. Each value $\lambda$ of $\log\alpha$ is nonzero, because $e^0 = 1 \neq \alpha$. So each value $e^{\beta\lambda}$ of $\alpha^\beta$ is transcendental.

Now suppose that @thm:dgsc-main is true, and let $\lambda$ and $\beta$ be as in the statement. If $e^\lambda \neq 1$, then $e^{\beta\lambda}$ is a value of $\alpha^\beta$ for $\alpha = e^\lambda$, and the theorem applies. If $e^\lambda = 1$, then $\lambda = 2\pi ik$ with an integer $k \neq 0$. The number $e^{\beta\pi i}$ is a value of $(-1)^\beta$, so it is transcendental. We have
$$ e^{\beta\lambda} = \bigl(e^{\beta\pi i}\bigr)^{2k} . $$
If this were algebraic, then its inverse would be algebraic too, and $e^{\beta\pi i}$ would be a root of $x^{2\lvert k\rvert} - c$ with an algebraic $c$. So it would be algebraic (@prop:aclo-qbar-closed), a contradiction.
:::

The form with logarithms contains one case more. The base may be $\alpha = 1$ if we take a logarithm that is not $0$, for example $\lambda = 2\pi i$. So $e^{2\pi i\sqrt2}$ is transcendental. It is a value of $1^{\sqrt2}$.

::: example ex:dgsc-first-values (Three numbers)
The number $2^{\sqrt2}$ is transcendental, with $\alpha = 2$ and $\beta = \sqrt2$. The number $\sqrt2^{\sqrt2} = 1.63252\ldots$ is its square root, and it is transcendental for the same reason. For $e^\pi$ take $\lambda = i\pi$ and $\beta = -i$. Then $e^\lambda = -1$ and $\beta\lambda = \pi$, so $e^\pi = 23.14069\ldots$ is a value of $(-1)^{-i}$. The exponent $-i$ is algebraic and not rational, so $e^\pi$ is transcendental.
:::

## Why the integrals of Chapter 4 do not help

Write $2^{\sqrt2} = e^{\sqrt2\log2}$. The theorem of Lindemann and Weierstrass needs an algebraic exponent. But $\log2$ is transcendental, and so is $\sqrt2\log2$ (@cor:dlwt-functions). As @pit:dlwt-exponent says, that theorem is silent here.

Can we repair the proof? Hermite's integral @eq:dliu-hermite-identity produces the values $F(\alpha_k)$ of a polynomial at the exponents. They are algebraic only if the exponents are. For the exponent $\sqrt2\log2$ we would get polynomials in the unknown number $\log2$, and no inequality for algebraic numbers applies to them.

The new idea is to look at two functions and not at one number. Suppose that $\gamma = 2^{\sqrt2}$ is algebraic. The functions $x$ and $2^x$ then have algebraic values at *all* points $s + t\sqrt2$ with integers $s$ and $t$, because $2^{s + t\sqrt2} = 2^s\gamma^t$. So a polynomial in $x$ and $2^x$ has algebraic values at many points. We show that this is too much. Such a function is small if it has many zeros, and an algebraic number that is not zero cannot be too small. There are two versions of this idea. Schneider uses $x$ and $\alpha^x$ at the points $s + t\beta$. We do that in @sec:dgsc-real for real numbers. Gelfond uses $\alpha^x$ and $\alpha^{\beta x}$ at the integers, with derivatives. That proof, in @sec:dgsc-gelfond and @sec:dgsc-proof, gives the whole theorem.

Both proofs need two tools. The first one is a lower bound for algebraic numbers, and the second one gives small integer solutions of linear equations.

::: check chk:dgsc-opening
1. Which numbers are values of $1^{\sqrt2}$, and which of them are algebraic?
2. Is $(\sqrt3)^{1/\sqrt3}$ transcendental? What about $8^{\log_23}$?
3. Is $i^{\sqrt[3]{2}}$ transcendental for each value of the power?
:::
