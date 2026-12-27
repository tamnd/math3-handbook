---
title: Summary
---

- Closed testing turns tests of all intersections into a rule for the single hypotheses, with control of the family-wise error rate (@thm:mltp-closed). Holm's rule is the closure of Bonferroni's test (@prop:mltp-holm).
- The test of Simes has the level $\alpha$ for independent p-values (@thm:mltp-simes), and up to $\alpha s_m$ for others (@prop:mltp-simes-worst). Hochberg's rule needs its inequality (@prop:mltp-hochberg).
- The false discovery rate is the mean share of false results. For independent uniform true p-values the rule of Benjamini and Hochberg has exactly the rate $\frac{q m_0}{m}$ (@thm:mltp-bh). It keeps this bound under positive regression dependence (@thm:mltp-prds). For any dependence the level $\frac{q}{s_m}$ is enough (@thm:mltp-by).
- An estimate of $\frac{m_0}{m}$ gives more results for independent p-values (@thm:mltp-storey), but not safely for others.
- The local rate is the chance that one result is false. A cut of this rate finds the most effects for a given marginal rate (@thm:mltp-local-fdr).
- One effect of the size $\sqrt{2 r \ln m}$ at an unknown place can be found for $r > 1$, and not for $r < 1$ (@prop:mltp-max-test). Higher criticism detects many weaker ones.
- After a simple rule of choice, intervals of the level $1 - \frac{q R}{m}$ have a false coverage rate of at most $q$ (@thm:mltp-fcr).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I_0$, $m_0$ | set and number of the true hypotheses | @sec:mltp-closed |
| $R$ | number of the rejected hypotheses | @sec:mltp-closed |
| $V$ | number of the true hypotheses that a rule rejects | @sec:mltp-closed |
| $p_{(k)}$ | the $k$-th smallest p-value | @sec:mltp-simes |
| $s_m$ | $1 + \frac12 + \cdots + \frac1m$ | @sec:mltp-simes |
| $q$ | level of a rate | @sec:mltp-bh |
| $\hat\pi$ | estimate of the share of true hypotheses | @sec:mltp-storey |
| $\ell(t)$, $Q(z)$ | local rate and tail rate | @sec:mltp-two-groups |
| $\mathrm{HC}^*$ | higher criticism | @sec:mltp-sparse |
