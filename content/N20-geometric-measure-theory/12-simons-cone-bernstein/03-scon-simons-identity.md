---
title: The identity of Simons
---

The stability inequality holds for every test function. The best choice uses the curvature of $M$ itself, and for this we need an equation for $\lvert A \rvert$. Simons found it in 1968 [@simons1968]. In this section $M$ is a *minimal* hypersurface of $\mathbb{R}^n$ with unit normal field $\nu$.

## Derivatives in the coordinates of space

A computation in the coordinates of $\mathbb{R}^n$ avoids moving frames. For a function $f$ on $M$ let

$$ \delta_i f = e_i \cdot \nabla f , \qquad i = 1, \dots, n , $$

the $i$-th component of its gradient along $M$. A repeated index means a sum from $1$ to $n$. Then $\nu_i \delta_i f = 0$ and $\Delta f = \delta_i \delta_i f$. Let

$$ A_{ij} = \delta_i \nu_j . $$

If $P$ is the orthogonal projection onto the tangent space, then $A_{ij} = D_{Pe_i} \nu \cdot e_j = A(Pe_i, Pe_j)$. So the matrix $(A_{ij})$ is symmetric, it is the second fundamental form in the tangent directions, and it kills the normal: $A_{ij} \nu_j = 0$. Also $A_{ii} = H = 0$ and $A_{ij} A_{ij} = \lvert A \rvert^2$.

::: lemma lem:scon-commutator (Exchange of two derivatives) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
For $f \in C^2(M)$ and all $i$, $j$,

$$ \delta_i \delta_j f - \delta_j \delta_i f = (\nu_i A_{jl} - \nu_j A_{il}) \, \delta_l f . $$ {#eq:scon-commutator}

Moreover $\Delta \nu_j = - \lvert A \rvert^2 \nu_j$, and

$$ \delta_l A_{ij} - \delta_i A_{lj} = \nu_l (A^2)_{ij} - \nu_i (A^2)_{lj} . $$ {#eq:scon-codazzi}
:::

::: proof
Extend $f$ and $\nu$ to a neighborhood of a piece of $M$ so that they are constant on the normal lines. Then $\delta_j f = \partial_j f$ on $M$, and $\nu_l \partial_l f = 0$ in the whole neighborhood. We differentiate the last equation and get $\nu_l \partial_j \partial_l f = - \partial_j \nu_l \, \partial_l f = - A_{jl} \delta_l f$ on $M$. The function $\partial_j f$ need not be constant on the normal lines, so

$$ \delta_i \delta_j f = \partial_i \partial_j f - \nu_i \nu_l \partial_l \partial_j f = \partial_i \partial_j f + \nu_i A_{jl} \delta_l f . $$

The first term is symmetric in $i$ and $j$, and this gives @eq:scon-commutator.

With $f = \nu_i$ and $\delta_i \nu_j = \delta_j \nu_i$ we get

$$ \Delta \nu_j = \delta_i \delta_i \nu_j = \delta_i \delta_j \nu_i = \delta_j \delta_i \nu_i + \nu_i A_{jl} A_{li} - \nu_j A_{il} A_{li} . $$

Here $\delta_i \nu_i = H = 0$ and $\nu_i A_{li} = 0$, so the right side is $- \lvert A \rvert^2 \nu_j$. For the last claim take $f = \nu_j$ in @eq:scon-commutator, with the indices $l$ and $i$.
:::

At a point choose the axes such that $\nu = e_n$. For tangential indices $a, b, c < n$ the right side of @eq:scon-codazzi is $0$. So $\delta_c A_{ab}$ does not change if we permute $a$, $b$ and $c$. This is the equation of Codazzi. We define

$$ \lvert \nabla A \rvert^2 = \sum_{a, b, c < n} (\delta_c A_{ab})^2 \qquad \text{in such axes.} $$

It is the square of the length of the derivative of $A$ along $M$.

The equation $\Delta \nu_j = - \lvert A \rvert^2 \nu_j$ has a meaning of its own. For a fixed vector $e$ the function $w = \nu \cdot e$ is the normal speed of the translation in the direction $e$, and

$$ \Delta w + \lvert A \rvert^2 w = 0 . $$ {#eq:scon-translation}

Section 12.7 uses this equation.

## The identity

::: theorem thm:scon-simons-identity (Simons) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
On a minimal hypersurface of $\mathbb{R}^n$

$$ \frac12 \Delta \lvert A \rvert^2 = \lvert \nabla A \rvert^2 - \lvert A \rvert^4 . $$ {#eq:scon-simons}
:::

The proof computes $A_{ij} \Delta A_{ij}$ and moves the derivatives with @lem:scon-commutator. We write $\operatorname{tr} A^4 = (A^2)_{ij} (A^2)_{ij}$.

::: proof
*Step 1.* We show $A_{ij} \, \Delta A_{ij} = - \lvert A \rvert^4 - 2 \operatorname{tr} A^4$. By @eq:scon-codazzi

$$ A_{ij} \Delta A_{ij} = A_{ij} \, \delta_l \delta_l A_{ij} = A_{ij} \, \delta_l \bigl( \delta_i A_{lj} + \nu_l (A^2)_{ij} - \nu_i (A^2)_{lj} \bigr) . $$ {#eq:scon-three-terms}

The second term is $0$, since $\delta_l \nu_l = H = 0$ and $\nu_l \delta_l = 0$. In the third term $A_{ij} \nu_i = 0$, so only the derivative of $\nu_i$ is left. It gives $-A_{ij} A_{li} (A^2)_{lj} = - \operatorname{tr} A^4$. For the first term @eq:scon-commutator with $f = A_{lj}$ gives

$$ A_{ij} \, \delta_l \delta_i A_{lj} = A_{ij} \, \delta_i \delta_l A_{lj} + A_{ij} (\nu_l A_{im} - \nu_i A_{lm}) \, \delta_m A_{lj} . $$

Here $\delta_l A_{lj} = \delta_l \delta_l \nu_j = - \lvert A \rvert^2 \nu_j$, so the first part is $- A_{ij} \lvert A \rvert^2 A_{ij} = - \lvert A \rvert^4$, because $A_{ij} \nu_j = 0$. In the second part the term with $\nu_i$ is $0$. The derivative of $\nu_l A_{lj} = 0$ gives $\nu_l \, \delta_m A_{lj} = - A_{ml} A_{lj}$. So the second part is $- A_{ij} A_{im} A_{ml} A_{lj} = - \operatorname{tr} A^4$.

*Step 2.* We show $(\delta_l A_{ij}) (\delta_l A_{ij}) = \lvert \nabla A \rvert^2 + 2 \operatorname{tr} A^4$. At a point take axes with $\nu = e_n$. Then $\delta_n = 0$. The derivative of $A_{ij} \nu_j = 0$ gives $\delta_c A_{an} = - A_{cj} A_{aj} = - (A^2)_{ac}$ for $a, c < n$. The derivative of $A_{ij} \nu_i \nu_j = 0$ gives $\delta_c A_{nn} = 0$. So the entries with one index $n$ contribute $2 \sum_{a, c} (A^2)_{ac}^2 = 2 \operatorname{tr} A^4$.

*Step 3.* Now $\frac12 \Delta \lvert A \rvert^2 = (\delta_l A_{ij}) (\delta_l A_{ij}) + A_{ij} \Delta A_{ij}$, and the two terms with $\operatorname{tr} A^4$ cancel.
:::

This is **Simons' identity**. For a surface in $\mathbb{R}^3$ it can be tested on the catenoid (@exr:scon-catenoid-identity).

Without the term $\lvert A \rvert^4$ the function $\lvert A \rvert^2$ would be subharmonic. The term works against this, and the size of $\lvert \nabla A \rvert$ decides. On a cone we know a part of $\nabla A$.

::: lemma lem:scon-cone-gradient (The gradient on a cone) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Let $M \subset \mathbb{R}^n \setminus \{0\}$ be a minimal hypersurface with $\lambda M = M$ for all $\lambda > 0$, and let $r = \lvert x \rvert$. Then on $M$

$$ \lvert A \rvert^2 \, \lvert \nabla A \rvert^2 \ge \frac14 \bigl\lvert \nabla \lvert A \rvert^2 \bigr\rvert^2 + \frac{2}{r^2} \lvert A \rvert^4 . $$ {#eq:scon-cone-gradient}

Where $A \ne 0$ this says $\lvert \nabla A \rvert^2 \ge \bigl\lvert \nabla \lvert A \rvert \bigr\rvert^2 + \frac{2}{r^2} \lvert A \rvert^2$.
:::

::: proof
The normal field is constant on each ray. So $A(\lambda x) = \lambda^{-1} A(x)$, and the derivative of $A$ in the radial direction is $- \frac1r A$. At a point $x \in M$ choose the axes such that $\nu = e_n$ and $e_1 = x / r$. This is a tangent direction, and $A_{1b} = 0$ for all $b$, since $\nu$ does not change along the ray.

We sort the entries $\delta_c A_{ab}$ with $a, b, c < n$ by the number of indices $1$. By the equation of Codazzi an entry with an index $1$ is equal to a radial derivative $\delta_1 A_{bc} = - \frac1r A_{bc}$. If two indices are $1$, this is $0$. There are three positions for one index $1$, so

$$ \lvert \nabla A \rvert^2 = T + \frac{3}{r^2} \lvert A \rvert^2 , \qquad T = \sum_{a, b, c = 2}^{n-1} (\delta_c A_{ab})^2 . $$

Now $\frac12 \delta_c \lvert A \rvert^2 = \sum_{a,b} A_{ab} \, \delta_c A_{ab}$, where only $a, b \ge 2$ contribute. For $c = 1$ this is $- \frac1r \lvert A \rvert^2$. For $c \ge 2$ the inequality of Cauchy and Schwarz bounds the sum of the squares over $c$ by $\lvert A \rvert^2 \, T$. So

$$ \frac14 \bigl\lvert \nabla \lvert A \rvert^2 \bigr\rvert^2 \le \frac{1}{r^2} \lvert A \rvert^4 + \lvert A \rvert^2 \, T = \lvert A \rvert^2 \Bigl( \lvert \nabla A \rvert^2 - \frac{2}{r^2} \lvert A \rvert^2 \Bigr) . $$

Where $A \ne 0$ we have $\nabla \lvert A \rvert^2 = 2 \lvert A \rvert \, \nabla \lvert A \rvert$, and we divide by $\lvert A \rvert^2$.
:::

The number $2$ on the right is $3 - 1$. The radial direction appears three times in $\nabla A$ and once in $\nabla \lvert A \rvert$. The gain comes from the symmetry in the equation of Codazzi.

::: example ex:scon-identity-cone (The identity on the cone over $S^k \times S^k$)
Here $\lvert A \rvert^2 = \frac{c}{r^2}$ with $c = 2k$, and $M$ has the dimension $m = 2k + 1$. The Laplace operator of a cone acts on a function of $r$ as $f'' + \frac{m-1}{r} f'$. So $\frac12 \Delta \lvert A \rvert^2 = \frac{c}{2} \, (6 - 2(m-1)) \, r^{-4} = c \, (4 - m) \, r^{-4}$. The identity gives $\lvert \nabla A \rvert^2 = \bigl( c (4 - m) + c^2 \bigr) r^{-4} = 3 c \, r^{-4}$, since $4 - m + c = 3$. In the lemma this is the case $T = 0$, with equality.
:::

::: check chk:scon-simons-identity
1. Show that @eq:scon-translation holds on the unit sphere, although $H \ne 0$ there. Which term does the proof give for a general $H$?
2. Why is $\delta_1 A_{1b} = 0$ on a cone?
3. A minimal hypersurface has constant $\lvert A \rvert$. What does @eq:scon-simons give for $\lvert \nabla A \rvert^2$?
:::
