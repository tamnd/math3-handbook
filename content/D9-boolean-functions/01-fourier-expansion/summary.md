---
title: Summary
---

- The cube $\{-1, 1\}^n$ carries the uniform probability and the inner product $\langle f, g \rangle = \mathbb{E}[fg]$. For Boolean $f$ and $g$, $\langle f, g \rangle = 1 - 2 \Pr[f \ne g]$ (@prop:wcub-distance).
- The $2^n$ characters $\chi_S(x) = \prod_{i \in S} x_i$ are an orthonormal basis, with $\chi_S \chi_T = \chi_{S \triangle T}$. So each $f$ is a unique multilinear polynomial $\sum_S \hat{f}(S) \chi_S$ with $\hat{f}(S) = \mathbb{E}[f \chi_S]$ (@thm:wcub-expansion).
- Plancherel and Parseval: $\langle f, g \rangle = \sum_S \hat{f}(S) \hat{g}(S)$, so $\mathbb{E}[f] = \hat{f}(\emptyset)$ and $\operatorname{Var}(f) = \sum_{S \ne \emptyset} \hat{f}(S)^2$ (@thm:wcub-parseval, @prop:wcub-mean-variance). For Boolean $f$ the squares $\hat{f}(S)^2$ are a probability distribution, and $W^k[f]$ is the probability of size $k$ (@def:wcub-weight).
- A convolution multiplies coefficients, a mean over $I$ keeps the sets that miss $I$, and a restriction $f_z$ has the coefficients $\sum_{T} \hat{f}(S \cup T) \chi_T(z)$ (@prop:wcub-convolution, @prop:wcub-averaging, @prop:wcub-restriction).
- A dictator and a parity have one coefficient. The inner product modulo 2 is bent (@prop:wcub-bent). The majority has zero coefficients at the even levels, an explicit formula at the odd levels, and more than $63$ percent of its weight at level 1 (@prop:wcub-majority, @sec:wcub-catalogue).
- The fast transform computes all $2^n$ coefficients with $n 2^n$ operations (@prop:wcub-fast-transform). A function $f \ne 0$ has $|\operatorname{supp} f| \cdot |\operatorname{supp} \hat{f}| \ge 2^n$, with equality for subcubes and subspaces (@thm:wcub-uncertainty, @sec:wcub-group).
- In bits the cube is the group $\mathbb{F}_2^n$, and the characters are its homomorphisms to $\{-1, 1\}$ (@prop:wcub-homomorphisms). The mean of $f$ on a subspace $H$ is the sum of $\hat{f}$ over $H^{\perp}$ (@prop:wcub-poisson).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\{-1, 1\}^n$ | the Boolean cube of dimension $n$ with the uniform probability | @sec:wcub-cube |
| $x^{\oplus i}$ | the point $x$ with the sign of the coordinate $x_i$ changed | @sec:wcub-cube |
| $x^{i \to b}$ | the point $x$ with the coordinate $x_i$ replaced by $b$ | @sec:wcub-cube |
| $\mu(A)$ | the measure $\lvert A \rvert / 2^n$ of a set of points of the cube | @sec:wcub-cube |
| $\chi_S$ | the character of the cube, the product of the coordinates $x_i$ for $i \in S$ | @sec:wcub-expansion |
| $\hat{f}(S)$ | the Fourier coefficient $\mathbb{E}[f \chi_S]$ of a function on the cube | @sec:wcub-expansion |
| $W^k[f]$ | the Fourier weight of $f$ at level $k$, the sum of $\hat{f}(S)^2$ over $\lvert S \rvert = k$ | @sec:wcub-parseval |
| $W^{\le k}[f]$ | the Fourier weight of $f$ at the levels at most $k$ | @sec:wcub-parseval |
| $f^{=k}$ | the part of degree exactly $k$ of the expansion of $f$ | @sec:wcub-parseval |
| $f^{\le k}$ | the part of degree at most $k$ of the expansion of $f$ | @sec:wcub-parseval |
| $\mathbb{E}_I f$ | the mean of $f$ over the coordinates in $I$, a function of the other coordinates | @sec:wcub-restrictions |
| $f_z$ | the restriction of $f$ with the coordinates outside $J$ fixed to $z$ | @sec:wcub-restrictions |
| $\mathrm{Maj}_n$ | the majority of $n$ signs, for $n$ odd | @sec:wcub-cube |
| $\mathrm{IP}_{2k}$ | the inner product modulo 2 on $2k$ bits, in signs | @sec:wcub-catalogue |
