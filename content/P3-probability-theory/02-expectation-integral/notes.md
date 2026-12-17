---
title: Notes
---

## History

Henri Lebesgue built his integral in his thesis of 1902 and in his lectures of 1904 [@lebesgue1904], and he proved the dominated convergence theorem for bounded sequences. Beppo Levi proved in 1906 that the integral of a series of nonnegative functions is the series of the integrals [@levi1906], the monotone convergence theorem. Pierre Fatou added his lemma in 1906, in his thesis on Taylor series. Giuseppe Vitali found in 1907 the condition of uniform absolute continuity under which a limit of integrals is the integral of the limit, and Charles de la Vallée Poussin gave it the form with a function $G$ in his long paper of 1915 [@vallee1915].

Aleksandr Lyapunov proved the inequality between moments of @prop:pexp-lyapunov in 1901, as a step in his proof of the central limit theorem with moments of an order above $2$ [@lyapunov1901]. Kolmogorov made the expectation the Lebesgue integral against the probability in 1933 [@kolmogorov1933], and from then on the convergence theorems of measure theory were theorems of probability. The diagram of the modes of convergence was standard in the books of the 1950s. Henry Scheffé published his lemma in 1947, for the laws of statistics [@scheffe1947]. The change of probability by a density is the Radon-Nikodym theorem of 1913 and 1930 in the language of probability, and exponential tilting goes back to the work of Esscher on insurance in 1932 and to Cramér's large deviations of 1938.

## Where it goes

Chapter 3 uses the change of variables formula on product spaces to prove that the mean of a product of independent variables is the product of the means. Chapter 4 proves the strong law with a finite mean, and the uniform integrability of sample means from @exr:pexp-ui-sums turns it into convergence in $L^1$. Chapter 5 studies convergence in distribution, the weakest mode of the diagram, and Chapter 7 proves the central limit theorem with the condition of Lindeberg, which is a condition of uniform integrability for the squares. Chapter 8 uses exponential tilting to prove Cramér's theorem. Chapter 9 defines conditional expectation by the Radon-Nikodym theorem, and Chapters 10 and 11 use uniform integrability to decide when a martingale converges in $L^1$ and when optional stopping keeps the mean.

## Further reading

Rick Durrett (2019) covers integration, the inequalities and the convergence theorems in his first chapter, with uniform integrability in Section 4.6 on martingales [@durrett2019, Chapter 1 and Section 4.6]. David Williams (1991) has a short and clear chapter on uniform integrability, with the proof of Vitali's theorem from the bounded case [@williams1991, Chapter 13]. Patrick Billingsley (1995) treats integration, the modes of convergence and Scheffé's lemma with many examples [@billingsley1995, Sections 15 to 21].

## Lean

In Mathlib the expectation of `X : Ω → ℝ` under `P : Measure Ω` is the Bochner integral `∫ ω, X ω ∂P`, and the probability notation writes it `P[X]`. The change of variables formula of @thm:pexp-change-variables is `MeasureTheory.integral_map`, used in @exr:pexp-lean. Markov's inequality is `MeasureTheory.mul_meas_ge_le_integral_of_nonneg`, Hölder's inequality is `integral_mul_le_Lp_mul_Lq_of_nonneg`, and Jensen's inequality is `ConvexOn.map_integral_le`. The tail formula is `MeasureTheory.Integrable.integral_eq_integral_meas_lt` and, for the lower integral, `MeasureTheory.lintegral_eq_lintegral_meas_lt`.

The convergence theorems are `MeasureTheory.lintegral_iSup` for monotone convergence, `MeasureTheory.lintegral_liminf_le` for Fatou's lemma and `MeasureTheory.tendsto_integral_of_dominated_convergence` for dominated convergence. Uniform integrability is `MeasureTheory.UniformIntegrable`, a structure that joins measurability, a bound in $L^p$ and `MeasureTheory.UnifIntegrable`, the second form of @prop:pexp-ui-forms. Vitali's theorem is `MeasureTheory.tendstoInMeasure_iff_tendsto_Lp_finite`, and `MeasureTheory.tendsto_Lp_finite_of_tendstoInMeasure` is the direction proved in @thm:pexp-vitali. Convergence in probability is `MeasureTheory.TendstoInMeasure`, and `MeasureTheory.TendstoInMeasure.exists_seq_tendsto_ae` is @prop:pexp-subsequence. A change of probability is `MeasureTheory.Measure.withDensity`, and `integral_withDensity_eq_integral_smul` is part 1 of @prop:pexp-change-law.
