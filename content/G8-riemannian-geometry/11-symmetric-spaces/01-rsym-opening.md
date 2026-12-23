---
title: Turning a space inside out at a point
---

In $\mathbb{R}^n$ the map $s_p(x) = 2p - x$ is an isometry that keeps $p$ and has the derivative $-1$ there. The other model spaces have such maps too:
$$ s_p(x) = 2 \langle x, p \rangle p - x \ \text{ on } S^n , \qquad s_p(x) = -2 \langle x, p \rangle_L \, p - x \ \text{ on } \mathbb{H}^n . $$ {#eq:rsym-models}
Here $\mathbb{H}^n$ is the hyperboloid $\langle x, x \rangle_L = -1$. Both maps are linear and keep the form, the point $p$, and the model. On the vectors orthogonal to $p$ they are $-1$. In the disc of @fig:rsym-opening (c) the symmetry at the centre is $z \mapsto -z$.

The next space is less familiar, and it leads through the whole chapter.

::: example ex:rsym-inverse (Positive definite matrices)
Let $\mathcal{P}_n$ be the set of the positive definite symmetric $n \times n$ matrices. It is open in the vector space $\operatorname{Sym}(n)$ of the symmetric matrices. So a tangent vector at $A \in \mathcal{P}_n$ is a matrix $V \in \operatorname{Sym}(n)$. Measure it by
$$ |V|_A^2 = \operatorname{tr} \big( (A^{-1} V)^2 \big) = \operatorname{tr} \big( (A^{-1/2} V A^{-1/2})^2 \big) , $$
which is positive for $V \ne 0$. For $n = 1$ this is the metric $\frac{dx^2}{x^2}$ of $(0, \infty)$, and the distance from $x$ to $y$ is $|\log \frac{y}{x}|$.

The map $S(A) = A^{-1}$ takes $\mathcal{P}_n$ to itself. It has one fixed point: $A^2 = 1$ and $A > 0$ give $A = 1$. Its derivative at $A$ is $dS_A(V) = -A^{-1} V A^{-1}$, and
$$ |dS_A(V)|_{A^{-1}}^2 = \operatorname{tr} \big( (A \cdot A^{-1} V A^{-1})^2 \big) = \operatorname{tr} \big( (V A^{-1})^2 \big) = |V|_A^2 . $$
So $S$ is an isometry, and at the point $1$ its derivative is $V \mapsto -V$. Matrix inversion turns this space round at $1$, as $x \mapsto \frac{1}{x}$ does on $(0, \infty)$.
:::

How strong is the condition? Let a surface have an isometry with derivative $-1$ at each of its points. If $m$ is the middle of a shortest geodesic from $x$ to $y$, the isometry at $m$ exchanges $x$ and $y$. So the Gauss curvature is the same at $x$ and $y$. A surface of this kind has constant curvature.

In higher dimensions the same argument shows that all points are alike, but not all planes. The space $\mathcal{P}_n$ has $K = 0$ for some planes and $K < 0$ for others. The curvature is still easy to find. The numbers at one point fix it everywhere, and there it is a bracket of matrices.

The chapter answers three questions. Which local property of the metric belongs to the symmetry (Section 11.3)? Which data of algebra describe all such spaces (Sections 11.4 to 11.6)? What does this give for computing with matrices (Sections 11.7 to 11.9)?

::: check chk:rsym-opening
1. Verify that $s_p$ of @eq:rsym-models on $S^n$ keeps the inner product. What are its fixed points?
2. On a round cylinder in $\mathbb{R}^3$, is there an isometry with derivative $-1$ at each point?
3. Find an isometry of $\mathcal{P}_n$ with the fixed point $4 \cdot 1$ and derivative $-1$ there.
:::
