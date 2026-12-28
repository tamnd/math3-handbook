---
title: Lagrangian surfaces in dimension four
---

The normal bundle of a Lagrangian submanifold $L$ is $T^*L$. So the space around $L$ knows the Euler characteristic of $L$. This gives a condition that a closed manifold must satisfy if it is to be a Lagrangian submanifold of $\mathbb{R}^{2n}$. For surfaces in $\mathbb{R}^4$ the condition is strong.

## The self-intersection number

Let $(M, \omega)$ have the dimension $2n$ and the orientation of $\omega^n$. Let $L \subseteq M$ be a closed oriented submanifold of dimension $n$. We move $L$ a little and count how often the moved copy meets $L$.

A *push-off* of $L$ is a smooth family of maps $f_s \colon L \to M$, $0 \le s \le 1$, such that $f_0$ is the inclusion and $f_1$ is transversal to $L$. This means that $T_yM = T_yL \oplus df_1(T_xL)$ for each $x \in L$ with $y = f_1(x) \in L$. Such a point $x$ has the sign $+1$ if a positive basis of $T_yL$, followed by the image of a positive basis of $T_xL$, is a positive basis of $T_yM$. Otherwise the sign is $-1$. The *self-intersection number* of $L$ is
$$ L \cdot L = \sum_{x \in L ,\; f_1(x) \in L} \operatorname{sign}(x) . $$ {#eq:lagr-self-intersection}

::: theorem thm:lagr-self-intersection (Self-intersection of a Lagrangian submanifold) {lean="none: Mathlib has no intersection numbers of submanifolds"}
We use two facts that G9 proves and that we only state here.

1. Each closed oriented submanifold of dimension $n$ in $M$ has a push-off. The sum @eq:lagr-self-intersection is finite, and it is the same for all push-offs.
2. Each closed manifold $L$ has a vector field $X$ with finitely many zeros at which the matrix $DX$ of the first derivatives in a chart is invertible. The sum of the signs of $\det DX$ at the zeros is $\chi(L)$.

Let $L$ be a closed oriented Lagrangian submanifold of dimension $n$. Then
$$ L \cdot L = (-1)^{n(n-1)/2}\,\chi(L) . $$ {#eq:lagr-euler}
:::

::: proof
Let $X$ be a field as in the second fact. Choose a Riemannian metric $g$ on $L$, and let $\alpha = g(X, \cdot)$. Let $\Phi$ be the map of @thm:lagr-weinstein. For a small $\delta > 0$ the family $f_s(x) = \Phi(x, s\delta\alpha_x)$ is defined on $L$, and $f_0$ is the inclusion. The point $f_1(x)$ is on $L$ exactly if $X(x) = 0$.

*The sign at a zero.* Take a positive chart $(q_1, \dots, q_n)$ of $L$ around a zero $x$, and the canonical coordinates $(q, p)$ of $T^*L$. The components of $\alpha$ are $\sum_j g_{ij}X_j$. Since $X(x) = 0$, the matrix $A$ of their first derivatives at $x$ is the matrix $(g_{ij})$ times $DX$. The first factor is positive definite, so $\det A$ and $\det DX$ have the same sign, and it is not zero. The vectors $\partial_{q_j}$ are a positive basis of the tangent space of the zero section. The moved copy has the tangent vectors $\partial_{q_j} + \delta\sum_i A_{ij}\partial_{p_i}$. In the ordered basis $\partial_{q_1}, \dots, \partial_{q_n}, \partial_{p_1}, \dots, \partial_{p_n}$ the $2n$ vectors together have the determinant
$$ \det\begin{pmatrix} I & I \\ 0 & \delta A \end{pmatrix} = \delta^n\det A \ne 0 . $$
So $f_1$ is transversal to $L$. The map $\Phi$ takes $(-d\lambda)^n$ to $\omega^n$, so it keeps the orientation. By @eq:dfm-canonical the ordered basis has the sign $(-1)^{n(n-1)/2}$ for $\omega^n$. Hence the sign of $x$ is $(-1)^{n(n-1)/2}$ times the sign of $\det DX$. The sum over all zeros gives the formula.
:::

For a surface the number is $-\chi(L)$. If $n$ is odd, then $\chi(L) = 0$ by @prop:pdual-odd-euler, and the formula says only $L \cdot L = 0$.

::: example ex:lagr-antidiagonal (The antidiagonal)
On $S^2 \times S^2$ take the form $\sigma \oplus \sigma$. The antipodal map $a(x) = -x$ of $S^2$ has $a^*\sigma = -\sigma$. So its graph $\bar\Delta = \{ (x, -x) \}$ is a Lagrangian sphere, since the pullback of the form to it is $\sigma + a^*\sigma = 0$. The theorem gives $\bar\Delta \cdot \bar\Delta = -\chi(S^2) = -2$.

We check this with another push-off. Let $R_s$ be the rotation of $S^2$ around the vertical axis by the angle $s$, and let $f_s(x) = (x, -R_sx)$. The point $f_1(x)$ is on $\bar\Delta$ exactly if $R_1x = x$, so $x$ is one of the poles. Let $e_1, e_2$ be a positive basis of the tangent plane at such a pole. The bases of the two tangent spaces are $(e_j, -e_j)$ and $(e_j, -R_1e_j)$. As vectors in the sum of two copies of the plane they have the determinant $\det(I - R_1) = 2 - 2\cos 1 > 0$. But the second plane is the tangent plane at the opposite pole, where the basis $e_1, e_2$ is negative. So both signs are $-1$, and the sum is $-2$.
:::

## Which surfaces embed in four-space

::: corollary cor:lagr-euclidean (Lagrangian submanifolds of the standard space) {lean="none: Mathlib has no intersection numbers of submanifolds"}
Let $L$ be a closed orientable Lagrangian submanifold of $\mathbb{R}^{2n}$, where $n \ge 1$. Then $\chi(L) = 0$. If $n = 2$ and $L$ is connected, then $L$ is homeomorphic to the torus $T^2$, and the torus occurs.
:::

::: proof
Let $v \in \mathbb{R}^{2n}$ be a vector that is longer than the diameter of $L$. The translations $f_s(x) = x + sv$ are a push-off, and $f_1(L) \cap L$ is empty. So the sum in @eq:lagr-self-intersection has no terms, and $L \cdot L = 0$. So $\chi(L) = 0$ by the theorem, which rests on two facts that we only stated. A closed connected orientable surface has $\chi = 2 - 2g$, and the genus $g$ determines it (@cor:cw-distinct-surfaces). So $g = 1$. The torus $T(1, 1)$ is an example.
:::

A surface of genus $2$ certainly embeds in $\mathbb{R}^4$, because it embeds in $\mathbb{R}^3$. The symplectic form excludes it. By @thm:darb-darboux and @exr:lagr-torus-everywhere, tori occur in all symplectic manifolds of dimension $4$.

If the surface is not orientable, then $L$ and its translate do not meet with signs. We can only count modulo $2$, and our argument shows that $\chi(L)$ is even. The following two results are stated. Givental constructed Lagrangian embeddings in $\mathbb{R}^4$ of all nonorientable closed surfaces whose Euler characteristic is a negative multiple of $4$ [@givental1986]. The Klein bottle has the Euler characteristic $0$, and Shevchishin proved that it has no Lagrangian embedding in $\mathbb{R}^4$ [@shevchishin2009]. In $S^2 \times S^2$ it has one, as @exr:lagr-klein shows.

::: check chk:lagr-self-intersection
1. Does $L \cdot L$ change if we reverse the orientation of $L$, or that of $M$?
2. In which dimensions $n \le 6$ does the sphere $S^n$ satisfy the condition $\chi(L) = 0$?
3. Let $L$ be a Lagrangian sphere in a symplectic manifold of dimension $4$. Can a Hamiltonian diffeomorphism move $L$ away from itself?
4. In $S^2 \times S^2$ with the form $\sigma \oplus \sigma$ take $E \times E$ with the equator $E$. Compute the self-intersection number in two ways.
:::
