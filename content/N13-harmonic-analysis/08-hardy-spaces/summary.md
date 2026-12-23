---
title: Summary
---

- An $H^1$ atom lives on a cube $Q$, has the integral $0$ and satisfies $|a| \le \frac{1}{|Q|}$ (@def:hhs-atom). The space $H^1$ consists of the sums $\sum_j c_j a_j$ with $\sum_j |c_j| < \infty$. Its norm is the infimum over all such sums (@def:hhs-hardy-space), and it is a Banach space (@prop:hhs-complete).
- For $1 < q \le \infty$ the $L^q$ atoms give the same space (@prop:hhs-l2-atoms).
- Let $T$ be bounded on $L^2$, with a kernel that satisfies Hörmander's condition. Then $T$ maps $H^1$ to $L^1$ (@thm:hhs-singular).
- For $f \in L^1$ each of these conditions is equivalent to $f \in H^1$: $M_\Phi f \in L^1$, $\mathcal{G} f \in L^1$ (@thm:hhs-maximal), and $R_j f \in L^1$ for all $j$ (@thm:hhs-riesz). On the line the last one is $Hf \in L^1$.
- The dual space of $H^1$ is BMO. The functional is $\int fb$ if $fb \in L^1$, and $\sum_j c_j \int a_j b$ in general (@thm:hhs-duality).
- Let $n \ge 2$, $1 < p < \infty$, $E \in L^p$, $B \in L^{p'}$, $\operatorname{div} E = 0$ and $\operatorname{curl} B = 0$. Then $E \cdot B \in H^1$ (@thm:hhs-div-curl). So $\det Du \in H^1$ for real $u_i \in W^{1,n}$ (@cor:hhs-jacobian).
- A linear operator that is bounded on $L^2$ and from $H^1$ to $L^1$ is bounded on $L^p$ for $1 < p < 2$ (@thm:hhs-interpolation).
- @alg:hhs-hilbert-l1 computes $\lVert Hf \rVert_1$ for a step function, and @alg:hhs-atoms the dyadic atoms of a table.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H^1(\mathbb{R}^n)$ | the real Hardy space | @sec:hhs-atoms |
| $\lVert f \rVert_{H^1}$ | the infimum of $\sum_j \lvert c_j \rvert$ over all atomic decompositions of $f$ | @sec:hhs-atoms |
| $\mathcal{G} f$ | the grand maximal function | @sec:hhs-maximal |
| $M_\Phi f$ | the maximal function of one kernel $\Phi$ | @sec:hhs-maximal |
| $\ell_b$ | the functional on $H^1$ of a function $b \in \mathrm{BMO}$ | @sec:hhs-duality |
