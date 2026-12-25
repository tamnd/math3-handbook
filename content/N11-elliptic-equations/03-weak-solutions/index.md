---
title: Weak solutions and the Lax-Milgram theorem
---

The wall of a house is made of brick and foam. Inside it is warm, outside it is cold. The equation of heat conduction has the conductivity $A(x)$ in it, and $A$ jumps where the brick ends. There the temperature has a corner, so the equation cannot hold in the classical sense. But the wall has a temperature, and we want to compute it.

The way out is to ask less of a solution: it has one weak derivative, and the equation holds after integration against every test function. This chapter shows that for such solutions existence is easy. One theorem of N7 on Hilbert spaces, the Lax-Milgram theorem, gives it for all bounded measurable coefficients at once.

::: figure fig:ewk-opening {fig=n11-ewk-opening width=0.95}
A wall of two layers with the conductivities $1$ and $4$. (a) The temperature. It is continuous, and its slope jumps at the joint. (b) The conductivity $A$, the size $|u'|$ of the slope, and their product $q$, which is the same in both layers.
:::

What we lose is smoothness: a weak solution is known only as an element of $H^1$. Chapters 4, 6, 7 and 9 win the smoothness back, step by step, under weaker and weaker conditions on the coefficients.

## Goals

After this chapter you can:

- write an elliptic equation in weak form, and read off the condition at a surface where the coefficients jump;
- say which data are allowed on the right side, and write them as $f_0 - \operatorname{div} F$;
- prove existence and uniqueness, with an estimate, by the Lax-Milgram theorem;
- use the Fredholm alternative when the bilinear form is not coercive;
- put the conditions of Dirichlet, Neumann and Robin into the space or into the form;
- say what happens to the solutions when the coefficients converge or oscillate;
- compute a weak solution with finite elements, and predict the error.

## Prerequisites

From Chapter 1: the spaces $H^1(U)$ and $H_0^1(U)$ (@def:esb-sobolev-space), traces (@thm:esb-trace) and integration by parts (@cor:esb-green). From Chapter 2: compactness (@thm:esm-rellich-kondrachov) and the Poincaré-Wirtinger inequality (@thm:esm-poincare-wirtinger). From N7: the Lax-Milgram theorem (@thm:hilb-lax-milgram), Galerkin's method (@prop:hilb-galerkin) and the Fredholm alternative (@thm:fred-alternative). From N9: Poincaré's inequality for zero boundary values (@prop:psv-poincare).

$U$ is a nonempty open subset of $\mathbb{R}^n$, $n \ge 1$. We write $D(u, v) = \int_U \nabla u \cdot \nabla v \, dx$ as in N9, and $\lVert \cdot \rVert$ without an index is the norm of $L^2(U)$. For bounded $U$ let $d$ be the distance of two parallel planes that enclose $U$. Then $\lVert u \rVert \le \frac d\pi \lVert \nabla u \rVert$ for all $u \in H_0^1(U)$ by @prop:psv-poincare, and so
$$ \lVert u \rVert_{H^1(U)}^2 \le \Big( 1 + \frac{d^2}{\pi^2} \Big) \lVert \nabla u \rVert^2 \qquad \text{for } u \in H_0^1(U) . $$ {#eq:ewk-poincare}
