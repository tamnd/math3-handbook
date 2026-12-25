---
title: "Schauder estimates"
---

Chapter 4 bounds the second derivatives of a solution in the mean. An engineer who fears a crack wants to know them at each point. If $f$ is continuous, are the second derivatives of the solution of $-\Delta u = f$ continuous?

The answer is no, by a small margin. The function $xy \sqrt{-\log r}$ has a continuous Laplacian, but its mixed derivative is not bounded. The margin is a logarithm, and a little more than continuity removes it. If $|f(x) - f(y)| \le C |x - y|^\gamma$ with some $\gamma \in (0, 1)$, then the second derivatives satisfy the same condition. This is Schauder's theorem, and this chapter proves it for operators with variable coefficients.

::: figure fig:esc-opening {fig=n11-esc-opening width=0.95}
The function $u = xy \sqrt{-\log r}$ on the diagonal $x = y$. (a) The value of $-\Delta u$ against $r$ on a logarithmic scale: it goes to $0$ as $r \to 0$. (b) The mixed derivative $\partial_{12} u$ at the same points: it grows without bound. The dashed curve is $\sqrt{-\log r}$.
:::

The proof has two ideas. The first measures the smoothness of a function by its mean square distance to a constant in small balls. Integrals of this kind go well with weak solutions. The second replaces the coefficients in a small ball by their values at the center. For constant coefficients the solutions are smooth, and the error of the replacement is small, because the coefficients change little in a small ball.

An estimate for functions that we do not have yet looks useless. In fact it produces them. If every solution of a family of problems satisfies the same bound, then we can walk from the Laplace operator to any operator of the family, and the solution comes along. So the chapter ends the way it should: with a solution of the Dirichlet problem that has two continuous derivatives up to the boundary.

## Goals

After this chapter you can:

- decide from integrals over small balls if a function is Hölder continuous;
- compare a solution with the solution for frozen coefficients, and add up the errors over all scales;
- state the interior and the global Schauder estimate, and say what the constant depends on;
- turn an estimate into an existence theorem by the method of continuity;
- raise the smoothness of a solution step by step, for linear equations and for $-\Delta u = f(u)$;
- measure a Hölder exponent on a computer.

## Prerequisites

From Chapter 2: Hölder spaces (@def:esm-holder-space) and the embedding theorem (@thm:esm-embedding). From Chapter 3: weak solutions (@def:ewk-weak-solution) and their existence (@thm:ewk-existence). From Chapter 4: Caccioppoli's inequality (@prop:edq-caccioppoli), interior regularity (@thm:edq-interior, @thm:edq-interior-smooth), difference quotients (@lem:edq-rules) and the smooth Dirichlet problem (@cor:edq-classical). From Chapter 5: the bound of a solution by its data (@prop:emx-bound) and classical solutions (@prop:emx-classical). From N3: the theorem of Arzelà and Ascoli (@thm:asc-arzela-ascoli) and the Neumann series (@prop:cmap-neumann). From N6: Lebesgue points (@thm:ldiff-lebesgue-differentiation). From N7: the Fredholm alternative (@thm:fred-alternative). From N9: Poincaré's inequality (@prop:psv-poincare) and, in the exercises, Weyl's lemma (@thm:plp-weyl).

In this chapter $0 < \gamma < 1$, if nothing else is said. The operator is in nondivergence form,
$$ Lu = -\sum_{i,j=1}^n a_{ij} \, \partial_{ij} u + b \cdot \nabla u + c u , $$ {#eq:esc-operator}
with $a_{ij} = a_{ji}$ and $A(x) \xi \cdot \xi \ge a_0 |\xi|^2$, $a_0 > 0$. We say that $L$ *has the bounds $a_0$, $\Lambda$ on $U$* if this holds and the norms of all $a_{ij}$, $b_i$ and $c$ in $C^{0,\gamma}(\bar U)$ are at most $\Lambda$. The letter $C$ stands for constants that can change from line to line; the text lists what they depend on.
