---
title: Forms with one positive direction
---

## Four conditions

In this section $E$ is a real vector space of finite dimension, and $Q$ is a symmetric bilinear form on $E$. A subspace $U$ is a space where $Q$ is positive definite if $Q(x, x) > 0$ for all nonzero $x \in U$.

::: definition def:alfe-one-positive (Form with one positive direction) {lean="none: Mathlib has QuadraticForm but no signature count of this kind"}
A symmetric bilinear form $Q$ on $E$ is a **quadratic form with one positive direction** if $Q(w, w) > 0$ for some $w \in E$ and $Q$ is positive definite on no subspace of dimension $2$.
:::

The form $x_1^2 - x_2^2 - x_3^2$ on $\mathbb{R}^3$ has one positive direction. Its cone $Q(x, x) > 0$ is the inside of the double cone in @fig:alfe-cone. Every plane through $0$ meets the closed region $Q(x, x) \le 0$ outside the origin, so $Q$ is positive definite on no plane. For $w = e_1$ the plane $\{x : Q(x, w) = 0\}$ is the plane $x_1 = 0$, and there $Q(x, x) = -x_2^2 - x_3^2 \le 0$.

::: figure fig:alfe-cone {fig=g26-alfe-cone width=0.9}
(a) The double cone $x_1^2 = x_2^2 + x_3^2$ of the form $Q(x, x) = x_1^2 - x_2^2 - x_3^2$ with the axis $w = e_1$. Inside the cone $Q > 0$; on the plane $x_1 = 0$, drawn shaded, $Q \le 0$. (b) A section through $w$: a line through a point $y$ with $Q(y, y) > 0$ leaves the cone, and the two points where it crosses the cone give the two real roots of $t \mapsto Q(y + tx, y + tx)$.
:::

::: lemma lem:alfe-hyperbolic (Forms with one positive direction) {lean="none: Mathlib has no lemma on forms with one positive direction"}
Let $Q$ be a symmetric bilinear form on $E$, and let $w \in E$ with $Q(w, w) > 0$. The following are equivalent.

1. $Q$ has one positive direction.
2. $Q(x, x) \le 0$ for all $x$ with $Q(x, w) = 0$.
3. $Q(x, w)^2 \ge Q(x, x) \, Q(w, w)$ for all $x \in E$.
4. $Q(x, y)^2 \ge Q(x, x) \, Q(y, y)$ for all $x, y \in E$ with $Q(y, y) \ge 0$.

If $E = \mathbb{R}^N$ and $Q(x, y) = x^{\mathsf T} M y$ with a symmetric matrix $M$, they are also equivalent to the next condition.

5. Exactly one eigenvalue of $M$ is positive, counted with its multiplicity.
:::

::: proof
1 implies 4. Let $Q(y, y) \ge 0$. If $Q(y, y) = 0$, the right side of 4 is $0$, and 4 holds. Let $Q(y, y) > 0$, and suppose that $Q(x, y)^2 < Q(x, x) Q(y, y)$. Then $Q(x, x) > 0$. Also $x$ and $y$ are independent, since $x = ty$ would give equality. The function
$$ g(s, t) = Q(sx + ty, sx + ty) = s^2 Q(x, x) + 2st \, Q(x, y) + t^2 Q(y, y) $$
is a binary quadratic form with a positive first coefficient and the negative discriminant $4Q(x, y)^2 - 4Q(x, x)Q(y, y)$. So $g(s, t) > 0$ for $(s, t) \ne (0, 0)$, and $Q$ is positive definite on the plane spanned by $x$ and $y$. This contradicts 1.

4 implies 3: put $y = w$. 3 implies 2: if $Q(x, w) = 0$, then $0 \ge Q(x, x) Q(w, w)$, and $Q(w, w) > 0$.

2 implies 1. Let $U$ be a subspace of dimension $2$. The linear map $x \mapsto Q(x, w)$ from $U$ to $\mathbb{R}$ has a kernel of dimension at least $1$. So there is a nonzero $x \in U$ with $Q(x, w) = 0$, and by 2 $Q(x, x) \le 0$. So $Q$ is not positive definite on $U$. Also $Q(w, w) > 0$.

1 and 5 are equivalent. By @thm:spectral-real and @cor:principal-axes there is an orthonormal basis $q_1, \dots, q_N$ of eigenvectors with eigenvalues $\lambda_1 \ge \dots \ge \lambda_N$, and $Q(x, x) = \sum_k \lambda_k y_k^2$ with $y_k = q_k \cdot x$. If $\lambda_1 \le 0$, then $Q(x, x) \le 0$ for all $x$, so 1 fails. If $\lambda_2 > 0$, then $Q$ is positive definite on the span of $q_1$ and $q_2$, so 1 fails. So 1 implies $\lambda_1 > 0 \ge \lambda_2$, which is 5. Conversely let $\lambda_1 > 0 \ge \lambda_2$. Then $Q(q_1, q_1) > 0$. In a subspace $U$ of dimension $2$ there is a nonzero $x$ with $y_1 = q_1 \cdot x = 0$, and then $Q(x, x) = \sum_{k \ge 2} \lambda_k y_k^2 \le 0$.
:::

Conditions 1, 4 and 5 do not mention $w$. So if 2 or 3 holds for one $w$ with $Q(w, w) > 0$, all the conditions hold for every such $w$. In our proofs we check condition 3 for one well chosen $w$, and we use condition 4.

A change of variables does not change condition 1. If $T$ is an invertible linear map, then $Q$ has one positive direction exactly when $(x, y) \mapsto Q(Tx, Ty)$ has one, since $T$ maps planes to planes.

## The Gram determinant

For $x, y \in E$ let $G(x, y)$ be the matrix with the rows $(Q(x, x), Q(x, y))$ and $(Q(y, x), Q(y, y))$. If $u = ax + by$ and $v = cx + dy$, then $G(u, v) = T \, G(x, y) \, T^{\mathsf T}$ with $T = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$. Take determinants:
$$ Q(u, v)^2 - Q(u, u) Q(v, v) = (ad - bc)^2 \big( Q(x, y)^2 - Q(x, x) Q(y, y) \big) . $$ {#eq:alfe-gram}
So the sign of the reversed inequality for a pair depends only on the plane that the pair spans. We use this identity in Sections 7.4 and 7.5.

## Matrices with nonnegative entries off the diagonal

We call a symmetric $N \times N$ matrix $M$ irreducible if the graph on $\{1, \dots, N\}$ with an edge between $i \ne j$ whenever $M_{ij} \ne 0$ is connected. We call a vector positive if all its entries are positive. For a vector $x$ let $|x|$ be the vector with the entries $|x_i|$.

For example, the matrix $M$ with $M_{12} = M_{21} = M_{23} = M_{32} = 1$ and all other entries $0$ is irreducible, since its graph is the path $1, 2, 3$. Its eigenvalues are $\sqrt 2$, $0$ and $-\sqrt 2$, and $(1, \sqrt 2, 1)$ is a positive eigenvector for $\sqrt 2$. The identity matrix of size $2$ is not irreducible, and its largest eigenvalue $1$ is not simple.

::: lemma lem:alfe-perron (Perron's lemma for symmetric matrices) {lean="none: Mathlib has no Perron-Frobenius theorem"}
Let $M$ be a symmetric irreducible $N \times N$ matrix with $M_{ij} \ge 0$ for all $i \ne j$, and let $\lambda_1$ be its largest eigenvalue.

1. The eigenvalue $\lambda_1$ is simple, and it has a positive eigenvector.
2. If $y$ is a positive vector and $My = \mu y$, then $\mu = \lambda_1$.
:::

::: proof
First we show that each eigenvector $x$ for $\lambda_1$ has $|x|$ positive. Let $x$ be such a vector with $\lVert x \rVert = 1$, and let $z = |x|$. Then $x^{\mathsf T} M x = \lambda_1$, and
$$ z^{\mathsf T} M z = \sum_i M_{ii} x_i^2 + \sum_{i \ne j} M_{ij} |x_i| |x_j| \ge \sum_{i, j} M_{ij} x_i x_j = \lambda_1 , $$
since $M_{ij} \ge 0$ for $i \ne j$. By @thm:rayleigh, $z^{\mathsf T} M z \le \lambda_1$, so $z^{\mathsf T} M z = \lambda_1$. In the coordinates of @cor:principal-axes, $\sum_k (\lambda_1 - \lambda_k) y_k^2 = 0$, so $y_k = 0$ whenever $\lambda_k < \lambda_1$. So $z$ is an eigenvector for $\lambda_1$. Let $Z = \{k : z_k = 0\}$, and suppose that $Z$ is not empty. It is not all of $\{1, \dots, N\}$, since $\lVert z \rVert = 1$. The graph is connected, so there are $k \in Z$ and $l \notin Z$ with $M_{kl} > 0$. Then
$$ 0 = \lambda_1 z_k = (Mz)_k = \sum_{j \ne k} M_{kj} z_j \ge M_{kl} z_l > 0 , $$
which is false. So $z$ is positive.

1. A positive eigenvector exists: take $|x|$ for any eigenvector $x$. Suppose that $\lambda_1$ is not simple. Then its eigenspace contains two independent vectors $x$ and $y$, with $y$ positive. The vector $x - (x_1 / y_1) y$ is a nonzero eigenvector for $\lambda_1$ with first entry $0$, which contradicts the first paragraph.
2. Let $z$ be a positive eigenvector for $\lambda_1$. If $\mu \ne \lambda_1$, then $z \cdot y = 0$ by @thm:symmetric-real-eigenvalues. But $z \cdot y > 0$, since both vectors are positive.
:::

The matrices in Sections 7.4 and 7.6 are not symmetric. They have the form $A = P^{-1} M$ with $M$ symmetric and $P$ diagonal with positive entries $p_i$. Such a matrix is symmetric for the inner product $\langle x, y \rangle_p = \sum_i p_i x_i y_i$, since $\langle x, Ay \rangle_p = x^{\mathsf T} M y$. The matrix $S = P^{-1/2} M P^{-1/2}$ is symmetric and equals $P^{1/2} A P^{-1/2}$. So $A$ and $S$ have the same eigenvalues, and $x$ is an eigenvector of $A$ exactly when $P^{1/2} x$ is an eigenvector of $S$. The entries of $S$ off the diagonal have the signs of those of $M$, so @lem:alfe-perron applies to $S$ when it applies to $M$.

::: check chk:alfe-forms

1. Does the form $x_1 y_1 - x_2 y_2 - x_3 y_3 + x_4 y_4$ on $\mathbb{R}^4$ have one positive direction?
2. Check @eq:alfe-gram for $q(x, y) = x_1 y_1 - x_2 y_2$, $x = e_1$, $y = e_2$, $u = x + y$ and $v = x - y$.
3. Why does @lem:alfe-perron fail for $M = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$?
:::
