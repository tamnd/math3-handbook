---
title: Summary
---

- Lebesgue outer measure $m^*(E)$ is the infimum of the total lengths of countable covers of $E$ by open intervals (@def:omeas-lebesgue-outer). It is monotone and countably subadditive (@prop:omeas-outer-properties), it is $0$ on countable sets (@prop:omeas-countable-null), and it gives an interval its length (@thm:omeas-interval). It is not additive.
- An outer measure (@def:omeas-outer-measure) keeps the sets that split every test set additively, @eq:omeas-caratheodory. They form a $\sigma$-algebra on which it is a measure, and null sets pass the test (@thm:omeas-caratheodory, @prop:omeas-null-measurable).
- Lebesgue measure $m$ is $m^*$ on the $\sigma$-algebra $\mathcal{L}$ of its measurable sets (@def:omeas-lebesgue-measure). $\mathcal{L}$ contains the Borel sets (@prop:omeas-borel-measurable), is invariant under translations and dilations (@prop:omeas-translate-line), and contains all subsets of the Cantor set, which has measure $0$ (@prop:omeas-cantor).
- Every measurable set lies between a closed set and an open set of almost the same measure, and it is a Borel set up to a null set (@thm:omeas-regularity, @cor:omeas-borel-modulo-null).
- A premeasure extends to a measure, uniquely when it is $\sigma$-finite (@thm:omeas-extension). So $m$ is the only measure on the Borel sets that gives intervals their lengths (@cor:omeas-length-unique).
- For every increasing right continuous $F$ there is exactly one Borel measure $\mu_F$ with $\mu_F((a, b]) = F(b) - F(a)$ (@thm:omeas-stieltjes). Jumps of $F$ give atoms, and the Cantor function gives a measure with no atoms that lives on a null set (@prop:omeas-cantor-measure).
- In $\mathbb{R}^n$, covers by boxes give Lebesgue measure $m_n$ with $m_n(B) = \operatorname{vol}(B)$ for every box (@prop:omeas-box). Dyadic squares compute it (@alg:omeas-dyadic), it agrees with Jordan content (@prop:omeas-jordan), it scales by $|r|^n$ under dilations (@prop:omeas-dilation), and it is the only translation invariant Borel measure with $m_n([0, 1]^n) = 1$ (@thm:omeas-translation-unique).
- The uniform probability on $[0, 1]$ exists and is unique, every distribution function belongs to exactly one probability on $\mathbb{R}$ (@cor:omeas-cdf-exists), and the quantile function carries Lebesgue measure on $(0, 1)$ to it (@prop:omeas-quantile).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $m^*(E)$ | the Lebesgue outer measure of a set $E$ of reals | @sec:omeas-outer |
| $\mu^*(E)$ | an outer measure of a set $E$ | @sec:omeas-caratheodory |
| $\mathcal{M}_{\mu^*}$ | the $\sigma$-algebra of the Carathéodory measurable sets of $\mu^*$ | @sec:omeas-caratheodory |
| $\mathcal{L}$ | the $\sigma$-algebra of the Lebesgue measurable sets of the line | @sec:omeas-lebesgue |
| $\mu_F$ | the Lebesgue-Stieltjes measure of an increasing right continuous $F$ | @sec:omeas-stieltjes |
| $m_n(E)$ | Lebesgue measure of a set $E$ in $\mathbb{R}^n$ | @sec:omeas-rn |
