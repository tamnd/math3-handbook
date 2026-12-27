---
title: "Link: coefficients of power series"
---

The coefficient of $z^n$ in a power series is an integral over a circle. D2 estimates such integrals in combinatorics, and the saddle points of this chapter come back there.

## The saddle point bound {#sec:sdpt-link-bound link=D2}

Let $f(z) = \sum a_n z^n$ have coefficients $a_n \ge 0$ and the radius of convergence $\rho > 0$. For each $r \in (0, \rho)$ the sum $f(r) = \sum a_k r^k$ is at least its term $a_n r^n$. So
$$ a_n \le \inf_{0 < r < \rho} \frac{f(r)}{r^n} . $$ {#eq:sdpt-saddle-bound}
D2 calls this the [[saddle-point-bound]] (@thm:acf-saddle-bound). The name fits this chapter. By Cauchy's formula $a_n = \frac{1}{2\pi i} \oint f(z) \, z^{-n} \, \frac{dz}z$, and $\ln f(z) - n \ln z$ has a zero of its derivative on the positive axis where $\frac{r f'(r)}{f(r)} = n$. If there is such an $r$, it gives the minimum of $\frac{f(r)}{r^n}$ on the axis. In the direction of the circle it is a maximum of the modulus. So the point $r$ is a saddle point, and the best circle goes through it at a right angle to the axis. The [[saddle-point-method]] of D2 (@sec:acf-saddle-point) keeps a neighborhood of this point and gets the asymptotic size of $a_n$.

There is one difference from @thm:sdpt-saddle. Our theorem has an exponent $x f$ with a fixed function $f$. For $a_n$ with a fixed $f$ the exponent is $\ln f(z) - n \ln z$, and the saddle point moves with $n$. So D2 needs more hypotheses on $f$, and it gets them from Hayman's theorem (@thm:acf-saddle-point). For the coefficients of a power $\phi(z)^n$ the exponent is $n \, (\ln \phi(z) - \ln z)$ for the coefficient of $z^n$. Then the function is fixed, and @thm:sdpt-saddle applies directly.

::: example ex:sdpt-link-central (The two bounds for a central coefficient)
The coefficient of $z^n$ in $(1 + z)^{2n}$ is $\binom{2n}n$. The minimum of $\frac{(1 + r)^{2n}}{r^n}$ is at $r = 1$, so @eq:sdpt-saddle-bound gives $\binom{2n}n \le 4^n$. The circle $z = e^{i\theta}$ through the saddle point 1 gives the integral of @ex:sdpt-binomial after the substitution $\theta \mapsto 2\theta$, and the method adds the factor $\frac{1}{\sqrt{\pi n}}$. For $n = 50$ this factor is $0.0798$.
:::

::: check chk:sdpt-link-coefficients
1. Use @eq:sdpt-saddle-bound for $f(z) = e^z$. Which lower bound for $n!$ do you get?
2. Which factor is missing in it, compared with Stirling's formula?
:::
