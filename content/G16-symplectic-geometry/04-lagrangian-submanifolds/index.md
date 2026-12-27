---
title: Lagrangian submanifolds and Weinstein's neighborhood theorem
---

Two pendulums swing side by side, and nothing couples them. A state of the pair has two angles and two momenta, so the space of the states has the dimension $4$. Each pendulum keeps its energy. So the state stays on a surface, and for small swings this surface is a torus. The symplectic form is zero on each tangent plane of this torus. The same happens for a curve in the plane, for the graph of a gradient, and for the graph of a map that keeps the area. @fig:lagr-four shows the four objects. Suppose that we know such a surface only as a manifold, for example "a torus". What does the symplectic space look like near it?

::: figure fig:lagr-four {fig=g16-lagr-four width=0.95}
Four Lagrangian submanifolds. (a) A closed curve in the plane with a tangent line. (b) Two pendulums, drawn as two phase planes. The product of the two dark curves is a torus. A tangent vector of the torus is a pair of arrows, each of them tangent to its curve. (c) The graph of $p = S'(q)$ for the function $S(q) = \frac{q^3}{3} - q$. (d) A map $\varphi$ that keeps the area. It takes the parallelogram of $v$ and $w$ to a parallelogram with the same area.
:::

The answer is Weinstein's theorem. The neighborhood depends only on the surface itself. Near each torus of this kind, in each symplectic manifold of dimension $4$, the form is the same. This chapter proves the theorem and uses it.

@sec:lagr-opening computes the four cases, and @sec:lagr-definition gives the definition and more examples. @sec:lagr-cotangent treats the cotangent bundle, which is the model. @sec:lagr-weinstein proves the theorem. The other sections are applications. In @sec:lagr-near-identity a map near the identity becomes a closed $1$-form, and its fixed points become the zeros of the form. @sec:lagr-self-intersection counts how often a Lagrangian submanifold meets a copy of itself, and this excludes all orientable closed surfaces in $\mathbb{R}^4$ except the torus. @sec:lagr-exact and @sec:lagr-area-class measure the size of a Lagrangian submanifold with areas of discs. There we also see that a great circle on the sphere cannot be moved off itself by a map that keeps the area.

## Goals

After this chapter you can:

- decide whether a submanifold is Lagrangian, with tangent vectors, with functions or with an involution;
- find Lagrangian submanifolds of a cotangent bundle from closed forms and from submanifolds of the base;
- state and prove Weinstein's theorem, and say which part of the proof is Moser's method;
- turn a symplectomorphism near the identity into a closed $1$-form, and find its fixed points as critical points;
- compute the self-intersection number of a Lagrangian submanifold from its Euler characteristic;
- compute the area class and the Maslov class of a torus, and use them to tell two tori apart.

## Prerequisites

From @sec:slin-subspaces we use the [[symplectic-complement|symplectic complement]] and the [[lagrangian-subspace|Lagrangian subspaces]], and from @sec:slin-lagrangian-grassmannian the Maslov index of a loop of them (@thm:slin-maslov). From @sec:darb-tubular we use tubular neighborhoods (@thm:darb-tubular) and the theorem on two forms that agree along a submanifold (@thm:darb-neighborhood). From Chapter 3 we use Hamiltonian flows and their products (@prop:hflw-group-rules). From G4 we use the [[tautological-one-form|tautological one-form]] of a cotangent bundle (@def:dfm-tautological-form), Cartan's formula (@thm:dfm-cartan) and the theorem of Stokes (@thm:stk-stokes).

The signs do not change. We write $\lambda = \sum_i p_i\,dq_i$ and $\omega_0 = -d\lambda = \sum_i dq_i \wedge dp_i$ on $\mathbb{R}^{2n}$. On a cotangent bundle $T^*Q$ the letter $\lambda$ is the tautological one-form, and the symplectic form is always $-d\lambda$. The matrix $J_0$ is the multiplication by $i$ on $z = q + ip$. The field of $H$ is given by $\omega(X_H, \cdot) = dH$. Submanifolds are embedded and without boundary, if we do not say more.
