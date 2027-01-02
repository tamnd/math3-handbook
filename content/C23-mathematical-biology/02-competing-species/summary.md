---
title: Summary
---

- Two competitors in scaled form are $x' = x(1 - x - ay)$, $y' = \rho y(1 - y - bx)$ with $a, b, \rho > 0$ (@eq:lvco-scaling, @def:lvco-competition). For $x(0), y(0) > 0$: if $a < 1 < b$ the first species wins, if $b < 1 < a$ the second wins, if $a, b < 1$ the solution tends to $E$, and if $a, b > 1$ the stable curve of the saddle $E$ divides the starts (@thm:lvco-two-competitors). The rate $\rho$ plays no part (@ex:lvco-slow-winner).
- For a competitive or cooperative $C^1$ system on an open set of the plane, a solution that exists for all $t \ge 0$ has both coordinates monotone from some time on (@def:lvco-competitive-system, @thm:lvco-planar-monotone). So a bounded solution has a limit, which is an equilibrium where the field extends continuously, and there is no periodic orbit (@cor:lvco-planar-convergence).
- Let $n$ species with positive starts grow by $x_i' = x_i(\sum_j b_{ij} R_j(t) - m_i)$ with $R$ continuous, and let them stay bounded. If $\mathbf{m}$ is not in the column space of $B$, then $\min_i x_i(t) \to 0$ (@thm:lvco-exclusion). Take one resource with all $b_i, m_i > 0$, and let $m_1/b_1 < m_i/b_i$ for all $i \ne 1$ (@thm:lvco-one-resource). If $x_1$ is bounded, every other species tends to $0$ at an exponential rate.
- For $x_i' = x_i(\mathbf{r} + A\mathbf{x})_i$, a solution with $0 < \delta \le x_i(t) \le M$ for all $i$ and all $t \ge 0$ has time averages whose limit points are inner equilibria, and the averages tend to $-A^{-1}\mathbf{r}$ if $A$ is invertible (@def:lvco-general, @prop:lvco-averages). If there is no inner equilibrium, a vector $\mathbf{c}$ with $\mathbf{c}^{\mathsf T}(\mathbf{r} + A\mathbf{x}) < 0$ on $\mathbb{R}^n_{>0}$ exists, and a positive solution that exists for all $t \ge 0$ has no limit point in $\mathbb{R}^n_{>0}$ (@lem:lvco-separation, @thm:lvco-no-inner-equilibrium).
- With an inner equilibrium $\mathbf{x}^*$ and weights $w_i > 0$, the function $V$ of @eq:lvco-volterra-function has $\dot V = \frac12 (\mathbf{x} - \mathbf{x}^*)^{\mathsf T}(DA + A^{\mathsf T}D)(\mathbf{x} - \mathbf{x}^*)$. If this matrix is negative definite, $\mathbf{x}^*$ attracts all of $\mathbb{R}^n_{>0}$; if it is negative semidefinite, $\mathbf{x}^*$ is stable and LaSalle's principle applies (@thm:lvco-global-stability). For a predator with a logistic prey and positive starts, the predator survives at a stable inner equilibrium exactly when $K > d/\sigma$ (@cor:lvco-predator-capacity).
- Take the Rosenzweig-MacArthur model with $K > 0$, $m > d > 0$ and $\hat x = d/(m - d)$ (@def:lvco-rosenzweig-macarthur, @thm:lvco-rosenzweig). For $\hat x \ge K$ every solution with $x(0) > 0$ tends to $(K, 0)$. For $(K - 1)/2 \le \hat x < K$ the equilibrium $E$ attracts the open quadrant. For $\hat x < (K - 1)/2$ every positive start other than $E$ tends to a periodic orbit. A larger $K$ moves the system from rest to cycles, the paradox of enrichment (@ex:lvco-enrichment).
- In the May-Leonard system the ratio $P/S^3$ has the derivative $(P/S^4)(1 - (\alpha + \beta)/2) \sum_{i<j}(x_i - x_j)^2$ (@def:lvco-may-leonard, @lem:lvco-cyclic-identity). Take a positive start (@thm:lvco-may-leonard). If $\alpha + \beta < 2$, the solution tends to $\mathbf{x}^*$. If $\alpha + \beta = 2$ and $\alpha \ne \beta$, a solution off the diagonal tends to the periodic orbit $S = 1$, $P = c$. If $\alpha + \beta > 2$, then off the diagonal $P \to 0$, and with $\beta < 1 < \alpha$ the limit set is the heteroclinic cycle $\Gamma$. For $\alpha = 1.4$ and $\beta = 0.8$ the computed waits near the saddles grow by factors that approach $(\alpha - 1)/(1 - \beta) = 2$; @sec:lvco-may-leonard gives a reason for this, not a proof.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x, y$ | the sizes of two species at time t, real numbers | @sec:lvco-opening |
| $a, b$ | the scaled numbers of competition of two competitors | @sec:lvco-opening |
| $\rho$ | the ratio of the growth rates of two competitors | @sec:lvco-opening |
| $E$ | the inner equilibrium of a planar model | @sec:lvco-two-competitors |
| $R_j$ | the level of resource j at time t | @sec:lvco-exclusion |
| $b_{ij}$ | the rate at which species i turns resource j into growth | @sec:lvco-exclusion |
| $m$ | the vector of the death rates in the model of resources; in the predator model the largest rate of eating | @sec:lvco-exclusion |
| $q$ | the dilution rate of a chemostat | @sec:lvco-exclusion |
| $\mathbf{r}, A$ | the growth rates and the matrix of interactions of a Lotka-Volterra system of n species | @sec:lvco-averages |
| $\mathbf{x}^*$ | an inner equilibrium, with all coordinates positive | @sec:lvco-averages |
| $\mathbb{R}^n_{>0}$ | the open orthant, the points with all coordinates positive | @sec:lvco-averages |
| $w_i$ | the weights of the Lyapunov function, with $D$ the diagonal matrix of them | @sec:lvco-lyapunov |
| $\sigma$ | the rate at which eaten prey turns into predators | @sec:lvco-lyapunov |
| $d$ | the death rate of a predator | @sec:lvco-lyapunov |
| $h$ | the functional response $x/(1 + x)$ | @sec:lvco-rosenzweig-macarthur |
| $\hat x$ | the break-even prey level of the predator | @sec:lvco-rosenzweig-macarthur |
| $\psi$ | the Dulac function of the Rosenzweig-MacArthur model | @sec:lvco-rosenzweig-macarthur |
| $\alpha, \beta$ | the effect of the next species and the effect of the second next species in the May-Leonard system | @sec:lvco-may-leonard |
| $S, P$ | the sum and the product of the three sizes | @sec:lvco-may-leonard |
| $\Gamma$ | the heteroclinic cycle of the May-Leonard system | @sec:lvco-may-leonard |
