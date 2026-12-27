---
title: Summary
---

- If $r_n (T_n - \theta) \Rightarrow T$, then $r_n (\varphi(T_n) - \varphi(\theta)) \Rightarrow \dot\varphi_\theta T$ (@thm:dlth-delta). Where the derivative is $0$, the second order decides (@thm:dlth-second-order).
- A sample quantile is nearly a mean of indicators (@thm:dlth-bahadur), so several quantiles have a joint normal limit law (@cor:dlth-quantiles).
- The Hájek projection is the best sum (@thm:dlth-hajek-projection). It gives the limit laws of $U$-statistics (@thm:dlth-u-statistics) and of Wilcoxon's statistic for any two laws (@prop:dlth-wilcoxon-projection).
- Under equal laws a linear rank statistic is nearly a sum of functions of uniform variables (@thm:dlth-rank).
- For a hypothesis with $r$ conditions the likelihood ratio, Wald and score statistics are nearly equal, and their limit law is $\chi^2_r$ (@thm:dlth-wilks). Each parameter estimated from the cells costs Pearson's statistic one degree of freedom (@thm:dlth-pearson).
- For one parameter on the boundary the limit law is half a mass at $0$ and half $\chi^2_1$ (@thm:dlth-boundary).
- The $F$ test needs no normal errors in the limit if the largest hat value goes to $0$ (@thm:dlth-f-test).
- The bootstrap is consistent for smooth functions of means if the limit law is not a point (@thm:dlth-bootstrap). The skewness gives the first correction of the normal law (@thm:dlth-edgeworth).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $o_P(\cdot)$, $O_P(\cdot)$ | small, bounded in probability | @sec:dlth-delta |
| $\varphi$ | map in the delta method | @sec:dlth-delta |
| $\hat T$ | Hájek projection of $T$ | @sec:dlth-projections |
| $\zeta_1$ | variance of $h_1(X_1)$ | @sec:dlth-projections |
| $Q_n^L$ | likelihood ratio statistic | @sec:dlth-wilks |
| $Q_n^W$ | Wald statistic | @sec:dlth-wilks |
| $Q_n^S$ | score statistic | @sec:dlth-wilks |
| $P^*$ | chance given the data | @sec:dlth-bootstrap |
