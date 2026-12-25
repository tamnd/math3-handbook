---
title: Notes
---

## History

Alexander Khinchin found the law of the iterated logarithm for coin tosses in 1924 [@khinchin1924]. Mörters and Peres credit the exact modulus of continuity to Paul Lévy's book of 1937 [@levy1937; @morters2010], and his book of 1948 is about Brownian motion [@levy1948]. Raymond Paley, Norbert Wiener and Antoni Zygmund proved in 1933 that almost no path has a derivative [@paley1933b]. Aryeh Dvoretzky, Paul Erdős and Shizuo Kakutani published the theorem on points of increase in 1961 [@dvoretzky1961]. The 0-1 law of Section 11.2 bears the name of Robert Blumenthal [@blumenthal1957].

## Where it goes

Chapter 12 extends the Markov property to stopping times. It finds the law of the maximum and shows that almost surely no zero is isolated. Chapter 13 carries the law of the iterated logarithm over to sums of i.i.d. variables. P6 builds the integral against $B$.

## Further reading

Peter Mörters and Yuval Peres (2010) treat most topics of this chapter and the sizes of exceptional sets of times [@morters2010]. Rick Durrett (2019) has a chapter on Brownian motion [@durrett2019].

## Lean

Mathlib proves that the scaled, the reflected and the shifted process are Brownian motions: `ProbabilityTheory.IsBrownianReal.smul`, `ProbabilityTheory.IsBrownianReal.neg` and `ProbabilityTheory.IsBrownianReal.shift`. The independence of the shifted process from the past up to a fixed time is `ProbabilityTheory.IsPreBrownianReal.indepFun_shift` [@mathlib2026]. It is stated for the past up to $s$, not for $\mathcal{F}_{s+}$.
