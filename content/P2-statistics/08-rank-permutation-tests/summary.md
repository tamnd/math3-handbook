---
title: Summary
---

- Variables are exchangeable when every reordering has the same law (@def:perm-exchangeable). An i.i.d. sample is exchangeable, and for a continuous law its ranks are uniform on the $n!$ permutations (@thm:perm-ranks-uniform). So the null law of a rank statistic is the same for every continuous law (@def:perm-rank).
- The sign test counts the values above $m_0$, which is $\operatorname{Bin}(n, \frac12)$ under $H_0$ (@def:perm-sign-test). It needs only a median, and order statistics give an interval for the median with an exact binomial confidence (@prop:perm-sign-interval). A discrete null law offers few levels (@pit:perm-discrete-level).
- The signed-rank statistic $W^+$ adds the ranks of the sizes $|X_i|$ over the positive $X_i$ (@def:perm-signed-rank). For a law symmetric about 0 its generating function is $2^{-n} \prod_k (1 + z^k)$ (@thm:perm-signed-rank-null), with the mean $\frac{n(n+1)}{4}$ and the variance $\frac{n(n+1)(2n+1)}{24}$ (@prop:perm-signed-rank-moments). The Hodges-Lehmann estimate is the median of the Walsh averages (@def:perm-hodges-lehmann).
- The rank-sum statistic $W$ adds the ranks of one sample in the pooled sample, and $W = U + \frac{n(n+1)}{2}$ with $U$ the count of pairs $X_i < Y_j$ (@def:perm-rank-sum, @prop:perm-u-pairs). Its null law comes from a recursion (@alg:perm-rank-sum-null), with the mean $\frac{n(N+1)}{2}$ and the variance $\frac{mn(N+1)}{12}$ (@prop:perm-rank-sum-moments).
- A permutation test compares the statistic with its values over all rearrangements of the data (@def:perm-permutation-test). It has the exact level when the data are exchangeable under $H_0$ (@thm:perm-exact-level). The Monte Carlo p-value $\frac{1 + \#\{b : T_b \ge t\}}{B + 1}$ keeps the level for every $B$ (@alg:perm-monte-carlo, @prop:perm-monte-carlo-valid). Unequal spreads break the exchangeability (@pit:perm-unequal-spread).
- The Kruskal-Wallis statistic $H$ compares the mean ranks of $k$ groups and is near $\chi^2_{k-1}$ under $H_0$ (@def:perm-kruskal-wallis, @prop:perm-kruskal-wallis-limit). Spearman's $\rho_s$ and Kendall's $\tau$ measure a monotone relation (@def:perm-spearman, @eq:perm-spearman-d), and permuting one coordinate tests independence.
- The Kolmogorov-Smirnov statistic $D_n$ is the largest distance between $F_n$ and $F_0$ (@def:perm-ks). Its null law does not depend on a continuous $F_0$ (@thm:perm-ks-distribution-free), and $\sqrt n \, D_n$ tends to the Kolmogorov law (@eq:perm-kolmogorov). Estimated parameters change the law (@pit:perm-ks-estimated). The two-sample statistic $D_{m,n}$ is a rank statistic.
- The asymptotic relative efficiency is the limiting ratio of the sample sizes two tests need for the same power (@def:perm-are). The sign test has $\frac{2}{\pi} = 0.637$ for normal data (@prop:perm-are-sign), and the Wilcoxon test $\frac{3}{\pi} = 0.955$ (@eq:perm-are-wilcoxon). The Wilcoxon test never falls below $0.864$ (@thm:perm-hodges-lehmann-bound) and wins for heavy tails.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W^{+}$ | the signed-rank statistic, the sum of the ranks of the sizes $\lvert X_i \rvert$ over the positive $X_i$ | @sec:perm-signed-rank |
| $\rho_{s}$ | Spearman's rank correlation, the correlation of the ranks of the two coordinates | @sec:perm-kruskal |
| $D_{m,n}$ | the two-sample Kolmogorov-Smirnov statistic, the largest distance between two empirical distribution functions | @sec:perm-ks |
