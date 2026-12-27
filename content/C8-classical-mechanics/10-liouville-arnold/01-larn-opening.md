---
title: Integrals in involution
---

One integral takes away one dimension: the motion stays on a level set. For one degree of freedom this is enough, because the level sets of $H$ are curves. For $n$ degrees of freedom the phase space has the dimension $2n$. It may seem that we need $2n - 1$ integrals to find the orbits. In fact $n$ of them are enough, if their Poisson brackets vanish.

## Two definitions

In this chapter $(N, \omega)$ is a symplectic manifold of dimension $2n$, for example $T^*Q$, and all functions are smooth.

::: definition def:larn-involution (Involution) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
Smooth functions $F_1, \dots, F_n$ on $N$ are **integrals in involution** of the Hamiltonian function $H$ if
$$ \{F_i, H\} = 0 \quad\text{and}\quad \{F_i, F_j\} = 0 \qquad \text{for all } i, j . $$ {#eq:larn-involution}
:::

The first condition says that each $F_i$ is a [[first-integral|first integral]] (@prop:cano-first-integral). The second one says that each $F_i$ is constant along the flow of each $F_j$. One may take $F_1 = H$, and then the first condition is part of the second.

::: definition def:larn-integrable (Integrable system) {lean="none: math3-lean has this definition for a phase space that is an open set of a vector space, not yet for every symplectic manifold"}
The system $(N, \omega, H)$ is a **Liouville integrable system** if $H$ has $n$ integrals in involution $F_1, \dots, F_n$, with $2n = \dim N$, such that the set of the points where $dF_1, \dots, dF_n$ are linearly dependent has measure zero.
:::

Measure zero means measure zero in each chart, and this does not depend on the charts (@prop:pou-measure-zero-invariant). We call a point regular if $dF_1, \dots, dF_n$ are independent there. The regular points form an open set, and by the definition this set is dense. At a regular point $n$ is the largest possible number of independent functions in involution, as we will see in @prop:larn-lagrangian. So the definition asks for as many as possible.

::: pitfall pit:larn-integrable (What the definition does not ask)
- It does not ask that the integrals are independent everywhere. At an equilibrium of the pendulum $dH = 0$, and the pendulum is integrable.
- Independent functions are not enough. The coordinates $q^1$ and $p_1$ are independent, but $\{q^1, p_1\} = 1$.
- Near a point with $dH \ne 0$ there are always canonical coordinates with $p_1 = H$, and $p_1, \dots, p_n$ are in involution [@arnold1989, §43]. The definition asks for functions on all of $N$. That is a property of the whole system.
:::

## Examples

::: example ex:larn-one-degree (One degree of freedom)
Let $n = 1$ and $F_1 = H$. The system is integrable if and only if the critical points of $H$ have measure zero. For $H = \frac12p^2 - \cos q$ the critical points are $(\pi m, 0)$ with $m \in \mathbb{Z}$, so the pendulum is integrable.
:::

::: example ex:larn-free (The free particle)
On $T^*\mathbb{R}^n$ let $H = \lvert p \rvert^2/(2m)$ and $F_i = p_i$. All brackets vanish, and $dp_1, \dots, dp_n$ are independent everywhere. The level sets $p = \text{const}$ are copies of $\mathbb{R}^n$. They are not compact, and no motion except rest comes back.
:::

::: example ex:larn-oscillators (Oscillators)
On $\mathbb{R}^{2n}$ let
$$ H = \sum_{i = 1}^nF_i , \qquad F_i = \tfrac12\bigl( p_i^2 + \nu_i^2(q^i)^2 \bigr) , \qquad \nu_i > 0 . $$ {#eq:larn-oscillators}
Each $F_i$ depends only on its own pair $(q^i, p_i)$, so all brackets vanish. The differentials are dependent exactly where some pair $(q^i, p_i)$ is $(0, 0)$. This is a finite union of linear subspaces of dimension $2n - 2$, which has measure zero. In normal coordinates (@thm:sosc-normal-modes) every system of small oscillations about a nondegenerate minimum has this form after linearization.
:::

::: example ex:larn-central (The central field)
A point of mass $m$ in the plane with the potential energy $U(r)$, $r > 0$, has the integrals $H$ and $M = q^1p_2 - q^2p_1$. In polar coordinates
$$ H = \frac1{2m}\Bigl( p_r^2 + \frac{p_\theta^2}{r^2} \Bigr) + U(r) , \qquad M = p_\theta . $$ {#eq:larn-central}
Since $\theta$ does not occur in $H$, $\{M, H\} = 0$. As $dM = dp_\theta$, the differentials are dependent exactly where $\partial H/\partial p_r = 0$ and $\partial H/\partial r = 0$, that is, $p_r = 0$ and $U_{\mathrm{eff}}'(r) = 0$ for the value $M$. These are the states of the circular orbits, together with the states at rest where $U' = 0$. The set $p_r = 0$ has measure zero, so the system is integrable. In space, $H$, $\lvert\mathbf{M}\rvert^2$ and $M_3$ are in involution by @prop:cano-angular-brackets.
:::

::: example ex:larn-top (The symmetric top)
The heavy symmetric top of @def:rigb-heavy-top has the configuration space $SO(3)$, so $n = 3$. Its integrals are $H$, the component $M_3$ of the angular momentum along the axis of the body, and the component $M_z$ along the vertical (@prop:rigb-top-integrals). They are in involution, and they are independent outside a set of measure zero. You prove this in @exr:larn-top. They are dependent on the steady precessions, and also at the sleeping top of @prop:rigb-sleeping-top. The free rigid body is integrable too (@prop:rigb-integrals). If its principal moments (@def:rigb-principal-moments) are not all equal, take $H$, $\lvert\mathbf{M}\rvert^2$ and $M_z$. If they are all equal, take $H$, $M_3$ and $M_z$.
:::

What about the double pendulum? For $n = 2$ we need one more integral besides $H$. At low energies its motion is close to that of two oscillators. At higher energies the runs of @fig:lagm-chaos show motions that separate exponentially fast, and we will see that no motion on the tori of this chapter does so. This is numerical evidence, not a proof. For parameters near a limit case that is integrable, Dullin proves with Melnikov's method that the double pendulum is chaotic [@dullin1994]. We do not use this result.

::: check chk:larn-opening
1. Let $n = 2$ and $H = \frac12(p_1^2 + p_2^2) + U(q^1)$. Find two integrals in involution. When are they independent outside a set of measure zero?
2. Are $q^1 + p_2$ and $q^2 + p_1$ in involution on $\mathbb{R}^4$?
3. In @ex:larn-oscillators, use $H, F_2, \dots, F_n$ instead of $F_1, \dots, F_n$. Where are they dependent?
:::
