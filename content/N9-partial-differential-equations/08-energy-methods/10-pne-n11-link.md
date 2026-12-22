---
title: "Link: Sobolev spaces"
---

This section shows where the energy space leads.

## The space behind the energy {#sec:pne-n11-link link=N11}

N11 builds a whole family of spaces of functions with weak derivatives in $L^2(U)$, the Sobolev spaces. The energy space $V(U)$ is one of them, and there it is called $H_0^1(U)$. The theorem of this chapter then goes further in three directions.

*Other equations.* Let the heat conductivity depend on the place and the direction, as a matrix $A(x)$ with bounded measurable entries and $\xi \cdot A(x) \xi \ge a_0 |\xi|^2$ for some $a_0 > 0$. The equation is $-\operatorname{div}(A \nabla u) = f$. Its weak form is $B(u, v) = \int_U f v \, dx$ with $B(u, v) = \int_U A \nabla u \cdot \nabla v \, dx$. If $A$ is not symmetric, then $B$ is not an inner product. But the Lax-Milgram theorem (@thm:hilb-lax-milgram) gives exactly one solution $u \in V(U)$.

*Boundary values.* A function in $H^1(U)$ has values on a smooth boundary in a precise sense. Hadamard's function $g$ is not among them.

*Smoothness.* If $f$ and $\partial U$ are smooth, then the weak solution is smooth up to the boundary. So existence in the energy space, together with this theorem, gives classical solutions.

::: check chk:pne-n11-link
1. Let $U = (0, 1)$ and let $u \in C^1[0, 1]$ with $u(0) = u(1) = 0$. Is $\max |u| \le D(u)^{1/2}$?
2. What does the condition $a_0 > 0$ give, and what can happen for $a_0 = 0$?
:::
