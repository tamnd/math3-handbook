---
title: Summary
---

- A permutation statistic gives a number to each $w \in S_n$. Its distribution is held in the generating polynomial $\sum_w q^{\operatorname{st}(w)}$, and two statistics are equidistributed when their polynomials agree. The number of cycles and the number of records both give $q (q + 1) \cdots (q + n - 1)$.
- An inversion is a pair of places in the wrong order. The sign of $w$ is $(-1)^{\operatorname{inv}(w)} = (-1)^{n - \operatorname{cyc}(w)}$, and bubble sort makes exactly $\operatorname{inv}(w)$ exchanges.
- The Lehmer code is a bijection from $S_n$ to the sequences with $0 \le c_i \le n - i$, with $\operatorname{inv}(w) = \sum_i c_i$. So $\sum_w q^{\operatorname{inv}(w)} = (1)(1 + q) \cdots (1 + q + \dots + q^{n-1})$.
- A descent is a place $i$ with $w_i > w_{i+1}$, and the major index is the sum of the descents. MacMahon's theorem: $\operatorname{maj}$ has the same polynomial as $\operatorname{inv}$. A statistic with this polynomial is Mahonian.
- Foata's bijection $F$ takes $\operatorname{maj}$ to $\operatorname{inv}$ one letter at a time and keeps the last letter.
- The Eulerian number $A(n, k)$ counts the permutations with $k - 1$ descents. It satisfies $A(n, k) = k \, A(n - 1, k) + (n - k + 1) \, A(n - 1, k - 1)$, and the rows are symmetric.
- Worpitzky's identity $x^n = \sum_k A(n, k) \binom{x + k - 1}{n}$ sorts the words $[n] \to [x]$ by their permutation. It gives Euler's series $\sum_m m^n x^m = A_n(x)/(1 - x)^{n+1}$.
- The fundamental bijection writes the cycles of $w$ in standard form and erases the parentheses. It takes cycles to records and deficiencies to descents, so $\operatorname{exc}$ has the Eulerian distribution too.
- A permutation avoids $p$ when no entries of it form the pattern $p$. Each pattern of length 3 has $C_n$ avoiders in $S_n$, and the stack-sortable permutations are the avoiders of $231$.
- The Marcus-Tardos theorem: for each pattern $p$ there is a constant $c_p$ with $|\operatorname{Av}_n(p)| \le c_p^{\,n}$, while $n!$ grows faster than any such power.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{inv}(w)$ | the number of inversions of a permutation $w$ | @sec:pst-inversions |
| $\operatorname{Des}(w)$ | the descent set of a permutation | @sec:pst-major-index |
| $\operatorname{des}(w)$ | the number of descents of a permutation | @sec:pst-major-index |
| $\operatorname{maj}(w)$ | the major index of a permutation | @sec:pst-major-index |
| $A(n, k)$ | the Eulerian number, the number of permutations of $[n]$ with $k - 1$ descents | @sec:pst-eulerian |
| $A_n(x)$ | the Eulerian polynomial | @sec:pst-eulerian |
| $\operatorname{exc}(w)$ | the number of excedances of a permutation | @sec:pst-fundamental-bijection |
| $\operatorname{Av}_n(p)$ | the set of the permutations of $[n]$ that avoid $p$ | @sec:pst-patterns |
