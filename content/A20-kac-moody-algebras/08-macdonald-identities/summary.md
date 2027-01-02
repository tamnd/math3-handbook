---
title: Summary
---

- Euler's product $\varphi(q) = \prod_{n \ge 1}(1 - q^n)$ has only the coefficients $0$ and $\pm 1$, and its cube has the odd numbers at the triangular numbers (@eq:macd-euler-expansion, @eq:macd-cube-expansion).
- The denominator identity of $\widehat{\mathfrak{sl}}_2$ is Jacobi's triple product in two variables (@thm:macd-triple). The points $\rho - w\rho$ are the points $E(j) = (T_j, T_{j-1})$, and $w \mapsto j$ is a bijection from the infinite dihedral group onto $\mathbb{Z}$.
- Substitutions without a constant term are ring homomorphisms that keep the infinite product (@lem:macd-substitution). They give Euler's pentagonal number theorem (@cor:macd-euler), Jacobi's two identities (@cor:macd-jacobi) and the theta series of Gauss (@cor:macd-gauss). The identity for $\varphi^3$ needs a division by $1 - v$ before $v = 1$.
- For every simple $\dot{\mathfrak{g}}$ the denominator identity of $X_\ell^{(1)}$ becomes the Macdonald identity @eq:macd-identity (@thm:macd-identity). Its sum runs over the lattice $M$, the image of the coroot lattice (@lem:macd-lattice), and each term is $0$ or $\pm$ an irreducible character of $\dot{\mathfrak{g}}$ (@lem:macd-chi).
- With $e^\alpha = 1$ the Macdonald identity gives $\varphi^{\dim \dot{\mathfrak{g}}}$ as a sum of signed dimensions $d(h^\vee\beta)$ (@thm:macd-eta). For $\mathfrak{sl}_3$ this is $\varphi^8$, whose coefficients of $q^{4k+3}$ are $0$ (@eq:macd-phi8).
- The strange formula $|\dot\rho|^2 = h^\vee \dim \dot{\mathfrak{g}}/12$ (@thm:macd-strange) follows from the denominator identity of $\dot{\mathfrak{g}}$, the Laplace operator and the trace $\sum_{\alpha > 0}(\alpha \mid \lambda)^2 = h^\vee|\lambda|^2$ (@lem:macd-trace). With it the exponents of $\eta^{\dim \dot{\mathfrak{g}}}$ are squared lengths (@cor:macd-eta-function).
- The twisted matrix $A_2^{(2)}$ gives the quintuple product identity (@prop:macd-quintuple). The principal specialization at level $3$ gives the product sides of the Rogers-Ramanujan identities (@prop:macd-level-three).
- The triple product and the pentagonal number theorem also have proofs by partitions, and the functions of this chapter are theta functions and modular forms.
- Macdonald proved the identities for all affine root systems, Dyson had found many of them, and Dyson's formula for $\tau(n)$ is the case $\mathfrak{sl}_5$ (@eq:macd-dyson). Lepowsky and Wilson proved the sum sides of Rogers and Ramanujan with the modules of level $3$.
- The program `examples/A20/macdonald` computes both sides of each identity of this chapter as truncated series.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\varphi(q)$ | Euler's product, the product of the factors $1 - q^n$ for $n \ge 1$ | @sec:macd-opening |
| $T_j$ | the number $j(j + 1)/2$, for an integer $j$ | @sec:macd-triple |
| $q$ | the element $e^{-\delta}$ of the affine identities, and elsewhere the variable of the series | @sec:macd-affine |
| $M$ | the lattice spanned by the long roots of $\dot{\mathfrak{g}}$, the image of the coroot lattice | @sec:macd-affine |
| $J(\nu)$ | the alternating sum of the $\varepsilon(\dot w) e^{\dot w\nu}$ over $\dot W$ | @sec:macd-affine |
| $\dot\chi(\lambda)$ | the quotient $J(\lambda + \dot\rho)/J(\dot\rho)$, zero or plus or minus an irreducible character | @sec:macd-affine |
| $n(\beta)$ | the exponent $(\dot\rho \mid \beta) + \frac{h^\vee}{2}\lvert\beta\rvert^2$ of the term of $\beta \in M$ | @sec:macd-affine |
| $d(\lambda)$ | the signed dimension, the product of the $(\lambda + \dot\rho \mid \alpha)/(\dot\rho \mid \alpha)$ over $\alpha > 0$ | @sec:macd-eta |
| $P$ | the product of the linear forms $(\alpha \mid \lambda)$ over the positive roots, a harmonic polynomial | @sec:macd-strange |
| $\eta(q)$ | the series $q^{1/24}\varphi(q)$, Dedekind's eta function | @sec:macd-strange |
| $G(q)$, $H(q)$ | the two products of the Rogers-Ramanujan identities, from $2\Lambda_0 + \Lambda_1$ and $3\Lambda_0$ | @sec:macd-more |
| $\tau(n)$ | Ramanujan's function, the coefficient of $q^n$ in $\eta(q)^{24}$ | @sec:macd-next |
