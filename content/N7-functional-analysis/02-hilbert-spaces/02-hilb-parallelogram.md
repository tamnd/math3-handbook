---
title: The parallelogram law
---

Take $x = (2, 0)$ and $y = (1, \frac32)$ in the plane with its Euclidean norm. They span the parallelogram of @fig:hilb-parallelogram, with the diagonals $x + y = (3, \frac32)$ and $x - y = (1, -\frac32)$. The squares of the diagonals add up to $\frac{45}{4} + \frac{13}{4} = \frac{29}{2}$. The squares of the four sides add up to $2 \cdot 4 + 2 \cdot \frac{13}{4} = \frac{29}{2}$ as well. This equality holds for each parallelogram of the plane, and it decides which norms come from an inner product.

::: figure fig:hilb-parallelogram {fig=n7-hilb-parallelogram width=0.6}
The parallelogram with the sides $x = (2, 0)$ and $y = (1, \frac32)$, and its diagonals $x + y$ and $x - y$ (dashed). The sum of the squares of the two diagonals, $\frac{29}{2}$, equals the sum of the squares of the four sides.
:::

::: definition def:hilb-parallelogram-law (The parallelogram law)
Let $X$ be a normed space over $\mathbb{K}$. Its norm satisfies the **parallelogram law** if
$$ \lVert x + y \rVert^2 + \lVert x - y \rVert^2 = 2 \lVert x \rVert^2 + 2 \lVert y \rVert^2 \qquad \text{for all } x, y \in X . $$
:::

::: lean def:hilb-parallelogram-law
:::

If the norm comes from an inner product, then $\lVert x \pm y \rVert^2 = \lVert x \rVert^2 \pm 2 \operatorname{Re} \langle x, y \rangle + \lVert y \rVert^2$. Add the two signs, and the terms with $\operatorname{Re} \langle x, y \rangle$ cancel. So the norm of each inner product space satisfies the law, with real or complex scalars. In the triangle with the corners $0$, $x$ and $y$, the law gives the length of the median from $0$:
$$ \Big\lVert \frac{x + y}{2} \Big\rVert^2 = \frac12 \lVert x \rVert^2 + \frac12 \lVert y \rVert^2 - \frac14 \lVert x - y \rVert^2 . $$
The proof of the projection theorem in N6 uses the law in this form.

## The inner product from the norm

In a real inner product space, $\langle x, y \rangle = \frac14 \big( \lVert x + y \rVert^2 - \lVert x - y \rVert^2 \big)$, by the expansion above. In a complex inner product space the polarization identity of A2 (@prop:cip-polarization) gives
$$ \langle x, y \rangle = \frac14 \sum_{k=0}^{3} i^k \lVert i^k x + y \rVert^2 . $$
So the norm fixes the inner product. The next example uses this to recover an inner product from a norm.

::: example ex:hilb-polarization-plane (An inner product from its norm)
On $\mathbb{R}^2$ let $\lVert (a, b) \rVert = (a^2 + a b + b^2)^{1/2}$. Real polarization gives
$$ \langle e_1, e_2 \rangle = \frac14 \big( \lVert (1, 1) \rVert^2 - \lVert (1, -1) \rVert^2 \big) = \frac14 (3 - 1) = \frac12 , $$
and $\langle e_1, e_1 \rangle = \langle e_2, e_2 \rangle = 1$. So the norm comes from $\langle u, v \rangle = u^{\mathsf T} G v$ with $G = \begin{pmatrix} 1 & 1/2 \\ 1/2 & 1 \end{pmatrix}$, which is positive definite. The unit sphere is the ellipse $a^2 + a b + b^2 = 1$. Its half axes lie along $(1, 1)$ and $(1, -1)$, with the lengths $\sqrt{2/3} \approx 0.816$ and $\sqrt2 \approx 1.414$.
:::

The law involves only two vectors at a time. Jordan and von Neumann proved that it is also enough [@jordanvonneumann1935].

::: theorem thm:hilb-jordan-von-neumann (Jordan and von Neumann)
Let $X$ be a normed space over $\mathbb{K}$. There is an inner product on $X$ with $\langle x, x \rangle = \lVert x \rVert^2$ for all $x$ if and only if the norm satisfies the parallelogram law. The inner product is then given by the polarization formulas above.
:::

::: proof
We showed above that an inner product norm satisfies the law. For the converse with $\mathbb{K} = \mathbb{R}$, see @exr:nsp-parallelogram: its solution shows that $s(x, y) = \frac14 \big( \lVert x + y \rVert^2 - \lVert x - y \rVert^2 \big)$ is a symmetric bilinear form with $s(x, x) = \lVert x \rVert^2$.

Let $\mathbb{K} = \mathbb{C}$. With real scalars only, $X$ is a real normed space whose norm satisfies the law, so the real case gives the form $s$. Since $\lVert i z \rVert = \lVert z \rVert$, the formula for $s$ gives $s(i x, i y) = s(x, y)$. Then $s(x, i y) = s(i (-i x), i y) = s(-i x, y) = -s(i x, y)$, and $s(i x, x) = -s(x, i x) = -s(i x, x)$, so $s(i x, x) = 0$. Put
$$ \langle x, y \rangle = s(x, y) + i \, s(i x, y) . $$
This is additive and real linear in $y$, since $s$ is. Also $\langle x, i y \rangle = -s(i x, y) + i \, s(x, y) = i \langle x, y \rangle$, so it is complex linear in $y$. Next, $\langle y, x \rangle = s(x, y) + i \, s(x, i y) = s(x, y) - i \, s(i x, y) = \overline{\langle x, y \rangle}$, so it is conjugate linear in $x$. Finally $\langle x, x \rangle = s(x, x) = \lVert x \rVert^2$, and this is positive for $x \ne 0$.
:::

::: lean thm:hilb-jordan-von-neumann
:::

The theorem has a picture. On a real plane an inner product norm has an ellipse as its unit sphere. So a real normed space is an inner product space exactly when the unit sphere of each plane through $0$ is an ellipse.

## Norms that fail the law

To show that a norm comes from no inner product, one pair $x, y$ that fails the law is enough. @fig:hilb-law-fails shows such a pair for $\ell^1$ next to the ellipse of @ex:hilb-polarization-plane.

::: figure fig:hilb-law-fails {fig=n7-hilb-law-fails width=0.9}
Left: the unit sphere of $\lVert \cdot \rVert_1$ in the plane, a square on its corner. The sides $e_1$ and $e_2$ have the norm $1$, and the diagonals $e_1 \pm e_2$ have the norm $2$, so the law reads $8 = 4$ and fails. Right: the unit sphere $a^2 + a b + b^2 = 1$ of the norm of @ex:hilb-polarization-plane, an ellipse with its axes along $(1, 1)$ and $(1, -1)$.
:::

::: example ex:hilb-law-fails (Banach spaces that are not Hilbert spaces)
1. In $\ell^p$ with $1 \le p < \infty$, take $e_1$ and $e_2$. Then $\lVert e_1 \pm e_2 \rVert_p = 2^{1/p}$, so the left side of the law is $2 \cdot 2^{2/p}$ and the right side is $4$. They are equal only for $p = 2$.
2. In $\ell^\infty$ and in $c_0$, $\lVert e_1 \pm e_2 \rVert_\infty = 1$, and the two sides are $2$ and $4$.
3. In $C[0, 1]$ with the sup norm, take $f = 1$ and $g(x) = x$. Then $\lVert f + g \rVert_\infty = 2$, $\lVert f - g \rVert_\infty = 1$ and $\lVert f \rVert_\infty = \lVert g \rVert_\infty = 1$. The two sides are $5$ and $4$.
:::

So these complete spaces are not Hilbert spaces.

::: check chk:hilb-parallelogram
1. Check the parallelogram law for $x = (1, 2)$ and $y = (3, -1)$ in the Euclidean plane.
2. In a real inner product space, $\lVert x + y \rVert = 5$ and $\lVert x - y \rVert = 3$. Find $\langle x, y \rangle$.
3. Does the norm $\lVert (a, b) \rVert = \max(|a|, |b|)$ on $\mathbb{R}^2$ have an ellipse as its unit sphere? What does @thm:hilb-jordan-von-neumann say about it?
:::
