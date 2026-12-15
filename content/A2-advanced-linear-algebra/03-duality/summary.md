---
title: Summary
---

- A linear functional on $V$ is a linear map $V \to F$. The functionals form the dual space $V^{*} = \operatorname{Hom}(V, F)$. On $F^n$ a functional is a row, and evaluation at a point, the integral and the trace are functionals. A nonzero functional has a kernel of codimension 1.
- A basis $b_1, \dots, b_n$ of $V$ has a dual basis $\varphi_1, \dots, \varphi_n$ with $\varphi_i(b_j) = \delta_{ij}$, so $\dim V^{*} = \dim V$ (@thm:dual-basis). The $\varphi_i$ read off coordinates, and in $F^n$ they are the rows of $B^{-1}$ (@alg:dual-basis). Each $\varphi_i$ depends on the whole basis.
- The trace is, up to a factor, the only functional on matrices with $f(XY) = f(YX)$ (@prop:dual-trace-unique).
- The evaluation map $E(v) = \operatorname{ev}_v$ from $V$ to the double dual $V^{**}$ is one to one in any dimension. It needs no basis, and in finite dimension it is an isomorphism (@thm:dual-double-dual). In infinite dimension it is not onto.
- The annihilator $W^0$ of a subspace $W$ is the set of the functionals that are zero on $W$. It is the dual of $V/W$, and $\dim W + \dim W^0 = \dim V$ (@thm:dual-annihilator-dimension). The map $W \mapsto W^0$ matches the subspaces of $V$ with those of $V^{*}$ and reverses inclusion.
- The dual map of $T \colon V \to W$ is $T'(\psi) = \psi \circ T$, from $W^{*}$ to $V^{*}$. Its matrix in the dual bases is the transpose (@thm:dual-map-matrix), and $(ST)' = T'S'$.
- $\ker T' = (\operatorname{im} T)^0$ and $\operatorname{im} T' = (\ker T)^0$. So $\operatorname{rank} T' = \operatorname{rank} T$, which is the equality of row rank and column rank (@thm:dual-map-rank).
- The subspaces of codimension 1 are the kernels of the nonzero functionals. The solution set of $m$ independent homogeneous equations has dimension $n - m$.
- For distinct nodes $t_0, \dots, t_n$ the Lagrange basis of $\mathcal{P}_n$ has the evaluations $\operatorname{ev}_{t_i}$ as its dual basis (@prop:dual-lagrange). So $p = \sum_i p(t_i) l_i$, and every functional, such as the integral, is $\sum_i \Lambda(l_i) \operatorname{ev}_{t_i}$. This gives the weights of quadrature rules, such as $\frac16, \frac23, \frac16$ for Simpson's rule.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V^{*}$ | the dual space of a vector space | @sec:dual-functionals |
| $\operatorname{ev}_{t}$ | the evaluation at a point or a vector, as a functional | @sec:dual-functionals |
| $V^{**}$ | the double dual of a vector space | @sec:dual-double-dual |
| $W^0$ | the annihilator of a subspace | @sec:dual-annihilators |
| $T'$ | the dual map of a linear map | @sec:dual-map |
