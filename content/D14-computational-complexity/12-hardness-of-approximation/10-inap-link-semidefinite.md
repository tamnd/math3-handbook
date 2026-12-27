---
title: "Link: semidefinite programs"
---

This section is for the readers of C4 Optimization. No other section of this book depends on it.

## The dual bounds the cut {#sec:inap-link-dual-bound link=C4}

In @ex:inap-five-cycle we proved that no choice of vectors is better than $4.5225$. Such a proof exists for every graph, and it comes from the dual program (@def:ipm-sdp). Let $L$ be the symmetric matrix with
$$
x^{\mathsf{T}} L x = \sum_{ij \in E} w_{ij} (x_i - x_j)^2 \qquad \text{for all } x \in \mathbb{R}^n .
$$
For unit vectors $v_1, \dots, v_n$ with the matrix $X_{ij} = \langle v_i, v_j \rangle$ the value of @eq:inap-vector-program is $\frac14 \langle L, X \rangle$. So the program and its dual are
$$
\text{maximize } \tfrac14 \langle L, X \rangle, \ X_{ii} = 1, \ X \succeq 0, \qquad \text{minimize } \sum_{i=1}^n y_i, \ \operatorname{diag}(y) - \tfrac14 L \succeq 0 .
$$
A feasible $y$ bounds each cut directly. For signs $x_i$ the cut has the weight $\frac14 x^{\mathsf{T}} L x \leq \sum_i y_i x_i^2 = \sum_i y_i$. This is the first part of @thm:ipm-sdp-duality. For the second part we need strictly feasible points: $X = I$ and $y$ with large equal entries. So both programs have solutions, and their values are equal.

If $\lambda$ is the largest eigenvalue of $L$, then $y_i = \lambda/4$ is feasible. So
$$
\mathrm{maxcut}(G) \leq \mathrm{sdp}(G) \leq \frac{n \lambda}{4} .
$$ {#eq:inap-eigenvalue-bound}
For the cycle with five vertices this bound is reached. For other graphs the entries of the best $y$ can be different.

For the goal of this chapter the dual has a second use. An algorithm that outputs a cut together with a feasible $y$ gives a *proof* that its answer is good. Nobody has to trust the random bits: compute the weight of the cut, check that $\operatorname{diag}(y) - \frac14 L$ is positive semidefinite, and divide. If $w(E) > 0$, then by @thm:inap-goemans-williamson and strong duality there are a cut and a $y$ with a quotient of at least $0.878$.

C4 solves such programs with interior point methods, and its Section 9.7 has the barrier $-\log \det X$ for the cone of positive semidefinite matrices. The ellipsoid method behind @eq:inap-accuracy is the older way to a time bound in the length of the input.

::: check chk:inap-link-semidefinite
1. Compute $L$ and its largest eigenvalue for a triangle with weights $1$. Which bound does @eq:inap-eigenvalue-bound give?
2. For a graph with one edge and a third vertex without edges, find a feasible $y$ with the sum $1$. Compare with $n\lambda/4$.
:::
