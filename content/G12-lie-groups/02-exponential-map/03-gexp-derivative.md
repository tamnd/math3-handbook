---
title: The derivative of exp
---

For a curve of matrices the chain rule suggests $\frac{d}{dt} e^{X(t)} = e^{X(t)} X'(t)$. This is false in general, because $X(t)$ and $X'(t)$ need not commute. The correct formula contains brackets of $X$ with $X'$.

## The left velocity

The velocity $g'(t)$ of a curve in $G$ lies in the tangent space at $g(t)$. We move it back to $e$ by a left translation. The [left velocity]{.idx} of $g$ is the curve $g^{-1} g' = d(L_{g(t)^{-1}}) \, g'(t)$ in $\mathfrak{g}$. For a matrix group it is the product of the matrices $g(t)^{-1}$ and $g'(t)$.

::: lemma lem:gexp-left-velocity (Rules for the left velocity) {lean="none: the statement uses the left velocity of a curve in a Lie group, which this library has not defined yet"}
Let $g$ and $h$ be smooth curves in $G$, defined on the same interval.

1. The left velocity of $gh$ is $\operatorname{Ad}(h^{-1})(g^{-1} g') + h^{-1} h'$.
2. The left velocity of $g^{-1}$ is $-\operatorname{Ad}(g)(g^{-1} g')$.
3. If $g$ and $h$ have the same left velocity and $g(t_0) = h(t_0)$ for one $t_0$, then $g = h$.
:::

::: proof
1. The derivative of the multiplication gives $(gh)' = d(R_h) g' + d(L_g) h'$. Apply $d(L_{(gh)^{-1}}) = d(L_{h^{-1}}) \, d(L_{g^{-1}})$. The second term becomes $h^{-1} h'$. Left and right translations commute, so the first term becomes $d(L_{h^{-1}}) \, d(R_h) (g^{-1} g')$. This is $\operatorname{Ad}(h^{-1})(g^{-1} g')$.
2. The curve $g g^{-1}$ is constant. By part 1, $0 = \operatorname{Ad}(g)(g^{-1} g') + u$, where $u$ is the left velocity of $g^{-1}$.
3. By parts 1 and 2 the left velocity of $g h^{-1}$ is $\operatorname{Ad}(h)(g^{-1} g') - \operatorname{Ad}(h)(h^{-1} h') = 0$. So $g h^{-1}$ is constant. Its value at $t_0$ is $e$.
:::

## The formula

Let $\beta$ be the power series
$$ \beta(z) = \frac{1 - e^{-z}}{z} = \sum_{k \ge 0} \frac{(-1)^k z^k}{(k + 1)!} = 1 - \frac{z}{2} + \frac{z^2}{6} - \frac{z^3}{24} + \cdots . $$ {#eq:gexp-beta}
It converges for all $z \in \mathbb{C}$, with $\beta(0) = 1$. For a linear map $A \colon \mathfrak{g} \to \mathfrak{g}$ we write $\beta(A)$ for the sum of the series at $A$. The quotient $(1 - e^{-A})/A$ is a name for it, and $A$ need not be invertible.

::: theorem thm:gexp-derivative (The derivative of the exponential map) {lean="none: Mathlib has no exponential map of a Lie group"}
Let $X(t)$ be a smooth curve in $\mathfrak{g}$. The left velocity of $\exp X(t)$ is
$$ \beta(\operatorname{ad} X) \, X' = X' - \tfrac{1}{2} [X, X'] + \tfrac{1}{6} [X, [X, X']] - \cdots . $$ {#eq:gexp-derivative}
So the **derivative of the exponential map** at $X \in \mathfrak{g}$ is $d\exp_X = d(L_{\exp X}) \circ \beta(\operatorname{ad} X)$.
:::

::: proof
For $Z \in \mathfrak{g}$ let $\Lambda(Z) = d(L_{\exp(-Z)}) \circ d\exp_Z$, a linear map from $\mathfrak{g}$ to $\mathfrak{g}$. It depends continuously on $Z$, and $\Lambda(0) = 1$ by @prop:lgp-exp-local. The left velocity of $\exp Z(t)$ is $\Lambda(Z) Z'$. We must show that $\Lambda(X) = \beta(\operatorname{ad} X)$.

Fix $t$ and an integer $m \ge 1$, and let $h = \exp(X/m)$. Its left velocity is $u = \Lambda(X/m) X'/m$. Now $\exp X = h^m$. Part 1 of @lem:gexp-left-velocity, used $m - 1$ times, gives the left velocity of $h^m$:
$$ \Lambda(X) X' = \sum_{i = 0}^{m - 1} \operatorname{Ad}(h^{-i}) u = \frac{1}{m} \sum_{i = 0}^{m - 1} e^{-(i/m) \operatorname{ad} X} \, \Lambda(X/m) X' , $$
since $\operatorname{Ad}(h^{-i}) = e^{-(i/m) \operatorname{ad} X}$ by @eq:gexp-ad. Let $m \to \infty$. Then $\Lambda(X/m) X' \to X'$, and the sum is a Riemann sum with bounded terms. So
$$ \Lambda(X) X' = \int_0^1 e^{-s \operatorname{ad} X} X' \, ds = \sum_{k \ge 0} \frac{(-1)^k}{(k + 1)!} (\operatorname{ad} X)^k X' = \beta(\operatorname{ad} X) X' . $$
:::

A change of $X$ acts on each of the $m$ factors of $h^m$, the factors to its right conjugate it, and the integral is the mean of these conjugates. If we move the velocity back to $e$ by a right translation, we must apply $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ to @eq:gexp-derivative. The result is
$$ \frac{e^{\operatorname{ad} X} - 1}{\operatorname{ad} X} \, X' = X' + \tfrac{1}{2} [X, X'] + \tfrac{1}{6} [X, [X, X']] + \cdots . $$ {#eq:gexp-right-derivative}

::: pitfall pit:gexp-chain-rule (The chain rule for exp)
The formula $\frac{d}{dt} e^{X(t)} = e^{X(t)} X'(t)$ holds if $[X(t), X'(t)] = 0$, for example for $X(t) = tA$. In general there is a correction (@fig:gexp-derivative), and its sign depends on the side to which the velocity is moved.
:::

::: figure fig:gexp-derivative {fig=g12-gexp-derivative width=1.0}
A curve in the Lie algebra of the maps $x \mapsto ax + b$ (left) and its image under $\exp$ (right). The coordinates $x$ and $a$ point up. At the marked point the solid arrow on the right is the velocity of $\exp X(t)$. The dashed arrow is $d(L_{\exp X}) X'$, which the wrong chain rule would give.
:::

## Where exp is not a local diffeomorphism

::: corollary cor:gexp-regular (Regular points of the exponential map) {lean="none: Mathlib has no exponential map of a Lie group"}
Let $X \in \mathfrak{g}$. The map $\exp$ is a local diffeomorphism at $X$ exactly if no eigenvalue of $\operatorname{ad} X$ on $\mathfrak{g} \otimes \mathbb{C}$ is $2\pi i k$ with an integer $k \ne 0$.
:::

::: proof
By the theorem and the inverse function theorem (@thm:tgt-inverse-function), $\exp$ is a local diffeomorphism at $X$ exactly if $\beta(\operatorname{ad} X)$ is invertible. Over $\mathbb{C}$ there is a basis in which $\operatorname{ad} X$ is upper triangular, with its eigenvalues $\lambda_1, \dots, \lambda_n$ on the diagonal. Then $\beta(\operatorname{ad} X)$ is upper triangular with the diagonal $\beta(\lambda_1), \dots, \beta(\lambda_n)$. Here $\beta(0) = 1$, and for $\lambda \ne 0$ we have $\beta(\lambda) = 0$ exactly if $e^{-\lambda} = 1$.
:::

::: example ex:gexp-axb (The maps $ax + b$)
Let $G$ be the group of the maps $x \mapsto ax + b$ with $a > 0$, and write $(x, y)$ for the element $x \, \partial/\partial a + y \, \partial/\partial b$ of $\mathfrak{g} = T_{(1, 0)} G$. By @eq:lgp-affine the one-parameter subgroup $(a(t), b(t))$ of $(x, y)$ solves $a' = ax$ and $b' = ay$. So $a = e^{tx}$, and
$$ \exp(x, y) = \Big( e^x, \; y \, \frac{e^x - 1}{x} \Big) , $$ {#eq:gexp-axb}
where the quotient is $1$ at $x = 0$. The bracket is $[(x, y), (x', y')] = (0, xy' - yx')$ (@ex:gliea-ad-affine), so $\operatorname{ad}(x, y)$ has the eigenvalues $0$ and $x$. They are real, so $\exp$ is a local diffeomorphism everywhere.
:::

::: example ex:gexp-su2 (Spheres in $\mathfrak{su}(2)$)
Take the basis $X_1, X_2, X_3$ of $\mathfrak{su}(2)$ with the brackets @eq:lgp-so3-brackets, and let $X = \sum a_i X_i$ with $\theta = |\mathbf{a}| > 0$. Then $\operatorname{ad} X$ is the map $\mathbf{y} \mapsto \mathbf{a} \times \mathbf{y}$, with the eigenvalues $0$ and $\pm i\theta$. So $\exp$ is not a local diffeomorphism exactly at the spheres $\theta = 2\pi k$ with $k = 1, 2, \dots$. The matrix satisfies $X^2 = -\frac{\theta^2}{4} I$, and the series of $e^X$ gives
$$ \exp X = \cos\tfrac{\theta}{2} \, I + \tfrac{2}{\theta} \sin\tfrac{\theta}{2} \, X . $$ {#eq:gexp-su2}
The whole sphere $\theta = 2\pi$ goes to the point $-I$ (@fig:gexp-singular). The vectors along the sphere are in the kernel of $d\exp_X$. The radius through $X$ is part of a one-parameter subgroup, which has a velocity other than $0$. So $d\exp_X$ has rank $1$ there. On the open ball $\theta < 2\pi$ the map is a bijection onto $SU(2) \setminus \{-I\}$. The trace of $g = \exp X$ gives $\theta$. The matrix $g - \cos\tfrac{\theta}{2} \, I$ is skew-Hermitian with trace $0$, and by @eq:gexp-su2 it gives $X$. As it is a local diffeomorphism at each point of the ball, it is a diffeomorphism.
:::

::: figure fig:gexp-singular {fig=g12-gexp-singular width=1.0}
(a) A section of $\mathfrak{su}(2)$ through $0$, with the spheres of radius $2\pi$ and $4\pi$ on which $\exp$ has rank $1$. (b) The trace of $\exp X$ on a ray from $0$. The first sphere goes to $-I$ and the second to $I$.
:::

The group $SO(3)$ has the same Lie algebra, so its exponential map has the same bad spheres. There the sphere $\theta = 2\pi$ goes to $I$. On the sphere $\theta = \pi$ the map $\exp \colon \mathfrak{so}(3) \to SO(3)$ is a local diffeomorphism, although $\hat{\mathbf{a}}$ and $-\hat{\mathbf{a}}$ have the same image.

::: check chk:gexp-derivative
1. Let $X(t) = X_0 + tY$ with $[X_0, Y] = 0$. What is the left velocity of $\exp X(t)$?
2. Find the eigenvalues of $\operatorname{ad} H$ for $H = \operatorname{diag}(1, -1)$ in $\mathfrak{sl}(2, \mathbb{R})$. Is $\exp$ a local diffeomorphism at $\pi(E - F)$?
3. For which $\theta > 0$ does the sphere of radius $\theta$ in $\mathfrak{su}(2)$ have an image that is a single point?
:::
