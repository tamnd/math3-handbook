---
title: Summary
---

- A function is locally integrable when its integral over each compact set is finite (@def:ldiff-locally-integrable). Its averages $A_r f(x)$ over balls are continuous in $x$, and for a continuous $f$ they tend to $f(x)$ at every point (@prop:ldiff-continuous-averages).
- From finitely many balls the greedy choice by radius picks disjoint ones whose triples cover the union, so the union has measure at most $3^n$ times their total (@thm:ldiff-vitali-lemma, @alg:ldiff-vitali). For an infinite family with bounded radii, a countable disjoint subfamily works with the factor $5$.
- The maximal function $Mf(x)$ is the largest average of $|f|$ over the balls around $x$ (@def:ldiff-maximal). It is lower semicontinuous, and it is not integrable unless $f = 0$ almost everywhere (@prop:ldiff-maximal-not-integrable).
- The maximal inequality $m\{ Mf > \alpha \} \le \frac{3^n}{\alpha} \lVert f \rVert_1$ is of weak type (@thm:ldiff-maximal-inequality). For $p > 1$ it gives $\lVert Mf \rVert_p \le C_p \lVert f \rVert_p$ (@prop:ldiff-maximal-lp). For a sequence of length $N$, prefix sums give the maximal function in $O(N^2)$ steps (@alg:ldiff-maximal).
- For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, almost every point is a Lebesgue point, so $A_r f(x) \to f(x)$ almost everywhere (@thm:ldiff-lebesgue-differentiation, @def:ldiff-lebesgue-point). The proof splits $f$ into a continuous part and a part that is small in $L^1$, and controls the second part with the maximal inequality.
- Almost every point of a measurable set is a point of density, and almost every point outside it has density $0$ (@def:ldiff-density-point, @thm:ldiff-density).
- The averages also converge at Lebesgue points over sets that shrink nicely, such as one-sided and dyadic intervals (@def:ldiff-shrink-nicely, @prop:ldiff-nicely). So the dyadic ratios of Chapter 9 tend to the density almost everywhere. Mollifications converge at Lebesgue points too (@prop:ldiff-approximate-identity).
- The integral of $f \in L^1[a, b]$ has the derivative $f$ almost everywhere. A function is the integral of its derivative exactly when it is absolutely continuous (@def:ldiff-absolutely-continuous, @thm:ldiff-ftc). The Cantor function is continuous and increasing but not absolutely continuous (@prop:ldiff-cantor). A bounded derivative, such as that of Volterra's function, has $\int_a^b F' = F(b) - F(a)$ (@cor:ldiff-bounded-derivative).
- For a measure $\nu = g \cdot m + \lambda$ on $\mathbb{R}$ with $\lambda \perp m$, the ratios $\nu(E_k) / m(E_k)$ tend to $g$ almost everywhere, and $\lambda$ adds nothing (@prop:ldiff-measure-derivative). So an increasing function is differentiable almost everywhere with $\int_a^b F' \le F(b) - F(a)$, and so is a function of bounded variation (@thm:ldiff-monotone).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L^1_{\mathrm{loc}}(\mathbb{R}^n)$ | the space of locally integrable functions on $\mathbb{R}^n$ | @sec:ldiff-averages |
| $A_r f$ | the average of $f$ over the ball $B(x, r)$, as a function of $x$ | @sec:ldiff-averages |
| $Mf$ | the Hardy-Littlewood maximal function of $f$ | @sec:ldiff-maximal |
