---
title: Summary
---

- In characteristic $p > 0$ all absolute values are nonarchimedean, and an algebraic extension of a finite field has only the trivial one (@prop:labs-characteristic-p). A place is a class of equivalent nontrivial absolute values (@def:labs-place).
- In a nonarchimedean field each point of a disc is a center, two discs are nested or disjoint, and all discs are open and closed (@prop:labs-discs). The discs of $\mathbb{Z}_p$ are the nodes of a tree.
- With $v(x) = -\log_c \lvert x \rvert$ sizes become orders. The unit disc is a valuation ring, and it determines the place (@prop:labs-same-ring). The value group is discrete or dense (@prop:labs-value-group).
- Finitely many different places are independent: there is an element near given elements at all of them (@thm:labs-weak-approximation). For $\mathbb{Q}$, @alg:labs-approximate finds it.
- The places of $k(t)$ that are trivial on $k$ are the monic irreducible polynomials and $\infty$ (@thm:labs-rational-places). The orders add up to $0$ with the degrees as weights (@prop:labs-product-formula), and @alg:labs-orders computes them.
- The size of the largest term is a multiplicative norm on $K[x]$ for every radius $r > 0$ (@thm:labs-gauss-norm). This contains Gauss's lemma.
- A complete field with an archimedean absolute value is $\mathbb{R}$ or $\mathbb{C}$ (@thm:labs-archimedean). So every archimedean absolute value comes from an embedding in $\mathbb{C}$ (@cor:labs-archimedean-embedding).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $k((t))$ | the field of Laurent series over $k$ | @sec:labs-definition |
| $D(a, r)$ | the closed disc $\lvert x - a \rvert \leq r$ | @sec:labs-geometry |
| $D^{-}(a, r)$ | the open disc $\lvert x - a \rvert < r$ | @sec:labs-geometry |
| $v(x)$ | the valuation $-\log_c \lvert x \rvert$ | @sec:labs-valuation |
| $v_K$ | the valuation of $K$ with the value group $\mathbb{Z}$ | @sec:labs-valuation |
| $\mathcal{O}_K$ | the valuation ring $\lvert x \rvert \leq 1$ | @sec:labs-valuation |
| $\mathfrak{m}_K$ | the maximal ideal $\lvert x \rvert < 1$ | @sec:labs-valuation |
| $k$, $\bar x$ | the residue field $\mathcal{O}_K/\mathfrak{m}_K$, and the class of $x$ in it | @sec:labs-valuation |
| $\operatorname{ord}_P(f)$ | the exponent of $P$ in $f$ | @sec:labs-rational-functions |
| $\operatorname{ord}_\infty(f)$ | the degree of the denominator minus the degree of the numerator | @sec:labs-rational-functions |
| $\lVert g \rVert_r$ | the Gauss norm for the radius $r$ | @sec:labs-gauss-norm |
| $\lVert g \rVert$ | the Gauss norm for $r = 1$ | @sec:labs-gauss-norm |
