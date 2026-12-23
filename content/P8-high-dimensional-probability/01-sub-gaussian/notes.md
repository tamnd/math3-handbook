---
title: Notes
---

## History

Sergei Bernstein used exponential moments in 1924 to improve Chebyshev's inequality for sums of independent variables [@bernstein1924]. George Bennett compared the known bounds in 1962 and proved the inequality with the function $h$ [@bennett1962]. A year later Wassily Hoeffding gave the bound for variables in fixed intervals [@hoeffding1963]. The method of all three is the bound of @thm:chernoff-bound.

Aleksandr Khinchin proved his inequality for random signs in 1923, in a paper on the binary digits of a number [@khinchin1923]. Jean-Pierre Kahane studied random Fourier series in 1960 [@kahane1960]. There he used variables with $\mathbb{E}[e^{\lambda X}] \le e^{\lambda^2/2}$ for all $\lambda$, which he called sub-Gaussian (sous-gaussiennes). Uffe Haagerup found the best constants in Khinchin's inequality for all $p$ in 1981 [@haagerup1981]. For $p = 1$ Rafał Latała and Krzysztof Oleszkiewicz gave the short proof of @exr:sgv-best-constant in 1994 [@latalaoleszkiewicz1994]. The constant of @exr:sgv-kearns-saul is from a paper of Michael Kearns and Lawrence Saul on probabilistic networks [@kearnssaul1998].

## Where it goes

Chapter 2 applies the two norms to the coordinates of a random vector, and Bernstein's inequality shows that its length is almost constant. Chapter 6 combines @thm:sgv-hoeffding and @thm:sgv-bernstein with a net on the sphere to bound the norm of a random matrix. Chapter 7 proves Bernstein's inequality for matrices. Chapters 9 and 10 replace the $N$ variables of @prop:sgv-maximum by infinitely many.

## Further reading

Roman Vershynin (2018) develops the two norms with many applications [@vershynin2018, Chapter 2]. Stéphane Boucheron, Gábor Lugosi and Pascal Massart (2013) treat the bounds of Hoeffding, Bennett and Bernstein and the lower tails of nonnegative sums [@boucheron2013, Chapter 2].

## Lean

Mathlib works with statement (4) of @thm:sgv-equivalence. The predicate `ProbabilityTheory.HasSubgaussianMGF X c μ` says that the moment generating function of `X` is at most $e^{c\lambda^2/2}$, so `c` is the variance proxy of @sec:sgv-c5-link. The lemma `ProbabilityTheory.HasSubgaussianMGF.measure_ge_le` is the bound for one tail, and `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun` is @thm:sgv-hoeffding for independent sums. Hoeffding's lemma is `ProbabilityTheory.hasSubgaussianMGF_of_mem_Icc` [@mathlib2026]. Mathlib has no norm $\lVert \cdot \rVert_{\psi_2}$ and no inequality of Bennett or Bernstein for sums.
