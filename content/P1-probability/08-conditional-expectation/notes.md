---
title: Notes
---

## History

The mean of one quantity for each value of another came from data. In 1886 Francis Galton compared the heights of 928 adult children with the heights of their parents [@galton1886]. He found that the mean height of the children of tall parents is less extreme than the height of the parents, and he called this effect regression towards mediocrity. The word regression for the function $x \mapsto \mathbb{E}[Y \mid X = x]$ comes from his paper.

Conditioning on an event of probability 0 caused trouble for a long time. Émile Borel discussed the point on a sphere in his textbook of 1909 [@borel1909elements]. Andrey Kolmogorov gave the general definition of @sec:ce-general in 1933, with the theorem of Radon and Nikodym [@kolmogorov1933]. He used the sphere to show that a conditional law needs the variable that we observe, not only the event. Joseph Doob made the conditional expectation given a σ-algebra the main tool of his book of 1953 on stochastic processes, and with it the theory of martingales [@doob1953].

Abraham Wald proved in 1944 the identity of @thm:wald-identity for a sum that stops at a random time [@wald1944]. He needed it for sequential analysis, where a test takes observations one at a time and stops when the evidence is strong enough. Such tests were used during the Second World War to check the quality of goods with fewer samples.

## Where it goes

Chapter 9 finds the generating function of a random sum by conditioning on the number of terms. Chapter 12 builds Markov chains, and first-step analysis, as in the robot example, gives their hitting probabilities and mean hitting times. In statistics, the best predictor gives the least squares regression, the posterior mean of the coin example is a Bayes estimate, and conditioning on a summary of the data improves an estimate. The analysis course N6 proves @thm:conditional-expectation-exists with the theorem of Radon and Nikodym. P3 studies the conditional expectation given a σ-algebra, martingales and the optional stopping theorem, which contains @exr:ce-wald-proof.

## Further reading

Joseph Blitzstein and Jessica Hwang (2019) give many examples of conditioning and of the tower rule, with the name Adam's law for it and Eve's law for @thm:total-variance [@blitzstein2019]. Geoffrey Grimmett and David Stirzaker (2020) treat conditional laws and conditional expectations in Sections 3.7 and 4.6, with random sums and the general definition [@grimmett2020]. William Feller (1968) uses conditioning and first-step analysis in many problems about games and waiting times [@feller1968]. Charles Grinstead and Laurie Snell (1997) give simulations of conditional laws [@grinstead1997]. Patrick Billingsley (1995) proves the existence of the conditional expectation and discusses the paradox of Borel and Kolmogorov in Section 33 [@billingsley1995].

## Lean

In Mathlib the conditional expectation given a σ-algebra `m` is `MeasureTheory.condExp`, written `P[Y | m]`; it is a function that is measurable for `m`, defined up to a null set as in @thm:conditional-expectation-exists. The σ-algebra of a random variable `X` is `MeasurableSpace.comap X`, so $\mathbb{E}[Y \mid X]$ is `P[Y | MeasurableSpace.comap X inferInstance]`. The tower rule is `MeasureTheory.integral_condExp`, used in @exr:ce-lean-tower, and its form for two σ-algebras is `MeasureTheory.condExp_condExp_of_le`. @prop:independent-conditioning is `MeasureTheory.condExp_indep_eq`. The conditional variance is `ProbabilityTheory.condVar`. The conditional law of $Y$ given $X$ is the kernel `ProbabilityTheory.condDistrib`, and `ProbabilityTheory.condExp_ae_eq_integral_condDistrib` says that the conditional expectation is the mean of this law, as in @def:conditional-expectation. When `Y` is not integrable, `P[Y | m]` is 0 by convention, so a Lean statement needs `Integrable Y P` where the book says "if $Y$ has an expectation".
