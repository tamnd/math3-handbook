---
title: Summary
---

- Sets form a sunflower if all their pairwise intersections are equal. The number $f_r(w)$ is the largest size of a $w$-uniform family without a sunflower with $r$ petals (@def:sunf-extremal-number). It is at most $w! \, (r-1)^w$ (@thm:kkc-erdos-rado) and at least $(r-1)^w$, and $f_3(2) = 6$ (@ex:sunf-pairs).
- Products of uniform families have no new sunflowers, so $f_r(w_1 + w_2) \ge f_r(w_1) \, f_r(w_2)$ (@prop:sunf-product). If every two members of a family meet, then $r - 1$ disjoint copies of it have no new sunflowers (@prop:sunf-copies).
- A family with more than $\kappa^w$ members has a link that is $\frac 1\kappa$-spread (@lem:sunf-spread-link).
- More than $(32 r (\lfloor \log_2 w \rfloor + 1))^w$ distinct $w$-sets have a sunflower with $r$ petals, for all $w \ge 1$ and $r \ge 2$ (@thm:sunf-log-bound). For $r = 3$ this is better than the bound of Erdős and Rado exactly for $w \ge 1431$ (@prop:sunf-crossing).
- The delta-system method replaces sunflowers with many petals by their kernels. For $n \ge n_0(k, t)$ a $t$-intersecting family of $k$-sets in $[n]$ has at most $\binom{n-t}{k-t}$ members, and only stars reach this number (@thm:sunf-t-intersecting).
- A bound $C^w$ for all $w$ would give the bound $4 \cdot 2^{(1-c)n}$ for families of subsets of $[n]$ (@prop:sunf-cube). Without a conjecture the exponent is $n - \frac{n}{192 r (\lfloor \log_2 n \rfloor + 1)}$ (@cor:sunf-cube-log).
- Entropy is at most the logarithm of the number of values, satisfies the chain rule, and does not increase on average with more information (@prop:sunf-entropy-rules). So the frequencies of the points bound the size of a family (@prop:sunf-entropy-count).
- For $0 \le x \le 1$ we have $h(x^2) \ge \varphi x \, h(x)$ (@lem:sunf-entropy-inequality), and a version for two variables follows (@lem:sunf-two-variables).
- In each finite union-closed family with a nonempty member some point lies in at least the share $\frac{3 - \sqrt 5}{2} = 0.38196\ldots$ of the members (@thm:sunf-gilmer). The conjecture of Frankl says $\frac 12$ and is open (@rem:sunf-frankl).
- A short greedy program finds a sunflower in each family above the bound of Erdős and Rado (@alg:sunf-find, @prop:sunf-find).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_r(w)$ | the largest number of $w$-sets without a sunflower with $r$ petals | @sec:sunf-opening |
| $\mathcal{F} * \mathcal{G}$ | the product: all unions $A \cup B$ with $A \in \mathcal{F}$ and $B \in \mathcal{G}$ | @sec:sunf-lower |
| $\mathcal{F}_S$ | the link of the set $S$ in $\mathcal{F}$ | @sec:sunf-spread |
| $\kappa$ | the base of a bound $\kappa^w$; the link is $\frac 1\kappa$-spread | @sec:sunf-spread |
| $a_r(w)$ | the $w$-th root of the bound of Erdős and Rado | @sec:sunf-history |
| $b_r(w)$ | the $w$-th root of the bound with a logarithm | @sec:sunf-history |
| $n_0(k, t)$ | the size of the ground set from which on stars are largest | @sec:sunf-delta-systems |
| $H(X)$ | the entropy of the random variable $X$, to the base 2 | @sec:sunf-entropy |
| $H(X \mid Y)$ | the conditional entropy of $X$ given $Y$ | @sec:sunf-entropy |
| $h(x)$ | the entropy of a variable with two values and the probabilities $x$ and $1 - x$ | @sec:sunf-entropy |
| $\varphi$ | the golden ratio $\frac{1 + \sqrt 5}{2}$ | @sec:sunf-union-closed |
| $\lambda$ | the number $\frac 1\varphi = \varphi - 1$ | @sec:sunf-union-closed |
| $\psi$ | the number $\frac{3 - \sqrt 5}{2} = 2 - \varphi$ | @sec:sunf-union-closed |
