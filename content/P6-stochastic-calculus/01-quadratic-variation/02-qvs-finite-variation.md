---
title: Processes of finite variation
---

In this chapter, as in the whole volume, $(\Omega, \mathcal{F}, \mathbb{P})$ is a probability space with one filtration $(\mathcal{F}_t)_{t \ge 0}$ that satisfies the [[usual-conditions|usual conditions]] (@def:ctm-usual-conditions). Adapted means adapted to this filtration. A process is continuous when every path is continuous. Two processes are taken as equal when they are indistinguishable, and equalities between random variables hold almost surely.

::: definition def:qvs-finite-variation (Process of finite variation)
A **process of finite variation** is a continuous adapted process $A$ such that every path $s \mapsto A_s(\omega)$ has bounded variation on $[0, t]$ for every $t$ (@def:bv-bounded-variation). Its variation process is $V_t = V_0^t(A)$, the total variation of the path on $[0, t]$ (@def:bv-variation).
:::

The variation process is continuous, since the path is (@prop:bv-variation-continuous). It is adapted, because by @prop:bv-mesh-limit $V_t$ is the limit of the sums $V(A, \pi_n)$ along the partitions of $[0, t]$ into $n$ equal pieces, and each sum is $\mathcal{F}_t$-measurable. By Jordan's decomposition (@thm:bv-jordan),
$$ A_t - A_0 = A^+_t - A^-_t , \qquad A^\pm_t = \tfrac12 \big( V_t \pm (A_t - A_0) \big) , $$ {#eq:qvs-jordan}
where $A^+$ and $A^-$ are continuous adapted increasing processes, $0$ at time $0$, with $A^+ + A^- = V$. A continuous adapted increasing process is of finite variation, with $V_t = A_t - A_0$.

For example, $A_t = \int_0^t B_s \, ds$ is of finite variation. Its path has the continuous derivative $B_t$, so its variation on $[0, t]$ is $V_t = \int_0^t \lvert B_s \rvert \, ds$ by @prop:bv-lipschitz. @fig:qvs-fv-path shows both.

::: figure fig:qvs-fv-path {fig=p6-qvs-fv-path width=0.95 panels=2}
(a) A Brownian path $B$ on $[0, 1]$. (b) The process $A_t = \int_0^t B_s \, ds$ (solid) and its variation process $V_t = \int_0^t \lvert B_s \rvert \, ds$ (dashed). $A$ rises where $B > 0$ and falls where $B < 0$, while $V$ rises at the rate $\lvert B_t \rvert$ all the time.
:::

Each path of an increasing continuous process defines a [[lebesgue-stieltjes-measure|Lebesgue-Stieltjes measure]] on $[0, \infty)$ (N6, Chapter 3), with the mass $A_t - A_s$ on $(s, t]$ and no atoms. By @eq:qvs-jordan a path of finite variation defines a signed measure $dA = dA^+ - dA^-$ on each interval $[0, t]$.

::: proposition prop:qvs-stieltjes-pathwise (The integral path by path)
Let $A$ be a process of finite variation with the variation process $V$, and let $H$ be a process whose paths are Borel functions with $\int_0^t \lvert H_s \rvert \, dV_s < \infty$ for all $t$. Put
$$ (H \cdot A)_t = \int_0^t H_s \, dA_s = \int_0^t H_s \, dA^+_s - \int_0^t H_s \, dA^-_s , $$ {#eq:qvs-stieltjes}
path by path. Then:

1. $\lvert (H \cdot A)_t \rvert \le \int_0^t \lvert H_s \rvert \, dV_s$;
2. every path of $H \cdot A$ is continuous and has bounded variation on each $[0, t]$, with $V_0^t(H \cdot A) \le \int_0^t \lvert H_s \rvert \, dV_s$;
3. if every path of $H$ is continuous, then $(H \cdot A)_t$ is the limit of the sums $\sum_k H_{\xi_k} (A_{t_k} - A_{t_{k-1}})$, with any $\xi_k \in [t_{k-1}, t_k]$, along partitions of $[0, t]$ with mesh tending to $0$. So it is the Riemann-Stieltjes integral of @def:bv-rs-integral.
:::

::: proof
Fix $\omega$. Part 1 holds because $\lvert \int H \, dA^+ - \int H \, dA^- \rvert \le \int \lvert H \rvert \, d(A^+ + A^-)$ and $A^+ + A^- = V$. For part 2, the measures $dA^\pm$ have no atoms, so $\int_0^s H \, dA^\pm \to \int_0^t H \, dA^\pm$ as $s \to t$ by dominated convergence. Along a partition of $[0, t]$, part 1 on each piece gives $\sum_k \lvert (H \cdot A)_{t_k} - (H \cdot A)_{t_{k-1}} \rvert \le \sum_k \int_{t_{k-1}}^{t_k} \lvert H_s \rvert \, dV_s = \int_0^t \lvert H_s \rvert \, dV_s$. For part 3, the sum along $\pi$ with the points $\xi_k$ is $\int_0^t H^\pi \, dA$ for the step function $H^\pi_s = H_{\xi_k}$ on $(t_{k-1}, t_k]$. The path of $H$ is uniformly continuous on $[0, t]$, so $\sup_s \lvert H^\pi_s - H_s \rvert \to 0$ as $\lvert \pi \rvert \to 0$, whatever the points $\xi_k$, and part 1 gives $\lvert \int_0^t (H^\pi - H) \, dA \rvert \le V_t \sup_s \lvert H^\pi_s - H_s \rvert \to 0$.
:::

Is $H \cdot A$ adapted? The answer needs more than adaptedness of $H$, because $(H \cdot A)_t$ depends on all the values $H_s$ with $s \le t$ at once.

::: definition def:qvs-progressive (Progressive process)
A process $H$ is a **progressive process** if for each $t$ the map $(s, \omega) \mapsto H_s(\omega)$ on $[0, t] \times \Omega$ is measurable for $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$.
:::

A progressive process is adapted, and its paths are Borel functions, since the sections of a function measurable for a product σ-algebra are measurable.

::: proposition prop:qvs-continuous-progressive (Continuous processes are progressive)
1. A continuous adapted process is progressive.
2. Let $A$ be a process of finite variation with the variation process $V$, and let $H$ be progressive with $\int_0^t \lvert H_s \rvert \, dV_s < \infty$ for all $t$. Then $H \cdot A$ is a process of finite variation.
:::

::: proof
Part 1 is @exr:qvs-progressive. For part 2, @prop:qvs-stieltjes-pathwise gives continuity and finite variation, so it remains to show that $(H \cdot A)_t$ is $\mathcal{F}_t$-measurable. Fix $t$, and let $\mathcal{D}$ be the family of sets $D \in \mathcal{B}([0, t]) \otimes \mathcal{F}_t$ for which $\int_0^t \mathbf{1}_D(s, \cdot) \, dA^+_s$ is $\mathcal{F}_t$-measurable. For $D = (a, b] \times F$ with $F \in \mathcal{F}_t$ the integral is $\mathbf{1}_F \, (A^+_b - A^+_a)$, and for $D = \{0\} \times F$ it is $0$. These sets form a π-system that generates $\mathcal{B}([0, t]) \otimes \mathcal{F}_t$. By monotone convergence $\mathcal{D}$ is closed under increasing unions, and it is closed under proper differences, so it is a λ-system. By @thm:salg-pi-lambda, $\mathcal{D}$ is the whole product σ-algebra. By linearity and monotone convergence, $\int_0^t H_s \, dA^+_s$ is $\mathcal{F}_t$-measurable for every measurable $H \ge 0$, and the same holds for $A^-$. Splitting $H = H^+ - H^-$ gives the claim.
:::

::: check chk:qvs-finite-variation
1. Which of $t^2 + B_t$, $\max_{s \le t} B_s$ and $\int_0^t B_s^2 \, ds$ are processes of finite variation?
2. For $A_t = \int_0^t B_s \, ds$, find $\mathbb{E}[V_1]$.
:::
