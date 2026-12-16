---
title: Notes
---

## History

The two data sets of this chapter are older than the theory. Ladislaus von Bortkiewicz printed the deaths by the kick of a horse in the Prussian army in 1898, in a book on the law of small numbers [@bortkiewicz1898]. W. S. Gosset printed the sleep data in 1908, in the paper that found the law of the $t$ statistic [@student1908]. Chapter 2 of this volume returns to his question.

The empirical distribution function has its theorems from one volume of one journal. In 1933 the Giornale dell'Istituto Italiano degli Attuari printed three papers with almost the same title. Andrey Kolmogorov found the limit law of $\sqrt{n} D_n$ for a continuous $F$ [@kolmogorov1933b]. Valery Glivenko proved that $D_n \to 0$ almost surely for a continuous $F$ [@glivenko1933]. Francesco Paolo Cantelli extended the result to every $F$ [@cantelli1933].

Aryeh Dvoretzky, Jack Kiefer and Jacob Wolfowitz proved in 1956 that $\mathbb{P}(D_n > \varepsilon) \le C e^{-2n\varepsilon^2}$ with some constant $C$, which they did not give [@dvoretzky1956]. Pascal Massart proved in 1990 that $C = 2$ works for every $n$, and that no smaller constant works [@massart1990].

Murray Rosenblatt introduced the kernel estimate of a density in 1956 [@rosenblatt1956]. Emanuel Parzen proved its consistency in 1962, when the bandwidth tends to 0 and $nh \to \infty$ [@parzen1962]. Bernard Silverman's book of 1986 gave the rules of thumb for the bandwidth of @sec:desc-density [@silverman1986, pp. 45 to 48]. B. P. Welford gave the update of @alg:desc-welford in a note of two pages in 1962 [@welford1962].

John Tukey made the box plot and the five-number summary part of his exploratory data analysis, a style of looking at data before modelling them [@tukey1977]. Frank Anscombe's four data sets of 1973 make the same point about correlation [@anscombe1973]. Rob Hyndman and Yanan Fan counted nine definitions of the sample quantile in statistical programs in 1996, and recommended one of them [@hyndman1996].

## Where it goes

Chapter 2 finds the exact law of the sample mean and of $S_n^2$ for a normal sample. Chapter 3 asks which summaries are good estimates of a parameter, and why $S_n^2$ divides by $n - 1$. Chapter 8 builds tests from the ranks, which are the order statistics without their values. Chapter 9 replaces $F$ by $F_n$ in every formula, the plug-in rule of @prop:desc-ecdf-quantile, and resamples from $F_n$. Chapter 10 fits a line through a scatter plot.

The course P7 Mathematical Statistics treats the empirical process $\sqrt{n}(F_n - F)$ and its limit, and it homes the general forms of the theorems of this volume. P17 Bayesian Nonparametrics puts a prior law on $F$ itself. The theory of resistant estimates studies the breakdown point and the influence of one value in general, and @exr:desc-breakdown is its first exercise [@huber1981]. Machine learning uses the uniform convergence of @thm:desc-glivenko-cantelli over a class of sets in place of half lines, the theory of Vapnik and Chervonenkis. Kernel estimates of densities in many dimensions are the base of mean shift clustering and of anomaly detection.

## Further reading

John Tukey's book of 1977 is a long course in drawing data by hand, with stems and leaves, box plots and smoothing [@tukey1977]. Bernard Silverman's book is still the best short text on kernel estimates [@silverman1986]. David Freedman, Robert Pisani and Roger Purves (2007) read data and correlation with care and with few formulas [@freedman2007]. Joseph Blitzstein and Jessica Hwang (2019) give order statistics and the Beta law with many examples [@blitzstein2019]. Peter Huber (1981) is the classic text on estimates that resist wild values [@huber1981]. Bradley Efron and Trevor Hastie (2016) show how the computer changed the summaries and the inference of statistics [@efron2016].

## Lean

In Mathlib, the distribution function of a probability measure on $\mathbb{R}$ is `ProbabilityTheory.cdf`, with `ProbabilityTheory.monotone_cdf`, `ProbabilityTheory.tendsto_cdf_atBot` and `ProbabilityTheory.tendsto_cdf_atTop`. `MeasureTheory.Measure.eq_of_cdf` says that the distribution function determines the law. @thm:desc-ecdf-pointwise is `ProbabilityTheory.strong_law_ae_real` applied to the indicators $\mathbf{1}\{X_i \le x\}$, which are i.i.d. and bounded. The count in @prop:desc-order-statistic-cdf is binomial, and Mathlib has the binomial law as `PMF.binomial` and as the measure `ProbabilityTheory.binomial`. Mathlib has no empirical distribution function of a sample: `MeasureTheory.empiricalMeasure` in `Mathlib/Dynamics/Ergodic/EmpiricalMeasure.lean` is the empirical measure of an orbit of a map. A Lean writer can define $F_n$ as the mean of indicators, and must prove @thm:desc-glivenko-cantelli, @prop:desc-mean-minimizes and @prop:desc-order-statistic-cdf as new results.
