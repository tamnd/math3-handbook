---
title: Summary
---

- An equation $-A : D^2 u = f$ with measurable $A$ has no weak form. For $A = I + b \, \frac{x \otimes x}{|x|^2}$ the function $|x|^\gamma - 1$ is a second solution of the Dirichlet problem with $f = 0$. It is in $W^{2,p}(B_1)$ exactly for $p < \frac{n}{2 - \gamma}$, and this limit is below $n$ (@prop:eks-nonuniqueness).
- At a point of the upper contact set a plane touches the graph from above (@def:eks-contact). The slopes of these planes fill a ball (@lem:eks-contact), and the volume of the ball is at most the integral of $|\det D^2 u|$.
- If $u \le 0$ on $\partial U$, the Alexandrov maximum principle bounds $\max u$ by $C_n \, \frac{d}{a_0} \, \lVert f_+ \rVert_{L^n}$ for $u \in W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$, with an integral only over the set where $u$ is large (@thm:eks-abp). It also holds with a bounded drift (@prop:eks-abp-drift).
- For $c \ge 0$ a strong solution in $W^{2,n}_{\mathrm{loc}}(U) \cap C(\bar U)$ is unique (@cor:eks-uniqueness). In a domain of small volume $c$ may have any sign (@prop:eks-small-volume).
- If $A$ is continuous on $\bar U$ and $\partial U$ is smooth, then $Lu = f$ with $u = 0$ on $\partial U$ has exactly one solution in $W^{2,p}(U)$ for each $f \in L^p(U)$, $p \ge n$, $p > 1$ (@thm:eks-solvability).
- A barrier (@lem:eks-barrier) and the maximum principle show: a supersolution $u \ge 0$ that is at most $1$ somewhere in $Q_3$ is below $M$ on a set of measure at least $\mu$ in $Q_1$ (@lem:eks-measure).
- A covering lemma (@lem:eks-covering) carries this to all scales. So $|\{ u > t \} \cap Q_1|$ decays like $t^{-\varepsilon}$ (@thm:eks-weak-harnack). The exponent must be small if $\frac{a_1}{a_0}$ is large (@ex:eks-decay).
- Solutions satisfy Harnack's inequality (@thm:eks-harnack) and are Hölder continuous (@thm:eks-holder), with constants that depend only on $n$, $a_0$ and $a_1$.
- Differences of solutions of $F(D^2 u) = 0$ solve linear equations with bounded coefficients. So solutions of class $C^2$ have an estimate in $C^{1,\gamma}$ without convexity of $F$ (@prop:eks-c1-estimate).
- Nine points of a grid are enough for a monotone scheme exactly if $a_{11}, a_{22} \ge |a_{12}|$. This holds for all turned axes if and only if the ratio of the eigenvalues is at most $3 + 2 \sqrt2$ (@prop:eks-nine-points). For smooth solutions the error is of order $h^2$ (@prop:eks-convergence). The weights give the probabilities of a random walk (@eq:eks-walk).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $A : D^2 u$ | the sum of the products of the coefficients a_ij and the second derivatives of u | @sec:eks-opening |
| $\Gamma^+$ | the upper contact set of a function, the points where a plane touches the graph from above | @sec:eks-abp |
| $C_n$ | the constant 1/(n omega_n^(1/n)) of the Alexandrov maximum principle, as C_n | @sec:eks-abp |
| $Q_l$ | the closed cube with center 0 and side l, as Q_l | @sec:eks-measure |
| $Q_l(x_0)$ | the closed cube with center x_0 and side l, as Q_l(x_0) | @sec:eks-measure |
| $\varphi$ | the barrier, a function that is at least 2 on Q_3 and a subsolution outside Q_1 | @sec:eks-measure |
| $M$ | the largest value of the barrier, the height in the measure estimate | @sec:eks-measure |
| $\mu$ | the least measure of the part of Q_1 where a supersolution is below M | @sec:eks-measure |
| $\varepsilon$ | the exponent in the decay of the set where a supersolution is large | @sec:eks-covering |
| $\mathcal{S}$ | the space of the symmetric n x n matrices | @sec:eks-nonlinear |
| $F$ | a function of a symmetric matrix, the left side of a fully nonlinear equation | @sec:eks-nonlinear |
| $F_{ij}$ | the derivative of F in the entry ij of its matrix, as F_{ij} | @sec:eks-nonlinear |
| $\delta_e^2 u$ | the second difference of a grid function in the direction e | @sec:eks-computing |
| $w_e$ | the weight of the direction e in a difference scheme | @sec:eks-computing |
| $L_h$ | the difference operator with the step h, as L_h | @sec:eks-computing |
