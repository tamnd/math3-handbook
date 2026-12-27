---
title: The zero section
---

The same method works for a question on Lagrangian submanifolds. Let $O$ be the zero section of $T^*T^n = T^n \times \mathbb{R}^n$, and move it by a Hamiltonian flow. How many points must $\varphi(O)$ and $O$ have in common? The points $(x, y)$ of the lift $\mathbb{R}^{2n}$ now have a periodic position $x$ and a momentum $y$ without a period.

## Free ends

Let $\varphi = \varphi_H$ with $H$ of compact support in $T^*T^n$. Then the lifted flow $\tilde\varphi_t$ commutes with the shifts of $x$ by integer vectors, and it is the identity for large $|y|$. So the proof of @lem:genf-small-steps works again, and for large $N$ we have $\tilde\varphi_1 = \Phi_{N - 1} \circ \dots \circ \Phi_0$. Each $\Phi_j$ satisfies $\lVert d\Phi_j - 1 \rVert \le \frac13$. By @eq:genf-v-integral its function $V_j(x', y)$ is periodic in $x'$ and zero for large $|y|$.

A point of $\varphi(O) \cap O$ belongs to a path $z_0, z_1, \dots, z_N$ with $z_{j + 1} = \Phi_j(z_j)$, $y_0 = 0$ and $y_N = 0$. The path is not closed, but its ends may move on $O$. So we take the variables $x_1, \dots, x_N$ and $y_1, \dots, y_{N - 1}$, put $y_0 = 0$, and define
$$ \mathcal{A}_0 = -V_0(x_1, 0) + \sum_{j = 1}^{N - 1}\Bigl( \langle y_j, x_{j + 1} - x_j \rangle - V_j(x_{j + 1}, y_j) \Bigr) . $$ {#eq:genf-free-action}
The point $x_0$ does not occur, because it would stand in the product with $y_0 = 0$.

::: theorem thm:genf-zero-section (Images of the zero section) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $\varphi \in \operatorname{Ham}(T^*T^n)$. Then $\varphi(O)$ and $O$ have at least $n + 1$ common points. If they are transversal at each common point, then they have at least $2^n$ common points.
:::

::: proof
*Critical points.* The derivatives of $\mathcal{A}_0$ are
$$ \frac{\partial\mathcal{A}_0}{\partial y_j} = x_{j + 1} - x_j - \partial_yV_j(x_{j + 1}, y_j) \quad (1 \le j \le N - 1) , $$
$$ \frac{\partial\mathcal{A}_0}{\partial x_{j + 1}} = y_j - y_{j + 1} - \partial_xV_j(x_{j + 1}, y_j) \quad (0 \le j \le N - 2) , \qquad \frac{\partial\mathcal{A}_0}{\partial x_N} = y_{N - 1} - \partial_xV_{N - 1}(x_N, y_{N - 1}) . $$
At a critical point let $x_0 = x_1 - \partial_yV_0(x_1, 0)$ and $z_0 = (x_0, 0)$. Then the equations say that $z_{j + 1} = \Phi_j(z_j)$ for $j < N - 1$, and that $\Phi_{N - 1}(z_{N - 1}) = (x_N, 0)$. So $z_N = (x_N, 0)$ is a point of $O$ over $\varphi(O)$. Conversely a point $(x_N, 0)$ over $\varphi(O) \cap O$ determines $z_0 = \tilde\varphi_1^{-1}(z_N)$ and the whole path. A common shift of all $x_j$ by a vector of $\mathbb{Z}^n$ does not change $\mathcal{A}_0$. So the critical points modulo these shifts correspond one to one to the points of $\varphi(O) \cap O$.

*The form at infinity.* Use $x_N \in T^n$ and $\zeta_j = x_{j + 1} - x_j$, $y_j$ for $1 \le j \le N - 1$ as coordinates. Then $\mathcal{A}_0$ is a function on $T^n \times \mathbb{R}^{2n(N - 1)}$. It is $\sum_j\langle y_j, \zeta_j \rangle$ plus a bounded function with bounded derivatives. The quadratic form has no kernel and the index $n(N - 1)$. For $N = 1$ the function is $-V_0(x_1, 0)$ on $T^n$. By @thm:genf-cuplength with $m = n$ there are at least $n + 1$ critical points.

*Transversal points.* The proof of @lem:genf-hessian applies to each step. So the kernel of the Hessian of $\mathcal{A}_0$ consists of the lists with $\delta z_{j + 1} = d\Phi_j\,\delta z_j$, $\delta y_0 = 0$ and $\delta y_N = 0$. Such a list is determined by $\delta z_N$, and $\delta z_N$ runs through $T(\varphi(O)) \cap T(O)$ at the common point. Both spaces have the dimension $n$ in a space of dimension $2n$. So the critical point is nondegenerate exactly if the common point is transversal. By part 2 of @prop:genf-morse-inequality there are at least $2^n$ points.
:::

@fig:genf-zero-section shows the case $n = 1$, a circle in the cylinder. Here the reason is the area. The image $\varphi(O)$ has as much area above $O$ as below (@exr:lagr-cylinder-circle). So it meets $O$ in at least two points.

::: figure fig:genf-zero-section {fig=g16-genf-zero-section width=0.95}
Images of the zero section $O$ of $T^*S^1$, the horizontal line, under a Hamiltonian flow. The left side of each picture is glued to the right side. (a) After a short time the image is the graph of a function with the integral zero. (b) After a longer time it is not a graph. The dots are the common points with $O$.
:::

## Other cotangent bundles

::: theorem thm:genf-cotangent (Images of the zero section in $T^*Q$) {lean="none: Mathlib has no flows of time-dependent fields on manifolds"}
Let $Q$ be a closed connected manifold and $\varphi \in \operatorname{Ham}(T^*Q)$. Then $\varphi(Q)$ meets the zero section $Q$ in at least $\operatorname{cl}(Q; \mathbb{F}_2) + 1$ points.
:::

We state this theorem and do not prove it. Hofer proved it with paths in infinite dimension [@hofer1985]. Laudenbach and Sikorav found a proof with broken paths in finite dimension [@laudenbachsikorav1985]. For $Q = T^n$ it is the first part of @thm:genf-zero-section, which is due to Chaperon [@chaperon1984].

This gives a second reason why $\varphi(Q)$ meets $Q$, and it is stronger than the first one. Chapter 4 looked at two kinds of motions. The flow of a function $S$ on $Q$ moves $Q$ to the graph of $dS$, and this graph meets $Q$ at the critical points of $S$. The self-intersection number (@thm:lagr-self-intersection) shows that $Q$ meets each small push-off if $\chi(Q) \ne 0$. For the torus $\chi(T^n) = 0$, and this number gives nothing. In fact the graph of $dx_1$ does not meet $O$, and we reach it by the symplectic isotopy $(x, y) \mapsto (x, y + te_1)$. So for the torus the Hamiltonian condition is necessary (@exr:genf-closed-form).

::: check chk:genf-zero-section
1. Write $\mathcal{A}_0$ for $n = 1$, $N = 2$ and $V_0 = V_1 = V$. Which variables does it have?
2. Show that $(x, y) \mapsto (x, y + 1)$ on $T^*S^1$ is not in $\operatorname{Ham}(T^*S^1)$.
3. Let $\varphi$ be the flow of a function $S(x)$ on $T^n$, cut off for large $|y|$, at the time $1$. Which points are in $\varphi(O) \cap O$?
:::
