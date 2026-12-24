---
title: Summary
---

- For $y^2 = (x - e_1)(x - e_2)(x - e_3)$ with integer $e_i$, the descent map sends $P$ to the classes of $x - e_1$ and $x - e_2$ modulo squares (@def:tdsc-descent-map). It is a homomorphism with kernel $2E(\mathbb{Q})$ (@thm:tdsc-descent-hom).
- Its image lies among the pairs of squarefree divisors of the differences of the roots (@thm:tdsc-image-finite), and has $2^{r+2}$ elements (@thm:tdsc-rank-formula).
- A pair $(d_1, d_2)$ is hit exactly when its 2-covering, an intersection of two quadrics, has a rational point (@def:tdsc-covering, @prop:tdsc-covering-point). A search finds points (@alg:tdsc-search).
- A covering with no real or no $p$-adic point has no rational point (@def:tdsc-locally-soluble). Squares in $\mathbb{Q}_p$ are read off modulo $p$, or modulo 8 for $p = 2$ (@prop:tdsc-local-test), and @alg:tdsc-grid runs all the tests.
- On $y^2 = x^3 - n^2x$ the descent gives rank 0 for $n = 1, 2, 3$ and rank 1 for $n = 5, 6, 7$ (@prop:tdsc-x3-minus-x, @prop:tdsc-n2-n3, @prop:tdsc-n6, @alg:tdsc-rank).
- With one rational point of order 2, descent by 2-isogeny uses the maps $\alpha$ and $\bar{\alpha}$ of @prop:mord-alpha-hom and the index formula @prop:mord-index-formula and quartics in place of coverings. It gives $r = 1$ for $y^2 = x^3 + 3x$ and $r \leq 2$ for $y^2 = x^3 + px$.
- The Selmer group is the set of locally soluble coverings (@def:tdsc-selmer). Its quotient by the image of $\delta$ is Ш$[2]$ (@def:tdsc-sha), and $|S^{(2)}(E/\mathbb{Q})|$ is $2^{r+2}$ times the order of Ш$[2]$ (@thm:tdsc-selmer-sequence). For $n = 17$, Ш$[2]$ has order 4.
- Selmer's cubic $3x^3 + 4y^3 + 5z^3 = 0$ has points everywhere locally but none over $\mathbb{Q}$ (@prop:tdsc-selmer-cubic). No algorithm is known to compute the rank in general.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\delta(P)$ | the descent map from $E(\mathbb{Q})$ to pairs of classes of rationals modulo squares, for a curve with three rational points of order 2 | @sec:tdsc-map |
| $C_{d_1, d_2}$ | the 2-covering $C_{d_1, d_2}$ of an elliptic curve, an intersection of two quadrics in projective 3-space | @sec:tdsc-candidates |
| $S^{(2)}(E/\mathbb{Q})$ | the 2-Selmer group $S^{(2)}(E/\mathbb{Q})$ of an elliptic curve, the pairs whose 2-covering has points over $\mathbb{R}$ and every $\mathbb{Q}_p$ | @sec:tdsc-selmer |
