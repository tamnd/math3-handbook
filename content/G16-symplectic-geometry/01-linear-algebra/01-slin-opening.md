---
title: Shadows of a ball
---

Hamilton's equations move the points of phase space. C8 showed that this flow keeps the form $\omega_0 = \sum_i dq_i \wedge dp_i$, and so it also keeps the volume. For one degree of freedom the two statements are the same, because $\omega_0$ is the area form of the plane. For two degrees of freedom the form is a finer object. This section asks what a linear map can and cannot do when it keeps the form.

## A form that adds areas

For two vectors $v$ and $w$ of $\mathbb{R}^{2n}$ the value of the standard form is
$$ \omega_0(v, w) = \sum_{i=1}^n \bigl( q_i(v)\,p_i(w) - p_i(v)\,q_i(w) \bigr) . $$ {#eq:slin-standard-form}
Take the parallelogram that $v$ and $w$ span, and project it to the plane of $q_i$ and $p_i$. The term with the index $i$ is the signed area of this shadow. So $\omega_0(v, w)$ is a sum of $n$ signed areas, one for each pair of coordinates that belong together.

::: example ex:slin-three-maps (Three diagonal maps)
Use the order $(q_1, p_1, q_2, p_2)$ in $\mathbb{R}^4$. The map $\operatorname{diag}(\frac13, 3, \frac13, 3)$ multiplies each of the two signed areas by $\frac13 \cdot 3 = 1$, so it keeps $\omega_0$. The map $\operatorname{diag}(\frac13, \frac13, 3, 3)$ multiplies the first area by $\frac19$ and the second by $9$. It does not keep $\omega_0$, but its determinant is $1$, so it keeps the volume. It puts the unit ball into the cylinder of radius $\frac13$ around the plane $q_1 = p_1 = 0$. The map $\operatorname{diag}(\frac13, 3, 1, 1)$ keeps the form too, and it is not the same on the two pairs.
:::

The shadow of the unit ball under the first map is an ellipse with the half axes $\frac13$ and $3$, so its area is $\pi$. The second map gives a disc of area $\pi/9$. The shadow is long or short, and its shape is not important here. The area is the thing to watch.

::: example ex:slin-shear (A map that mixes the pairs)
Let $q_1' = q_1 + p_2$ and $q_2' = q_2 + p_1$, and keep $p_1$ and $p_2$. Then
$$ dq_1' \wedge dp_1' + dq_2' \wedge dp_2' = \omega_0 + dp_2 \wedge dp_1 + dp_1 \wedge dp_2 = \omega_0 , $$
so the map keeps the form. The shadow of the image of the ball on the plane of $q_1$ and $p_1$ is the set of the points $(q_1 + p_2, p_1)$ with $|z| < 1$. For a fixed $p_1$ the largest value of $q_1 + p_2$ is $\sqrt2\sqrt{1 - p_1^2}$. So the shadow is an ellipse with the half axes $\sqrt2$ and $1$, and its area is $\pi\sqrt2 = 4.443$.
:::

In these examples a map that keeps the form gives a shadow of area $\pi$ or more. @sec:slin-nonsqueezing proves this for all linear maps that keep the form. Then no such map can put the unit ball into a cylinder $Z(R)$ with $R < 1$, because the shadow of a subset of $Z(R)$ has the area $\pi R^2$ at most.

The plane matters. The map $\operatorname{diag}(\frac13, 3, \frac13, 3)$ keeps the form, and its shadow on the plane of $q_1$ and $q_2$ is a disc of radius $\frac13$. So a map of this sort can make a shadow small on a plane whose two coordinates do not belong together. The next section shows that the form itself separates these two sorts of planes.

## Symplectic vector spaces

We want statements that do not depend on coordinates. A symplectic vector space is a pair $(V, \omega)$ of a real vector space $V$ of finite dimension and an alternating form $\omega$ on $V$ that is not degenerate: if $\omega(v, w) = 0$ for all $w$, then $v = 0$. In other words, the map $v \mapsto \omega(v, \cdot)$ is an isomorphism from $V$ to the dual space $V^*$.

By @thm:form-symplectic-basis such a form has a [[symplectic-basis|symplectic basis]] $e_1, \dots, e_n, f_1, \dots, f_n$ with $\omega(e_i, f_i) = 1$, and all other pairs have the value $0$. So the dimension is an even number $2n$. A linear map $P \colon V \to V'$ between two such spaces is symplectic if $\omega'(Pv, Pw) = \omega(v, w)$ for all $v$ and $w$. The map $\mathbb{R}^{2n} \to V$ that sends the vector with the coordinates $(q, p)$ to $\sum_i (q_ie_i + p_if_i)$ is a symplectic isomorphism. So up to a symplectic isomorphism there is one symplectic vector space in each even dimension. The zero space counts, with $n = 0$.

An inner product measures one vector. A symplectic form gives $\omega(v, v) = 0$ for each $v$, so it has no lengths and no angles. It measures only pairs of vectors. The questions of this chapter come from this: what are the special subspaces, what are the maps, and which sizes of a set do these maps respect?

::: check chk:slin-opening
1. Compute $\omega_0(v, w)$ in $\mathbb{R}^4$ for $v = (1, 2, 0, 1)$ and $w = (0, 1, 3, -1)$ in the order $(q_1, q_2, p_1, p_2)$.
2. For which numbers $a, b, c, d$ does $\operatorname{diag}(a, b, c, d)$ in the order $(q_1, q_2, p_1, p_2)$ keep $\omega_0$?
3. Find a linear map that keeps $\omega_0$ on $\mathbb{R}^4$ and has a shadow of the unit ball of area $1000\pi$ on the plane of $q_1$ and $p_1$.
:::
