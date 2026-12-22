---
title: Summary
---

- List decoding returns all codewords in a ball around the received word (@def:ldec-list-decodable).
- The Johnson bound: in a code of relative distance $\delta$, a ball of relative radius below $J_q(\delta) = \theta(1 - \sqrt{1 - \delta/\theta})$ holds at most $qdn$ codewords (@thm:ldec-johnson). It proves the Elias-Bassalygo bound (@prop:ldec-elias-bassalygo).
- For $\operatorname{RS}_q[n, k]$ the lists are short up to the radius $n - \sqrt{n(k - 1)}$ (@prop:ldec-rs-johnson).
- The list decoding capacity is $1 - h_q(\rho)$. Random codes of a smaller rate have lists of constant length (@thm:ldec-capacity, @prop:ldec-capacity-converse).
- Sudan's algorithm finds $Q(x, y) \ne 0$ with zeros at the received points and then its factors $y - f(x)$. It corrects more than half the distance if $R < 1/3$, for long codes (@thm:ldec-sudan).
- Multiplicity $r$ at a point is $r(r + 1)/2$ linear conditions. If $rt > D$, then a polynomial with $t$ agreements gives a factor (@prop:ldec-hasse-conditions, @thm:ldec-multiplicity).
- The Guruswami-Sudan algorithm corrects every number $e < n - \sqrt{n(k - 1)}$ of errors, with a multiplicity $r \le n(k - 1)$, in polynomial time (@thm:ldec-guruswami-sudan).
- The algorithm of Roth and Ruckenstein finds the factors $y - f(x)$ coefficient by coefficient (@thm:ldec-roth-ruckenstein).
- Folded Reed-Solomon codes come arbitrarily close to the capacity $1 - R$, with large alphabets (@prop:ldec-folded).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $J_q(\delta)$ | relative radius of the Johnson bound | @sec:ldec-johnson |
| $N_k(D)$ | number of monomials of weighted degree at most $D$ | @sec:ldec-sudan |
| $Q$ | interpolation polynomial $Q(x, y)$ of a list decoder | @sec:ldec-sudan |
| $Q^{[u,v]}$ | Hasse derivative | @sec:ldec-multiplicity |
| $r$ | multiplicity of the interpolation polynomial at the received points | @sec:ldec-gs |
| $D$ | bound for the weighted degree of the interpolation polynomial | @sec:ldec-gs |
| $t$ | number of agreements that a list decoder needs | @sec:ldec-gs |
