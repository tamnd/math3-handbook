---
title: Summary
---

- A cap set is a set in $\mathbb{F}_3^n$ without a line. The largest sizes $c(n)$ for $n \le 6$ are $2, 4, 9, 20, 45, 112$. We proved the first four (@prop:capm-small-caps, @prop:capm-twenty, @exr:capm-dimension-four).
- A polynomial with a nonzero coefficient at a monomial of top degree is not 0 on every grid whose sides are larger than the exponents (@thm:capm-nullstellensatz). The coefficient is a weighted sum of the values on the grid.
- If hyperplanes in $\mathbb{R}^n$ cover all vertices of the cube except exactly one, then there are at least $n$ of them (@thm:capm-cube-cover).
- Polynomials over $\mathbb{F}_p$ without constant terms, with the sum of their degrees smaller than the number of variables, have a common zero that is not 0 (@thm:capm-chevalley). So a graph with average degree above 4 and largest degree at most 5 has a 3-regular subgraph (@thm:capm-regular-subgraph).
- The slice rank of a function that is nonzero exactly on the diagonal of $A \times A \times A$ is $\lvert A \rvert$ (@lem:capm-diagonal). A polynomial of low degree is a sum of few slices (@lem:capm-low-degree).
- So $\lvert A \rvert \le 3M(n) \le 3 \cdot 2.7552^n$ for each cap set $A \subseteq \mathbb{F}_3^n$ (@thm:capm-ellenberg-gijswijt).
- A family of subsets of $[n]$ without a sunflower with three petals has at most $3(n+1) \big( \frac{3}{2^{2/3}} \big)^n$ members (@thm:capm-naslund-sawin). The base is $1.8898\ldots$
- Products of caps are caps (@prop:capm-product). So the rates $c(n)^{1/n}$ have a limit $\gamma$ with $c(n) \le \gamma^n \le 2.7552^n$ (@cor:capm-limit). A union of products gives $\gamma \ge 2.2099$ (@ex:capm-dimension-150). The best published lower bound is $2.2202$.
- The same upper bound holds for lists with three colors (@prop:capm-three-colors), and there the base $2.7551\ldots$ is right (@rem:capm-sharp). So a better bound for caps needs a new idea.
- A search with symmetry finds the largest caps in dimensions 1 to 3 (@alg:capm-search).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $c(n)$ | the largest number of points of a cap set in $\mathbb{F}_3^n$ | @sec:capm-opening |
| $\deg f$ | the total degree of the polynomial $f$ | @sec:capm-nullstellensatz |
| $w_S(a)$ | the weight of the point $a$ of the finite set $S$ | @sec:capm-nullstellensatz |
| $F^A$ | the vector space of all functions from $A$ to $F$ | @sec:capm-slice-rank |
| $T(x, y, z)$ | the polynomial that sees lines, or sunflowers | @sec:capm-cap-sets |
| $\lvert \alpha \rvert$ | the sum of the exponents $\alpha_1, \dots, \alpha_n$ | @sec:capm-cap-sets |
| $M(n)$ | the number of monomials with exponents at most 2 and degree at most $\frac{2n}{3}$ | @sec:capm-cap-sets |
| $\gamma$ | the limit of the rates $c(n)^{1/n}$ | @sec:capm-constructions |
| $\mathcal{B}$ | the ten triples in $[6]$ for the cap with 112 points | @sec:capm-constructions |
| $\theta$ | the smallest value $2.75510\ldots$ of $u^{-2/3}(1 + u + u^2)$ | @sec:capm-limits |
