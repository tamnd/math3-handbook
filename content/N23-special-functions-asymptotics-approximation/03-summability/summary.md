---
title: Summary
---

- A matrix $(a_{nk})$ keeps the limit of every convergent sequence if and only if $\sup_n \sum_k |a_{nk}| < \infty$, $a_{nk} \to 0$ for each $k$, and $\sum_k a_{nk} \to 1$ (@thm:smby-silverman-toeplitz).
- No regular matrix sums all sequences of zeros and ones (@thm:smby-steinhaus). If all $a_{nk} \ge 0$, the limits of the means stay between $\liminf s_k$ and $\limsup s_k$ (@prop:smby-core).
- The Cesàro means of order $k > -1$ are $\sigma_n^k = \frac{1}{A_n^k} \sum_j A_{n-j}^k a_j$ with $\sum A_n^k x^n = (1 - x)^{-k-1}$. A larger order sums more series, with the same sums (@thm:smby-cesaro-inclusion), and Abel's method contains all orders (@thm:smby-cesaro-abel). For an integer $k \ge 0$ the terms of a series that is summable $(C, k)$ are $o(n^k)$ (@prop:smby-cesaro-growth).
- For each $s \in \mathbb{C}$ the Abel sum of $\sum_{n \ge 1} (-1)^{n-1} n^{-s}$ is $(1 - 2^{1-s}) \, \zeta(s)$ (@thm:smby-abel-eta). So $1 - 2 + 3 - \cdots$ has the sum $\frac14$, and $1 - 8 + 27 - \cdots$ has the sum $-\frac18$.
- Borel's method takes the integral of $e^{-t} \sum \frac{a_n t^n}{n!}$ over $[0, \infty)$. It is regular (@thm:smby-borel-regular), and it sums $\sum z^n$ exactly for $\operatorname{Re} z < 1$ (@prop:smby-borel-geometric).
- Euler's means $(E, q)$ are regular, and they sum $\sum z^n$ exactly for $|z + q| < 1 + q$ (@prop:smby-euler-geometric). For $a_k = \int_0^1 x^k w(x) \, dx$ with $w \ge 0$ the Euler transform gives $\sum (-1)^k a_k$ from $n$ terms with an error between 0 and $2^{-n} a_0$ (@thm:smby-euler-acceleration).
- If $\varphi$ has bounded variation, is continuous at 0 with $\varphi(0) = 1$, and tends to 0 at infinity, then $\sum a_n \varphi(n \varepsilon) \to \sum a_n$ for each convergent series (@thm:smby-cutoff-regular). Abel, Riesz, Lambert and Riemann used functions of this kind.
- A Nörlund method is regular if and only if $\frac{p_n}{P_n} \to 0$ (@thm:smby-norlund-regular). Two regular Nörlund methods never give different sums (@thm:smby-norlund-consistent), but two regular matrices can (@ex:smby-two-values).
- $\sum n \, \eta(\frac nN) = C_\eta N^2 - \frac{1}{12} + O(\frac{1}{N^2})$ for each smooth cutoff function $\eta$ (@thm:smby-smooth-cutoff). The constant is $\zeta(-1)$. It is not a sum of $1 + 2 + 3 + \cdots$, because no linear and stable method sums this series (@prop:smby-no-sum).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_n$ | the partial sum $a_0 + \dots + a_n$ | @sec:smby-opening |
| $a_{nk}$ | the entry of a matrix in row $n$ and column $k$, both from 0 on | @sec:smby-matrix |
| $t_n$ | the mean with the index $n$ of a sequence $(s_k)$ | @sec:smby-matrix |
| $A_n^k$ | the number $\frac{(k + 1)_n}{n!}$, where $k$ is an upper index | @sec:smby-cesaro-order |
| $S_n^k$ | the sum $\sum_{j \le n} A_{n-j}^k a_j$ | @sec:smby-cesaro-order |
| $\sigma_n^k$ | the Cesàro mean $S_n^k / A_n^k$ of order $k$ | @sec:smby-cesaro-order |
| $(C, k)$ | the method of the Cesàro means of order $k$ | @sec:smby-cesaro-order |
| $a(t)$ | the entire function $\sum \frac{a_n t^n}{n!}$ | @sec:smby-borel |
| $(E, q)$ | the method of Euler's means with the parameter $q > 0$ | @sec:smby-euler |
| $E_n$ | the sum of the first $n$ terms of the Euler transform with $q = 1$ | @sec:smby-euler |
| $\varphi$ | a cutoff function on $[0, \infty)$ with $\varphi(0) = 1$ | @sec:smby-kernel |
| $P_n$ | the sum $p_0 + \dots + p_n$ of the weights | @sec:smby-norlund |
| $\eta$ | a smooth cutoff function with compact support and $\eta(0) = 1$ | @sec:smby-cutoff |
| $C_\eta$ | the number $\int_0^\infty x \, \eta(x) \, dx$ | @sec:smby-cutoff |
