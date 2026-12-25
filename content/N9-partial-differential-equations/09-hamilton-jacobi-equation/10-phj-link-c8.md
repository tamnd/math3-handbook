---
title: "Link: The principal function of mechanics"
---

## The principal function of mechanics {#sec:phj-c8-link link=C8}

This optional section links the chapter to C8 Classical Mechanics. The rest of the book does not depend on it.

A mechanical system with the positions $x \in \mathbb{R}^n$ has a Lagrangian $L(q, x)$, a function of the velocity $q$ and the position. The action of a path $\xi(\tau)$, $0 \le \tau \le t$, is $\int_0^t L(\xi', \xi) \, d\tau$. When the motions are described by a Hamiltonian $H(p, x)$, they solve @eq:phj-hamilton, and the action along a motion grows at the rate $p \cdot D_pH - H = L$. So the characteristics of $u_t + H(\nabla u, x) = 0$ are the motions of the system. The value $u$ at the end is $g$ at the start plus this action. Hamilton's principal function is the action of the motion from $y$ to $x$ in the time $t$, as a function of $x$, $y$ and $t$. For $H = H(p)$ it is $tL\big( \frac{x - y}{t} \big)$.

In this case straight paths are the best ones. For a $C^1$ path $\xi$ from $y$ to $x$, Jensen's inequality for the convex $L$ gives
$$ \frac1t \int_0^t L(\xi'(\tau)) \, d\tau \ge L\Big( \frac1t \int_0^t \xi'(\tau) \, d\tau \Big) = L\Big( \frac{x - y}{t} \Big) . $$
Therefore the Hopf-Lax formula is the minimum of $g(\xi(0)) + \int_0^t L(\xi') \, d\tau$ over all $C^1$ paths that end at $x$.

Mechanics uses the equation in the other direction. One looks for a family of solutions $S(x, t; a)$ with $n$ parameters, called a complete integral. For $H = H(p)$ the planes $S = a \cdot x - tH(a)$ are such a family. By Jacobi's theorem the equations $\frac{\partial S}{\partial a_k} = b_k$ then give all motions. Here they read $x - tDH(a) = b$, the straight lines @eq:phj-lines. For $b = 0$ this is the condition @eq:phj-envelope for an envelope. C8 proves the theorem.
