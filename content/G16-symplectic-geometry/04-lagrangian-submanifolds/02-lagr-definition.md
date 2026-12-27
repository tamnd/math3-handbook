---
title: Definition and examples
---

Let $(M, \omega)$ be a symplectic manifold of dimension $2n$.

::: definition def:lagr-lagrangian (Lagrangian submanifold) {lean="none: Mathlib has no symplectic manifolds"}
A **Lagrangian submanifold** of $(M, \omega)$ is an embedded submanifold $L$ of dimension $n$ with $\omega(u, v) = 0$ for all $x \in L$ and $u, v \in T_xL$. If $L$ is a manifold of dimension $n$ and $f \colon L \to M$ is an [[immersion]] with $f^*\omega = 0$, then $f$ is a *Lagrangian immersion*.
:::

The tangent spaces of $L$ are isotropic subspaces of the largest possible dimension, so they are Lagrangian subspaces in the sense of @def:slin-subspaces. The condition says that a vector $v \in T_xM$ with $\omega(v, u) = 0$ for all $u \in T_xL$ is itself tangent to $L$. This second form is the one that the proofs use.

If $\varphi$ is a symplectomorphism of $M$, then $\varphi(L)$ is Lagrangian too. If $L_1$ and $L_2$ are Lagrangian submanifolds of $(M_1, \omega_1)$ and $(M_2, \omega_2)$, then $L_1 \times L_2$ is one of $M_1 \times M_2$ with the form $\omega_1 \oplus \omega_2$. For $n = 1$ each curve is Lagrangian (@exr:lagr-curves).

::: example ex:lagr-product-torus (Product tori)
In $\mathbb{C}^n = \mathbb{R}^{2n}$ let $a_1, \dots, a_n > 0$. The **Lagrangian product torus** with the areas $a_j$ is
$$ T(a_1, \dots, a_n) = \{ z \in \mathbb{C}^n : \pi|z_j|^2 = a_j \text{ for } j = 1, \dots, n \} . $$ {#eq:lagr-product-torus}
It is the product of $n$ circles in the planes of the $z_j$, and $a_j$ is the area of the disc inside the circle $j$. As a product of curves it is Lagrangian. The numbers $a_j$ can be as small as we like. By Darboux's theorem (@thm:darb-darboux) each nonempty symplectic manifold contains Lagrangian tori. They lie in a small ball.
:::

## Fixed points of an involution

An involution is a map $\sigma$ with $\sigma \circ \sigma = \mathrm{id}$. Complex conjugation on $\mathbb{C}^n$ is one. It turns the sign of $\omega_0 = \sum dq_j \wedge dp_j$, and its fixed points are the Lagrangian subspace $\mathbb{R}^n$. This is the model of a general fact.

::: proposition prop:lagr-involution (Fixed points of an involution) {lean="none: Mathlib has no symplectic manifolds"}
Let $\sigma \colon M \to M$ be a smooth involution with $\sigma^*\omega = -\omega$. Then the set $F$ of its fixed points is empty or a Lagrangian submanifold.
:::

::: proof
*The tangent space.* Let $x \in F$ and $S = d\sigma_x \colon T_xM \to T_xM$. Then $S^2 = I$, so $T_xM = E_+ \oplus E_-$ with $S = \pm I$ on $E_\pm$. If $u$ and $v$ are both in $E_+$ or both in $E_-$, then $\omega(u, v) = \omega(Su, Sv) = (\sigma^*\omega)(u, v) = -\omega(u, v)$, so $\omega(u, v) = 0$. Both spaces are isotropic, and their dimensions are at most $n$ by @prop:slin-complement. The sum of the dimensions is $2n$. So each of them has the dimension $n$ and is Lagrangian.

*A chart in which $\sigma$ is linear.* Let $\psi$ be a diffeomorphism from a neighborhood $U$ of $x$ to an open set of the vector space $T_xM$, with $\psi(x) = 0$ and $d\psi_x = I$. On $U \cap \sigma^{-1}(U)$ we take the mean
$$ \Psi = \tfrac12\bigl( \psi + S \circ \psi \circ \sigma \bigr) . $$ {#eq:lagr-average}
Then $\Psi(x) = 0$ and $d\Psi_x = \frac12(I + S^2) = I$. Moreover $\Psi \circ \sigma = \frac12(\psi \circ \sigma + S \circ \psi) = S \circ \Psi$. By @thm:tgt-inverse-function, $\Psi$ is a diffeomorphism from a neighborhood $W$ of $x$ onto an open set, and we can replace $W$ by $W \cap \sigma(W)$. For $y \in W$ the points $y$ and $\sigma(y)$ are both in $W$. Hence $\sigma(y) = y$ exactly if $S\Psi(y) = \Psi(y)$, that is, if $\Psi(y) \in E_+$.

So $\Psi$ is a chart in which $F \cap W$ is the part of the image in $E_+$. By @thm:sie-slice-chart, $F$ is an embedded submanifold with $T_xF = E_+$. All its parts have the dimension $n$, and $\omega$ is zero on its tangent spaces.
:::

Without the condition on $\omega$ the second step still shows that the parts of $F$ are submanifolds, but their dimensions can differ. On $\mathbb{C}P^2$ the involution $[z_0 : z_1 : z_2] \mapsto [z_0 : z_1 : -z_2]$ fixes the point $[0 : 0 : 1]$ and a complex line. The set $F$ can be empty, as for the antipodal map of $S^2$, which turns the sign of the area form.

::: example ex:lagr-real-projective (Real points of the projective space)
On $\mathbb{C}P^n$ let $\sigma[z] = [\bar z]$. The conjugation $C$ on $\mathbb{C}^{n+1}$ has $C^*\omega_0 = -\omega_0$. So the form $-\sigma^*\omega_{\mathrm{FS}}$ has the property that defines the [[fubini-study-form|Fubini-Study form]] in @prop:darb-fubini-study. Hence $\sigma^*\omega_{\mathrm{FS}} = -\omega_{\mathrm{FS}}$. A fixed point $[z]$ has $\bar z = e^{i\theta}z$ for some $\theta$. Then $w = e^{i\theta/2}z$ satisfies $\bar w = w$, so $[z] = [w]$ has a real representative. The fixed points are the real projective space $\mathbb{R}P^n$, and it is a Lagrangian submanifold of $\mathbb{C}P^n$.

For $n = 1$ use the chart $w = z_0/z_1$ of @ex:darb-fs-chart. The real points are the real line with $\infty$. This is a closed curve on the sphere $\mathbb{C}P^1$. The map $\sigma$ is $w \mapsto \bar w$. It exchanges the two half planes and keeps the size of each area. The whole area is $\pi$, so $\mathbb{R}P^1$ divides it into two halves of the area $\frac\pi2$.
:::

## Functions that commute

::: proposition prop:lagr-commuting (Common levels of commuting functions) {lean="none: Mathlib has no symplectic manifolds"}
Let $f_1, \dots, f_n$ be smooth functions on $M$ with $\{f_i, f_j\} = 0$ for all $i, j$. Let $L \subseteq M$ be an embedded submanifold of dimension $n$ on which each $f_i$ is constant. Suppose that the differentials $df_1, \dots, df_n$ are linearly independent at each point of a dense subset of $L$. Then $L$ is Lagrangian.
:::

::: proof
Let $x$ be a point of the dense subset, and let $K$ be the common kernel of the differentials at $x$. It has the dimension $2n - n = n$ and contains $T_xL$, so $K = T_xL$. We have $df_i(X_{f_j}) = \{f_i, f_j\} = 0$, so the vectors $X_{f_j}(x)$ lie in $K$. They are linearly independent, because $\omega$ is not degenerate and the $df_j$ are independent. So they are a basis of $T_xL$. On this basis $\omega(X_{f_i}, X_{f_j}) = \{f_i, f_j\} = 0$. The form $\omega$ on $T_xL$ depends continuously on $x \in L$, so it is zero at all points of $L$.
:::

The energies $H_1$ and $H_2$ of the two pendulums are an example. For $n$ commuting functions on a mechanical system, C8 proves that a compact component of a common level is a torus if the differentials are independent there (@thm:larn-liouville-arnold). By our proposition it is a Lagrangian torus, which is also @prop:larn-lagrangian.

::: pitfall pit:lagr-independent
The functions must be independent on $L$. On $\mathbb{R}^4$ the functions $p_2$ and $p_2^2$ commute, and both are zero on the plane of $(q_1, p_1)$. This plane has the dimension $2$, but it is not Lagrangian.
:::

## Smaller and larger submanifolds

::: definition def:lagr-isotropic (Isotropic and coisotropic submanifolds) {lean="none: Mathlib has no symplectic manifolds"}
Let $N$ be an embedded submanifold of $(M, \omega)$. It is an **isotropic submanifold** if $T_xN \subseteq (T_xN)^\omega$ for each $x \in N$, that is, if $\omega$ is zero on each $T_xN$. It is a **coisotropic submanifold** if $(T_xN)^\omega \subseteq T_xN$ for each $x \in N$.
:::

By @prop:slin-complement an isotropic submanifold has a dimension of at most $n$, and a coisotropic one of at least $n$. A Lagrangian submanifold is both at once. Each point and each curve is isotropic. In $\mathbb{R}^{2n}$ the coordinate subspace $p_1 = \dots = p_k = 0$ is coisotropic, since its complement is spanned by $\partial_{q_1}, \dots, \partial_{q_k}$.

*Each hypersurface is coisotropic.* Let $W = T_xN$ have the dimension $2n - 1$. Then $W^\omega$ is a line, spanned by some $v$. Since $\omega(v, v) = 0$, the vector $v$ is in $(W^\omega)^\omega = W$. The lines $W^\omega$ are the directions of the characteristics of @def:hflw-characteristic. A Lagrangian submanifold inside a hypersurface must contain them (@exr:lagr-characteristics).

::: check chk:lagr-definition
1. Let $L$ be a submanifold of dimension $n$ and let $x \in L$. Suppose that $\omega(u, v) = 0$ for all $u, v \in T_xL$. Which vectors $v \in T_xM$ have $\omega(v, u) = 0$ for all $u \in T_xL$?
2. Which involution of $\mathbb{R}^{2n}$ shows that each fiber $\{ q = c \}$ is Lagrangian?
3. Is a circle in $\mathbb{R}^4$ isotropic, Lagrangian or coisotropic? What about the sphere $S^3$?
4. The torus $T(1, 2)$ in $\mathbb{C}^2$ is a common level of two commuting functions. Name them.
:::
