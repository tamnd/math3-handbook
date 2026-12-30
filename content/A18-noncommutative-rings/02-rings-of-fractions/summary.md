---
title: Summary
---

- A multiplicative set $S$ of a ring $R$ is a left denominator set if it satisfies the left Ore condition, $s' r = r' s$, and is left reversible (@def:oreq-denominator-set). Exactly then $R$ has a ring of left fractions $S^{-1} R$, with elements $s^{-1} r$ (@thm:oreq-localization). It has the universal property, and its kernel is the set of $r$ with $s r = 0$ for some $s \in S$.
- Finitely many fractions have a common left denominator (@prop:oreq-common-denominator). The order of the factors matters in every step: $r s^{-1}$ becomes $s'^{-1} r'$ by the Ore condition.
- The same pairs give $S^{-1} M$ for a left module $M$. Left ideals of $S^{-1} R$ come from left ideals of $R$, so $S^{-1} R$ is left Noetherian when $R$ is, and $S^{-1}$ is exact (@prop:oreq-ideals). This holds also when $S$ contains zero divisors.
- A domain has a division ring of left fractions exactly when $R a \cap R b \neq 0$ for all nonzero $a, b$ (@thm:oreq-ore). Every left Noetherian domain has this property (@prop:oreq-noetherian-domain).
- In a domain over a field, two elements with $R a \cap R b = 0$, or with $a R \cap b R = 0$, generate a free algebra (@thm:oreq-jategaonkar).
- The Weyl algebra $A_n(k)$ has a division ring of fractions $D_n(k)$. Its center is $k$ in characteristic $0$ (@prop:oreq-weyl-centre). For a domain that is Ore on both sides, left and right fractions give the same division ring (@prop:oreq-left-right).
- The ring $K[t; \sigma]$ with $K = k(s)$ and $\sigma(s) = s^2$ is left Ore but not right Ore (@prop:oreq-one-sided). The elements $t$ and $s t$ generate a free algebra, so $k\langle x, y \rangle$ lies in a division ring, although it is not Ore (@thm:oreq-free-embeds).
- Malcev found a domain that lies in no division ring (@thm:oreq-malcev).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S^{-1} R$ | the ring of left fractions of $R$ with respect to a left denominator set $S$ | @sec:oreq-localization |
| $s^{-1} r$ | the left fraction with denominator $s \in S$ and numerator $r \in R$ | @sec:oreq-localization |
| $S^{-1} M$ | the module of left fractions of a left $R$-module $M$ | @sec:oreq-modules |
| $D_n(k)$ | the division ring of left fractions of the Weyl algebra $A_n(k)$ | @sec:oreq-weyl-division-ring |
| $K[t; \sigma]$ | the sums $\sum a_i t^i$ with $a_i \in K$ and $t a = \sigma(a) t$ | @sec:oreq-free-embeds |
