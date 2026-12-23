---
title: Siegel's theorem and the Siegel-Walfisz theorem
---

Chapter 5 shares the primes in a fair way: each class $a$ modulo $q$ with $\gcd(a, q) = 1$ gets the part $\frac{1}{\varphi(q)}$ of them. But that theorem fixes $q$ first and then lets $x$ grow. Many problems cannot wait. They need the primes in the classes modulo $q = 1000$ or $q = \log^5 x$ at the same moment when $x$ is reached.

::: figure fig:ansg-opening {fig=t3-ansg-opening width=0.95}
The function $\psi(x; 163, a)$ minus its share $\frac{x}{162}$, for all $162$ classes $a$ and $10^3 \le x \le 10^6$ (thin lines). The thick line is the class $a = 1$, and the dashed lines are $\pm \sqrt x$. No class leaves the dashed region here.
:::

How large may $q$ be, compared with $x$, if we want the equal share with a small error? The computation in @fig:ansg-opening is far better than what anyone can prove. The proof has one enemy, the exceptional zero of Chapter 6. Siegel found in 1935 how to push this zero away from $1$, and he paid with a constant that his proof does not let us compute.

## Goals

After this chapter you can:

- write $\psi(x; q, a)$ with its main term, the term of an exceptional zero and an error, for $q$ up to $e^{\sqrt{\log x}}$;
- prove Siegel's lower bound $L(1, \chi) \ge C(\varepsilon) q^{-\varepsilon}$ with a product of four L-functions;
- say why the constant $C(\varepsilon)$ is not effective, and what this means for a theorem that uses it;
- prove the theorem of Siegel and Walfisz for $q \le (\log x)^A$ and use it;
- translate a bound for $L(1, \chi)$ into a bound for class numbers;
- count the ways to write a number as a prime plus a squarefree number.

## Prerequisites

The chapter uses the characters and the bound for $L(s, \chi)$ in $\sigma > 0$ from Chapter 4, and the positive numbers $r(n) = \sum_{d \mid n} \chi(d)$ from Section 5.4. From Chapter 6 it uses the zero-free region with its [[exceptional-zero|exceptional zero]], and from Chapter 7 the explicit formula for $\psi(x, \chi)$. From N5 you need Taylor series and Cauchy's bound for their coefficients.

As before, $\log$ is the natural logarithm, $p$ is a prime, $s = \sigma + it$, and $\chi_0$ is the principal character. The function $\psi(x; q, a)$ is the sum of $\Lambda(n)$ over the $n \le x$ with $n \equiv a \pmod q$. The functions $\theta(x; q, a)$ and $\pi(x; q, a)$ are the sum of $\log p$ and the number of the primes $p \le x$ in the class. In this chapter some constants cannot be computed from the proofs, and the text says so each time.
