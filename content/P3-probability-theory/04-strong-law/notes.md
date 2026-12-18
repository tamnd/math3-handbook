---
title: Notes
---

## History

Émile Borel proved the strong law for fair coins in 1909, in the form that almost every number has the frequency $\frac12$ of each binary digit [@borel1909]. Francesco Paolo Cantelli extended it in 1917 to independent variables with bounded fourth moments [@cantelli1917]. Aleksandr Khinchin found the exact size of the swings of a coin-tossing walk in 1924, the first law of the iterated logarithm [@khinchin1924].

Khinchin and Andrey Kolmogorov proved in 1925 that a series of independent centred variables with summable variances converges almost surely [@khinchinkolmogorov1925]. Kolmogorov proved his maximal inequality and the three series theorem in 1928 [@kolmogorov1928], and his strong law for variables with $\sum_n \operatorname{Var}(X_n) / n^2 < \infty$ in a note of 1930 [@kolmogorov1930]. He announced the strong law for i.i.d. variables with a finite mean in the same note, and proved it with its converse in his Grundbegriffe of 1933 [@kolmogorov1933]. Philip Hartman and Aurel Wintner extended the law of the iterated logarithm to all i.i.d. sequences with a finite variance in 1941 [@hartmanwintner1941].

Valery Glivenko proved in 1933 that the empirical distribution function of a sample from a continuous law converges uniformly, and Cantelli removed the continuity in the same year [@glivenko1933; @cantelli1933]. Claude Shannon defined the entropy of a source in 1948 and used the typical sequences to show that it is the rate at which the source can be coded [@shannon1948]. Nasrollah Etemadi gave the short proof of the strong law with pairwise independence in 1981 [@etemadi1981].

## Where it goes

Chapter 7 proves the central limit theorem of Lindeberg and Feller, which gives the size $\sqrt{n}$ of $S_n$ for a fixed $n$. This chapter gives the size of $S_n / n$ along the whole path. Chapter 10 extends the maximal inequality of @thm:slaw-maximal to Doob's inequality for martingales, with the same first exit argument. Chapter 11 proves that a martingale bounded in $L^2$ converges almost surely. This contains @thm:slaw-variance-series, since the partial sums of independent centred terms form a martingale. The backward martingales of Chapter 11 give a third proof of the strong law. P4 treats renewal theory beyond the rate of @prop:slaw-renewal, and proves the law of the iterated logarithm through Brownian motion.

## Further reading

Rick Durrett (2019) proves the strong law, the three series theorem, Kronecker's lemma and the renewal theorem for counts [@durrett2019, Sections 2.4 and 2.5]. His Section 2.5 also has the law of Marcinkiewicz and Zygmund of @exr:slaw-marcinkiewicz. David Williams (1991) gives the series theorems through martingales [@williams1991, Chapter 12]. Patrick Billingsley (1995) treats Kolmogorov's inequalities, the three series and the law of the iterated logarithm [@billingsley1995, Sections 9 and 22], and proves the Glivenko-Cantelli theorem in Section 20.

## Lean

In Mathlib, the strong law is `ProbabilityTheory.strong_law_ae` in `Mathlib.Probability.StrongLaw`. It is Etemadi's form for pairwise independent, identically distributed, integrable variables with values in a Banach space, and `ProbabilityTheory.strong_law_ae_real` is the real case. `ProbabilityTheory.strong_law_Lp` gives the convergence in $L^p$. The maximal inequality of @thm:slaw-maximal is a case of Doob's inequality `MeasureTheory.maximal_ineq` for submartingales. Kronecker's lemma, the three series theorem and the converse of @thm:slaw-converse were not found in Mathlib. @exr:slaw-lean uses `iIndepFun.comp`, `iIndepFun.indepFun` and `IdentDistrib.comp` to pass the strong law from $X_n$ to $X_n^2$.
