---
title: Everything is a Lagrangian submanifold
---

@fig:lagr-four shows four objects from four parts of mathematics. We compute the symplectic form on their tangent spaces. Each time it is zero, and each time for another reason.

**A curve in the plane.** The tangent space of a curve is a line. Two vectors on a line are multiples of one vector $v$, and $\omega_0(v, v) = 0$. So the form is zero on each curve, for no reason but the dimension.

**The torus of two pendulums.** Let $H_j = \frac12p_j^2 - \cos q_j$ be the energy of the pendulum $j$, and let $L$ be the set where $H_1 = c_1$ and $H_2 = c_2$ with $-1 < c_j < 1$. Here $q_j$ is an angle, so we count it modulo $2\pi$. Then each of the two conditions gives one closed curve, and $L$ is a torus. A tangent vector of $L$ is a pair $u = (u_1, u_2)$ in which $u_j$ is tangent to the curve $j$. For two such vectors
$$ \omega_0(u, w) = \omega_0(u_1, w_1) + \omega_0(u_2, w_2) = 0 , $$
since $u_j$ and $w_j$ lie on one line. Here each summand is zero.

**The graph of a gradient.** Let $S$ be a function on $\mathbb{R}^n$, and take the momentum $p = \nabla S(q)$ at each place $q$. The tangent vectors of the graph are $(u, Au)$, where $A$ is the matrix of the second derivatives of $S$ at $q$. So
$$ \omega_0\bigl( (u, Au), (w, Aw) \bigr) = u \cdot Aw - Au \cdot w = 0 , $$ {#eq:lagr-opening-graph}
because $A$ is symmetric. For $n \ge 2$ the summands with the index $i$ need not be zero. Only their sum is.

**The graph of a map that keeps the area.** Let $\varphi \colon \mathbb{R}^2 \to \mathbb{R}^2$ be a map with $\varphi^*\omega_0 = \omega_0$. Its graph is the surface of the points $(x, \varphi(x))$ in $\mathbb{R}^2 \times \mathbb{R}^2$. On the product we take the form $\omega_0$ on the first factor minus $\omega_0$ on the second. For two tangent vectors $(v, d\varphi v)$ and $(w, d\varphi w)$ of the graph the value is
$$ \omega_0(v, w) - \omega_0(d\varphi v, d\varphi w) = 0 . $$
The first area cancels the second, and this is what "keeps the area" means.

In the four cases the object has half of the dimension of the space, and the form is zero on it. Such an object is a Lagrangian submanifold. Weinstein made a slogan from this: everything is a Lagrangian submanifold [@cannasdasilva2001, Part II]. The slogan is a program, not a theorem. If a problem is about a function, a closed form or a map, we look for the Lagrangian submanifold behind it, and we ask what the geometry of submanifolds says.

Not each surface in $\mathbb{R}^4$ is Lagrangian. On the plane of $(q_1, p_1)$ the form is $dq_1 \wedge dp_1$, which is an area. The graph of $p = (q_2, 0)$ is also not Lagrangian. Its tangent vectors are $(u, Au)$ with a matrix $A$ that is not symmetric, and the field $(q_2, 0)$ is not a gradient.

What do we gain? Take the last case. A fixed point of $\varphi$ is a point where the graph meets the diagonal of $\mathbb{R}^2 \times \mathbb{R}^2$. The diagonal is the graph of the identity, so it is Lagrangian too. The question how many fixed points a map must have becomes a question on two Lagrangian submanifolds: how often must they meet? If we understand the space near one of them, we can answer the question for each map that is near the identity. This is the way of @sec:lagr-near-identity.

::: check chk:lagr-opening
1. Is the surface $q_2 = q_1$, $p_2 = -p_1$ in $\mathbb{R}^4$ a surface on which $\omega_0$ is zero? What about $q_2 = q_1$, $p_2 = p_1$?
2. The graph of $p = (aq_1 + bq_2, cq_1 + dq_2)$ is a plane in $\mathbb{R}^4$. For which $a, b, c, d$ is $\omega_0$ zero on it, and which function $S$ belongs to it?
3. In the case of the two pendulums let $c_1 = 1$. Why is the set $L$ then not a surface at each of its points?
:::
