---
title: Summary
---

- An operator $Lu = -\operatorname{div}(A \nabla u) + b \cdot \nabla u + cu$ is uniformly elliptic if $A \xi \cdot \xi \ge a_0 |\xi|^2$ and $|A \xi| \le a_1 |\xi|$ (@def:ewk-elliptic). A weak solution satisfies $a(u, v) = \ell(v)$ for all $v \in H_0^1(U)$ (@def:ewk-weak-solution).
- At a surface where $A$ jumps, the weak equation contains two conditions: $u$ and the flux $A \nabla u \cdot \nu$ are continuous (@prop:ewk-transmission).
- The right sides are the elements $f_0 - \operatorname{div} F$ of $H^{-1}(U)$ with $f_0, F$ in $L^2$ (@prop:ewk-dual). A charge on a surface is one of them (@ex:ewk-surface-charge).
- The form is coercive up to a multiple of $\lVert u \rVert^2$ (@lem:ewk-energy). So $Lu + \mu u = \ell$ has exactly one solution in $H_0^1(U)$ for large $\mu$. For bounded $U$, $b = 0$ and $c \ge 0$ no shift is needed (@thm:ewk-existence).
- For bounded $U$ uniqueness implies existence. In general $Lu = \ell$ has a solution if and only if $\ell$ vanishes on the finite-dimensional space $N^*$ (@thm:ewk-fredholm). The exceptional numbers $\mu$ of $Lu = \mu u$ have no finite accumulation point (@cor:ewk-spectrum).
- Dirichlet conditions are built into the space. Neumann and Robin conditions are natural: they follow from testing with all of $H^1(U)$ (@thm:ewk-neumann, @prop:ewk-robin). The Neumann problem needs data with the sum $0$.
- For symmetric $A$ the solution is the minimum of an energy (@prop:ewk-minimum).
- If $A_k \to A$ almost everywhere with the same bounds, the solutions converge in $H^1(U)$ (@prop:ewk-stability). If the coefficients oscillate, the limit has other coefficients: thin layers act across the layers with their harmonic mean (@prop:ewk-harmonic-mean).
- The same method solves $\Delta^2 u = f$ in $H_0^2(U)$, because there $\int_U |D^2 u|^2 \, dx = \int_U |\Delta u|^2 \, dx$ (@lem:ewk-hessian, @prop:ewk-plate).
- Linear finite elements have an energy error of at most $C h \lVert D^2 u \rVert$ if $u \in H^2(U)$ and the angles stay away from $0$. The error tends to $0$ for every weak solution (@thm:ewk-fem).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L$ | an elliptic operator of the second order | @sec:ewk-definition |
| $a_0$, $a_1$ | the lower and the upper bound of a uniformly elliptic matrix A, as a_0 and a_1 | @sec:ewk-definition |
| $a(u, v)$ | the bilinear form of an elliptic operator, as a(u, v) | @sec:ewk-definition |
| $\ell$ | a bounded linear functional, the right side of a weak equation | @sec:ewk-definition |
| $D(u, v)$ | the integral of the product of the gradients of u and v, as D(u, v) | @sec:ewk-definition |
| $H^{-1}(U)$ | the dual space of H_0^1(U), the bounded linear functionals on it | @sec:ewk-dual |
| $\Sigma$ | the set of the real numbers mu for which Lu = mu u has a weak solution other than 0 | @sec:ewk-fredholm |
| $J(v)$ | the energy of v, whose minimum is the weak solution, as J(v) | @sec:ewk-energy |
| $D^2 u$ | the matrix of the second derivatives of u, as D^2 u | @sec:ewk-plate |
| $\mathcal{T}$ | a triangulation of a polygon | @sec:ewk-fem |
| $V_\mathcal{T}$ | the continuous functions that are linear on each triangle of a triangulation and 0 on the boundary | @sec:ewk-fem |
