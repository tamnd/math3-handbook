---
title: Summary
---

- The classes of $S_n$ match the partitions of $n$, so $S_n$ has $p(n)$ irreducible characters. A permutation of cycle type $\lambda$ has a centralizer of order $z_\lambda = \prod_k k^{m_k} m_k!$ (@prop:symr-class-count, @prop:symr-centralizer-order).
- The Young permutation module $M^\lambda = \operatorname{Ind}_{S_\lambda}^{S_n} 1$ acts on tabloids, and its character $\xi^\lambda$ counts the ways to put the cycles into the rows (@def:symr-young-subgroup, @def:symr-tabloid, @def:symr-permutation-module).
- $\mu \trianglerighteq \lambda$ exactly when $\lambda' \trianglerighteq \mu'$. If the rows of a filling of $\lambda$ meet the columns of a filling of $\mu$ in at most one number, then $\mu \trianglerighteq \lambda$ (@prop:symr-dominance-transpose, @lem:symr-row-column).
- The double cosets $S_\nu \backslash S_n / S_\lambda$ match the matrices with row sums $\lambda$ and column sums $\nu$ (@lem:symr-double-cosets).
- $\xi^\lambda$ and $\varepsilon\xi^{\lambda'}$ share exactly one irreducible character $\chi^\lambda$, and these are all the irreducible characters of $S_n$. $\chi^{\lambda'} = \varepsilon\chi^\lambda$ (@thm:symr-unique-common, @thm:symr-irreducibles, @prop:symr-conjugate).
- $\xi^\lambda = \chi^\lambda + \sum_{\mu \triangleright \lambda} m_{\lambda\mu}\chi^\mu$, so the Gram-Schmidt process in decreasing lexicographic order gives the table, and all characters of $S_n$ are integers (@prop:symr-triangular, @prop:symr-gram, @cor:symr-rational).
- On $A_n$, $\chi^\lambda$ stays irreducible when $\lambda \ne \lambda'$ and splits into two characters when $\lambda = \lambda'$ (@prop:symr-alternating-split).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lambda'$ | the conjugate partition, with the column lengths of the diagram of $\lambda$ as its parts | @sec:symr-opening |
| $z_\lambda$ | the order of the centralizer of a permutation of cycle type $\lambda$ | @sec:symr-opening |
| $S_\lambda$ | the Young subgroup of the permutations that keep each block of $\lambda$ | @sec:symr-young-modules |
| $\{t\}$ | the tabloid of a filling $t$ | @sec:symr-young-modules |
| $M^\lambda$ | the Young permutation module on the tabloids of shape $\lambda$ | @sec:symr-young-modules |
| $\xi^\lambda$ | the character of $M^\lambda$, the number of fixed tabloids | @sec:symr-young-modules |
| $\mu \trianglerighteq \lambda$ | $\mu$ dominates $\lambda$ | @sec:symr-dominance |
| $\mu \triangleright \lambda$ | strict dominance of partitions, $\mu$ dominates $\lambda$ and $\mu$ is not $\lambda$ | @sec:symr-dominance |
| $\chi^\lambda$ | the irreducible character of $S_n$ for the partition $\lambda$ | @sec:symr-characters |
| $f^\lambda$ | the number of paths from the empty diagram to $\lambda$ in Young's lattice | @sec:symr-lattice |
