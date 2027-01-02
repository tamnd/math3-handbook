---
title: The Macdonald identities and Jacobi's triple product
---

Euler's product $(1 - q)(1 - q^2)(1 - q^3)\cdots$ has almost no terms, and its cube has even fewer. In 1972 Macdonald found identities of this kind for every affine root system, and Kac then saw them as the denominator identities of the affine algebras. This chapter reads the denominator identity of Chapter 7 for the affine matrices. For $\widehat{\mathfrak{sl}}_2$ it gives Jacobi's triple product, and from it the identities of Euler, Jacobi and Gauss. For an algebra of type $X_\ell^{(1)}$ it gives the Macdonald identity, a formula for the power $\varphi(q)^{\dim \dot{\mathfrak{g}}}$, and the strange formula of Freudenthal and de Vries.

::: figure fig:macd-opening {fig=a20-macd-opening width=0.9}
The coefficients of $q^n$ for $n \le 30$. (a) $\varphi(q) = \prod_{n \ge 1}(1 - q^n)$. Only $9$ coefficients are not $0$, and they are $\pm 1$. (b) $\varphi(q)^3$. Only $8$ coefficients are not $0$; they are $1, -3, 5, -7, 9, -11, 13, -15$ at $n = 0, 1, 3, 6, 10, 15, 21, 28$.
:::

## Goals

After this chapter you can:

- expand Euler's product and its cube by hand, and say why the signs cancel;
- prove Jacobi's triple product as the denominator identity of $\widehat{\mathfrak{sl}}_2$, with the Weyl group, its signs and its exponents;
- deduce the identities of Euler, Jacobi and Gauss by substitutions, and prove that each substitution is allowed;
- prove the Macdonald identity for an affine algebra of type $X_\ell^{(1)}$ from the translations $t_\beta$;
- compute $\varphi(q)^{\dim \dot{\mathfrak{g}}}$ from the Weyl dimension formula, for example $\varphi(q)^8$ from $\mathfrak{sl}_3$;
- prove the strange formula $|\dot\rho|^2 = h^\vee \dim \dot{\mathfrak{g}}/12$ with the Laplace operator;
- get the quintuple product from $A_2^{(2)}$ and the product sides of the Rogers-Ramanujan identities from the characters of level $3$.

## Prerequisites

From Chapter 7 you need the denominator identity (@thm:wkch-denominator), the sign $\varepsilon(w) = \det w$ (@lem:wkch-sign) and the principal specialization (@prop:wkch-principal). From Chapter 4 you need @lem:rirt-chamber, the translations $t_\beta$ (@lem:rirt-translations) and the affine Weyl group (@thm:rirt-affine-weyl). From Chapter 5 you need the roots of $X_\ell^{(1)}$ (@prop:afla-roots), the Weyl vector $\rho = \dot\rho + h^\vee\Lambda_0$ (@prop:afla-weights) and the algebra $A_2^{(2)}$ (@prop:afla-a22). From Chapter 3 you need the Weyl vector (@def:ivbf-weyl-vector, @eq:ivbf-rho). From A9 you need Weyl's [[weyl-character-formula|character formula]] (@thm:wchf-character-formula), the [[weyl-denominator|denominator identity]] (@prop:wchf-denominator), the [[weyl-dimension-formula|dimension formula]] (@thm:wchf-dimension) and the value of the Casimir element (@prop:wchf-casimir-value). You also need formal power series in one and two variables.
