---
title: Notes
---

## History

Malthus opened his essay of 1798 with two claims, and the first was that "Population, when unchecked, increases in a geometrical ratio" [@malthus1798, Chapter 1]. This is the law $g(x) = r$ of @sec:popu-growth-laws.

Verhulst proposed in 1838 that the growth slows as the population grows, by the law $p' = mp - np^2$ [@verhulst1838]. He showed that three observations fix the constants, and he compared the curve with the counts of France, Belgium, the county of Essex and Russia. He wrote that his work was finished in 1833.

Pearl and Reed fitted the same curve to the census of the United States in 1920 [@pearlreed1920]. They made it pass through the counts of 1790, 1850 and 1910 [@pearlreed1920, page 283], and they read off the limit "197,274,000 roughly" [@pearlreed1920, page 285] and a point of inflection about April 1, 1914 [@pearlreed1920, page 284]. @ex:popu-census repeats their computation with the counts of the Census Bureau [@census2002; @census2011].

Write $y(s) = x(\tau s)/K - 1$ in @eq:popu-hutchinson. Then $y'(s) = -\alpha \, y(s - 1)(1 + y(s))$ with $\alpha = r\tau$, which is the equation that Wright studied in 1955 [@wright1955]. As van den Berg and Jaquette report, Wright proved that every solution with $y > -1$ tends to $0$ for $\alpha \le 3/2$. Jones proved in 1962 that periodic solutions that oscillate slowly exist for every $\alpha > \pi/2$ [@vandenbergjaquette2018]. Bánhelyi, Csendes, Krisztin and Neumaier covered the interval $[1.5, \pi/2 - \delta]$ with $\delta = 1.9633 \cdot 10^{-4}$ by a proof with the help of a computer [@banhelyi2014]. Van den Berg and Jaquette closed the last gap near $\pi/2$ by a careful study of the neighbourhood of the Hopf bifurcation [@vandenbergjaquette2018]. @thm:popu-delay-global proves the easier part $\alpha \le 1$ in full.

The Ricker map is named after a paper on stock and recruitment in fisheries [@ricker1954], and Hutchinson's equation after a paper on circular causal systems in ecology [@hutchinson1948]. We did not open these two papers, nor the paper of Ludwig, Jones and Holling on the budworm [@ludwigjonesholling1978], and we make no claim about their contents beyond their titles.

## Where it goes

Chapter 2 couples two populations, a predator and its prey or two competitors, and the phase line becomes a phase plane. Chapter 3 gives a population an age structure, so that the size becomes a vector and the growth rate becomes the largest eigenvalue of a matrix. The birth and death process of @sec:popu-birth-death returns in the chapters on random epidemics, where the start of an outbreak is a branching process and its chance to fail is an extinction probability.

## Further reading

Murray's first volume [@murray2002] is an introduction to mathematical biology. Smith's book [@smith2011] is a first course on delay differential equations with applications to the life sciences. Cull's paper [@cull1981] is about the global stability of population models. Kendall's paper of 1948 [@kendall1948] is about the generalized birth and death process. May's review [@may1976] is about simple mathematical models whose dynamics can be complicated.

## Lean

The wedge of @lem:popu-ricker-wedge rests on the series of $\ln(1 + y) - \ln(1 - y)$, which Mathlib has as `Real.hasSum_log_sub_log_of_abs_lt_one`. With `sum_le_hasSum` it gives the case $r = 2$ of the lemma, in @exr:popu-lean. The bound $e^y \ge e y$ of @exr:popu-delay-oscillation follows from $e^{y - 1} \ge y$, which is `Real.add_one_le_exp`, and the monotonicity of a function with a derivative $\ge 0$ is `monotoneOn_of_deriv_nonneg`. We know of no logistic equation, delay equation or birth and death process in Mathlib [@mathlib2026].
