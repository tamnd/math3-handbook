---
title: Summability methods
---

The series $1 - 1 + 1 - 1 + \cdots$ has the partial sums $1, 0, 1, 0, \dots$, so it has no sum. But a calculation that uses it often gives the right answer if we put the value $\frac12$ in its place. @fig:smby-grandi shows three reasons for this number. The means of the first partial sums tend to $\frac12$. The means with binomial weights are equal to $\frac12$ from the second one on. And the sums of the power series $1 - x + x^2 - \cdots$ tend to $\frac12$ when $x$ tends to 1 from the left.

::: figure fig:smby-grandi {fig=n23-smby-grandi width=0.85}
The series $1 - 1 + 1 - 1 + \cdots$. Hollow circles: the partial sums $s_n$ for $0 \le n \le 20$. Dots: the means $\frac{1}{n + 1}(s_0 + \dots + s_n)$; at $n = 0$ the circle covers the dot. Squares: the means $2^{-n} \sum_k \binom nk s_k$, which are $\frac12$ for $n \ge 1$. Solid curve: the power series $\frac{1}{1 + x}$ at $x = 1 - \frac{1}{n + 1}$.
:::

This chapter studies such rules. A good rule must give each convergent series its old sum. For rules that take means with the entries of a matrix, a theorem of Silverman and Toeplitz says exactly when this is true, and its proof needs the theorem of Banach and Steinhaus.

Then we compare the classical rules. The means of Cesàro have an order $k$, and a larger order sums more series. Abel's rule is stronger than all of them. It gives the values of the zeta function at every complex number from the alternating series $1 - 2^{-s} + 3^{-s} - \cdots$. Borel's rule sums $1 + z + z^2 + \cdots$ in the half-plane $\operatorname{Re} z < 1$. Euler's rule is also a tool for convergent series: eleven terms of $1 - \frac12 + \frac13 - \cdots$ give $\ln 2$ with an error of $4 \cdot 10^{-5}$, and the plain sum of the same terms has an error of 0.04. The last section explains the number $-\frac1{12}$ that people attach to $1 + 2 + 3 + \cdots$, and it proves that no rule with two natural properties gives this series a sum.

## Goals

After this chapter you can:

- decide whether a matrix gives a regular summability method, and find a bounded sequence that it does not sum;
- compute Cesàro means of any order $k > -1$, and show that a series is not summable $(C, k)$ from the size of its terms;
- find the Abel sum of $\sum (-1)^{n-1} n^{-s}$ for every complex $s$;
- say for which $z$ the methods of Cauchy, Abel, Euler and Borel sum the geometric series;
- speed up an alternating series with the Euler transform, and bound the error;
- replace a sharp upper limit of a sum by a cutoff function, and find the constant term of the result;
- decide whether two methods can give different sums.

## Prerequisites

From N1 you need series, the [[cauchy-product]] (@thm:cauchy-product) and Abel's theorem on power series (@thm:abel). From N8 you need the [[cesaro-mean]] (@def:fejr-cesaro-mean), the [[abel-mean]] (@def:fejr-abel-mean) and Fejér's theorem (@thm:fejr-fejer).

From N7 you need the [[banach-steinhaus-theorem]] (@thm:omap-banach-steinhaus). From N3 you need functions of [[bounded-variation]] (@def:bv-bounded-variation) and the test of Weierstrass (@prop:nsp-m-test). From N6 you need dominated convergence and the theorems of Tonelli and Fubini (@thm:mct-dominated, @thm:fub-tonelli, @thm:fub-fubini). We use them for functions with complex values, by looking at the real part and the imaginary part.

From N5 you need the [[identity-theorem]] (@thm:cif-identity), Weierstrass's theorem on limits (@thm:cif-weierstrass), holomorphic integrals (@prop:cif-integral-holomorphic), the [[gamma-function]] (@thm:gz-gamma-product) and the [[riemann-zeta-function]] on the whole plane (@thm:gz-functional-equation). From this volume you need the formula of Euler and Maclaurin (@thm:eums-euler-maclaurin), and only in @sec:smby-cutoff.

All series have complex terms if we do not say otherwise. For $x > 0$, $\ln x$ is the natural logarithm, and $x^s = e^{s \ln x}$ for complex $s$. The symbol $\varepsilon \to 0+$ means that $\varepsilon$ tends to 0 through positive numbers.
