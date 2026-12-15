---
title: Notes
---

## History

Jakob Bernoulli worked for about twenty years on the theorem that the frequency of an event in many independent trials is close to its probability. It appeared in 1713, after his death, in Part 4 of his book Ars Conjectandi [@bernoulli1713]. Bernoulli did not stop at the limit: he computed how many trials make the frequency fall in a given interval with a given certainty, and his numbers of trials were much larger than needed. Chebyshev proved the weak law for independent variables with bounded variances in 1867, with the inequality of Chapter 4 [@chebyshev1867]. Aleksandr Khinchin removed the variance in 1929: a finite mean is enough [@khinchin1929].

The strong law began with Émile Borel. In 1909 he proved that the frequency of ones in the binary digits of a random number tends to $\frac12$ almost surely, and that almost every number is normal [@borel1909]. Francesco Cantelli proved in 1917 a strong law with a fourth moment, close to @thm:strong-law-fourth-moment [@cantelli1917]. Andrey Kolmogorov proved in 1930 the strong law with a finite mean only, and he put it in his book of 1933 [@kolmogorov1933]. Nasrollah Etemadi found in 1981 a short proof that needs only pairwise independence [@etemadi1981].

Sergei Bernstein gave his proof of the Weierstrass theorem in 1912, in a paper of two pages [@bernstein1912]. The exponential bounds came later. Herman Chernoff studied the exact exponential rate of the tails of sums in 1952, for the comparison of statistical tests [@chernoff1952]. The bound of @thm:chernoff-bound was known before him, and it carries his name by custom. Wassily Hoeffding proved his inequality for bounded variables in 1963 [@hoeffding1963]. The Monte Carlo method was named by Nicholas Metropolis and Stanislaw Ulam, who used it at Los Alamos, and their paper of 1949 was its first public description [@metropolis1949].

## Where it goes

Chapter 11 asks how far $\overline{X}_n$ is from $\mu$ on the scale $\frac{\sigma}{\sqrt n}$, and it finds the normal law: the central limit theorem. It also gives error bars for Monte Carlo that are shorter than those of Hoeffding, but that hold only in the limit. Chapter 12 proves a law of large numbers for Markov chains, where the variables are dependent: the fraction of time in a state tends to its stationary probability. Chapter 13 uses Monte Carlo with random numbers made by a computer.

The analysis course N6 proves @thm:strong-law with a finite mean, and it shows that the three modes of convergence are three of the modes of convergence of functions in measure theory. Statistics uses the laws of large numbers to prove that estimators converge to the true values, and learning theory uses Hoeffding's inequality to bound the error of a classifier on new data.

## Further reading

William Feller (1968) discusses the weak law, Bernoulli trials and the fallacies of the gambler with many examples [@feller1968]. Geoffrey Grimmett and David Stirzaker (2020) give the modes of convergence and the strong law in full, with the proof by truncation [@grimmett2020]. Patrick Billingsley (1995) proves Borel's normal numbers theorem in his first section, and the strong law with a finite mean later [@billingsley1995]. Joseph Blitzstein and Jessica Hwang (2019) give the inequalities and the laws with simulations [@blitzstein2019]. Charles Grinstead and Laurie Snell (1997) treat the law of large numbers with programs that the reader can run [@grinstead1997]. Hoeffding's paper of 1963 is short and readable [@hoeffding1963].

## Lean

In Mathlib, convergence in probability is `MeasureTheory.TendstoInMeasure`, and `MeasureTheory.tendstoInMeasure_of_tendsto_ae` is @prop:as-implies-probability. Convergence in distribution is `MeasureTheory.TendstoInDistribution`. The strong law is `ProbabilityTheory.strong_law_ae`, for variables with values in a Banach space, and `ProbabilityTheory.strong_law_ae_real` for real variables, both with pairwise independence and `ProbabilityTheory.IdentDistrib`. `ProbabilityTheory.strong_law_Lp` gives the convergence of the means in $L^p$. Mathlib has no theorem with the name "weak law". It follows from the strong law with `MeasureTheory.tendstoInMeasure_of_tendsto_ae`, or from Chebyshev's inequality `ProbabilityTheory.meas_ge_le_variance_div_sq` with `ProbabilityTheory.IndepFun.variance_sum`. Chernoff's bound is `ProbabilityTheory.measure_ge_le_exp_mul_mgf`, and the form with the cumulant generating function is `ProbabilityTheory.measure_ge_le_exp_cgf`. Hoeffding's inequality comes through sub-Gaussian variables: `ProbabilityTheory.HasSubgaussianMGF` says that the mgf is at most that of a normal variable, and `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` bounds the tail of a sum of independent such variables.
