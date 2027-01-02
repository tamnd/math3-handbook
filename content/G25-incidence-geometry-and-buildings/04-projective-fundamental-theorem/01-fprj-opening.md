---
title: A map that no matrix gives
---

The field $\mathbb{F}_4$ has the elements $0$, $1$, $\omega$ and $\omega^2$, with $\omega^2 = \omega + 1$. Its characteristic is $2$, so $(a + b)^2 = a^2 + b^2$ for all $a$ and $b$. The map $a \mapsto a^2$ is the [[frobenius-automorphism|Frobenius automorphism]] of $\mathbb{F}_4$. It fixes $0$ and $1$, and it exchanges $\omega$ and $\omega^2$, since $\omega^4 = \omega$.

::: example ex:fprj-squares (The squaring map)
Let $\varphi$ be the map of $\mathbf{P}^2(\mathbb{F}_4)$ with
$$ \varphi [x : y : z] = [x^2 : y^2 : z^2] . $$
*It is a well defined bijection.* If we multiply $(x, y, z)$ by $\lambda \ne 0$, then the squares are multiplied by $\lambda^2 \ne 0$. Each $a \in \mathbb{F}_4$ has $a^4 = a$, so $\varphi \circ \varphi$ is the identity.

*It maps lines onto lines.* By @thm:dsrg-plane each line is the set of the points with $ax + by + cz = 0$ for a row $(a, b, c) \ne 0$. If $ax + by + cz = 0$, then $0 = (ax + by + cz)^2 = a^2x^2 + b^2y^2 + c^2z^2$. So $\varphi$ maps the line of $(a, b, c)$ into the line of $(a^2, b^2, c^2)$. Both lines have five points, and $\varphi$ is injective. So the image is the whole line.

*Its fixed points.* Write each point with $1$ as its first coordinate that is not $0$. The map $\varphi$ keeps this form. So $[x : y : z]$ is fixed if and only if $x^2 = x$, $y^2 = y$ and $z^2 = z$, that is, if all coordinates are $0$ or $1$. These are the seven points of $\mathbf{P}^2(\mathbb{F}_2)$, and they form a Fano subplane (@def:plax-subplane). @fig:fprj-squares shows them.

*No matrix gives it.* Let $A$ be an invertible matrix with $\varphi[v] = [Av]$ for all $v$. The map fixes $[e_1]$, $[e_2]$ and $[e_3]$, so $Ae_i = e_i \lambda_i$. It fixes $[e_1 + e_2 + e_3]$, so $\lambda_1 = \lambda_2 = \lambda_3$. So $A = \lambda I$, and $A$ fixes each point. But $\varphi[1 : \omega : 0] = [1 : \omega^2 : 0]$, and this is another point.
:::

So the squaring map is a collineation that is not a projective transformation. Here a collineation of a space is a bijection of its points that maps each line onto a line, as in @def:pmap-collineation for planes.

::: example ex:fprj-plane-four (The collineations of the plane of order four)
By a search over the images of the points, the program in `examples/G25/collineations` finds $120960$ collineations of $\mathbf{P}^2(\mathbb{F}_4)$. It also runs over the invertible $3 \times 3$ matrices over $\mathbb{F}_4$. There are
$$ (4^3 - 1)(4^3 - 4)(4^3 - 4^2) = 63 \cdot 60 \cdot 48 = 181440 $$
of them. The three matrices $\lambda A$ with $\lambda \ne 0$ give the same map, so they give $181440 / 3 = 60480$ projective transformations. Each of the $120960$ collineations has the form $[v] \mapsto [Av]$ or $[v] \mapsto [A \sigma(v)]$, where $\sigma(v)$ is the column of the squares of the coordinates of $v$.
:::

So there are twice as many collineations as projective transformations. The field $\mathbb{F}_4$ has two automorphisms, and the chapter shows that this explains the factor $2$.

::: check chk:fprj-opening
1. Find the image of the line $x + \omega y + z = 0$ under the squaring map.
2. Is $[x : y : z] \mapsto [x^2 : y^2 : z^2]$ a bijection of $\mathbf{P}^2(\mathbb{F}_3)$?
3. Name the three fixed points of the squaring map on the line $z = 0$.
:::
