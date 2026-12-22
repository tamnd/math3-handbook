---
title: Exercises
---

::: exercise exr:lalg-cross-basis {level=1}
Compute the three terms of the Jacobi identity for the cross product on $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$ and on $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_2)$. Explain why @prop:lalg-jacobi-basis makes the first test enough.
:::

::: exercise exr:lalg-b2-table {level=1}
In $\mathfrak{b}_2$ take the basis $a = E_{11}$, $n = E_{12}$, $d = E_{22}$.

1. Write the full table of the brackets $[u, v]$ for $u, v \in \{a, n, d\}$.
2. List the nonzero structure constants in the basis $x_1 = a$, $x_2 = n$, $x_3 = d$.
3. Find the derived algebra $[\mathfrak{b}_2, \mathfrak{b}_2]$ and the center $Z(\mathfrak{b}_2)$.
:::

::: exercise exr:lalg-dimensions {level=1}
Use @prop:lalg-classical-dimensions to find the dimensions of $\mathfrak{so}_n$ and of $\mathfrak{sp}_{2n}$ for $n = 2$, $3$ and $4$. Check that $\mathfrak{so}_5$ and $\mathfrak{sp}_4$ have the same dimension, and so do $\mathfrak{so}_6$ and $\mathfrak{sl}_4$.
:::

::: exercise exr:lalg-dual-module {level=1}
Let $\mathfrak{gl}_n$ act on $V = k^n$ by matrix multiplication, and on $V^*$ by $(x\varphi)(v) = -\varphi(xv)$, as in @prop:lalg-new-modules.

1. Show that the matrix of $x$ on $V^*$ in the dual basis is $-x^{\mathsf T}$.
2. Check that $x \mapsto -x^{\mathsf T}$ is a homomorphism $\mathfrak{gl}_n \to \mathfrak{gl}_n$, while $x \mapsto x^{\mathsf T}$ is not one for $n = 2$ when the characteristic of $k$ is not $2$.
:::

::: exercise exr:lalg-dim-two {level=2}
Give a second proof of @prop:lalg-dim-two by the derived algebra. Let $L$ of dimension $2$ be not abelian.

1. Show that $[L, L]$ is a line $ky$.
2. Choose $x$ with $x, y$ a basis. Show that $[x, y] = cy$ with $c \ne 0$.
3. Replace $x$ by a multiple to get $[x, y] = y$.
4. Use the dimension of $[L, L]$ to show again that $L$ is not isomorphic to the abelian algebra.
:::

::: exercise exr:lalg-so3-cross {level=2}
Give a second proof of $\widehat{\mathbf{v} \times \mathbf{w}} = [\hat{\mathbf{v}}, \hat{\mathbf{w}}]$ in @prop:lalg-so3-cross from $\hat{\mathbf{v}} \mathbf{u} = \mathbf{v} \times \mathbf{u}$ and @eq:lalg-cross-jacobi. Show that both matrices take every $\mathbf{u}$ to $(\mathbf{v} \times \mathbf{w}) \times \mathbf{u}$.
:::

::: exercise exr:lalg-derived-gl {level=2}
1. Show that $[\mathfrak{sl}_n, \mathfrak{sl}_n] = \mathfrak{sl}_n$ for $n \ge 3$ over every field. Use $[E_{ij}, E_{jl}] = E_{il}$ for distinct $i$, $j$, $l$.
2. Show that $[\mathfrak{sl}_2, \mathfrak{sl}_2] = \mathfrak{sl}_2$ when the characteristic of $k$ is not $2$, and that it is the line $kh$ in characteristic $2$.
3. Show that $Z(\mathfrak{sl}_n)$ is $0$ when the characteristic does not divide $n$, and is $kI$ when it does. Look at which units $E_{ij}$ the proof of @prop:lalg-derived-gl uses.
:::

::: exercise exr:lalg-heisenberg-center {level=2}
Let $L$ be the Heisenberg algebra with basis $x, y, z$.

1. Show that $Z(L) = [L, L] = kz$.
2. Both $L$ and $\mathfrak{b}_2$ have a center and a derived algebra of dimension $1$. Show that they are not isomorphic.
:::

::: exercise exr:lalg-der-two {level=2}
Let $L$ have the basis $x, y$ with $[x, y] = y$. Show that $\operatorname{Der} L$ has dimension $2$ and that every derivation is inner.
:::

::: exercise exr:lalg-gl-split {level=2}
1. Let the characteristic of $k$ not divide $n$. Show that the map $\mathfrak{gl}_n \to \mathfrak{sl}_n \times k$, $x \mapsto \left(x - \tfrac{1}{n}(\operatorname{tr} x) I, \ \operatorname{tr} x\right)$, is an isomorphism of Lie algebras, with $k$ abelian.
2. Let $k$ have characteristic $2$. Use the derived algebras to show that $\mathfrak{gl}_2 \not\cong \mathfrak{sl}_2 \times k$.
:::

::: exercise exr:lalg-sl2-simple {level=3}
Give a second proof of @thm:lalg-sl2-simple by the eigenvectors of $\operatorname{ad} h$.

1. Let the characteristic of $k$ be other than $2$. Show that $\operatorname{ad} h$ has the eigenvectors $e$, $h$, $f$ with the three different eigenvalues $2$, $0$, $-2$.
2. Let $I$ be an ideal and $x = ae + bh + cf \in I$. Compute $[h, x]$ and $[h, [h, x]]$. Show that $ae$, $bh$ and $cf$ lie in $I$.
3. Conclude that a nonzero ideal contains $e$, $h$ or $f$, and then that it is $\mathfrak{sl}_2$.
4. Now let the characteristic be $2$. Show that $x = e$, $y = f$, $z = h$ satisfy the brackets of the Heisenberg algebra.
:::

::: exercise exr:lalg-so4 {level=3}
Give a second proof that $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$ over $\mathbb{C}$. Let $W = M_2(\mathbb{C})$.

1. For $(a, b) \in \mathfrak{sl}_2 \times \mathfrak{sl}_2$ and $M \in W$ put $\rho(a, b)M = aM - Mb$. Show that $\rho$ is a representation of $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ on $W$.
2. Put $\beta(M, N) = \operatorname{tr} M \operatorname{tr} N - \operatorname{tr}(MN)$. Show that $\beta$ is a nondegenerate symmetric bilinear form, with $\beta(M, M) = 2 \det M$.
3. For $2 \times 2$ matrices, $\operatorname{adj} N = (\operatorname{tr} N) I - N$ and $N \operatorname{adj} N = (\operatorname{adj} N) N = (\det N) I$. Show that $\beta(M, N) = \operatorname{tr}(M \operatorname{adj} N)$, and then that $\beta(\rho(a, b)M, M) = 0$ for all $M$.
4. Deduce that $\rho$ is an isomorphism of $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ onto $\mathfrak{so}(W, \beta)$, and that this algebra is a copy of $\mathfrak{so}_4$.
:::

::: exercise exr:lalg-heisenberg-der {level=3}
Let $L$ be the Heisenberg algebra with basis $x, y, z$. Show that $\operatorname{Der} L$ has dimension $6$ and that the inner derivations form a subspace of dimension $2$. Then show that sending $D$ to the map it induces on $L/kz$ is onto $\mathfrak{gl}_2$, with the inner derivations as kernel.
:::

::: exercise exr:lalg-so3-sl2r {level=3}
Show that the real Lie algebras $\mathfrak{so}_3$ and $\mathfrak{sl}_2(\mathbb{R})$ are not isomorphic.

1. For an isomorphism $\phi : L \to L'$, show that $\operatorname{ad} x$ and $\operatorname{ad} \phi(x)$ have the same eigenvalues.
2. Note that $\operatorname{ad} h$ has the eigenvalue $2$ in $\mathfrak{sl}_2(\mathbb{R})$.
3. Use @prop:lalg-so3-cross to show that in $\mathfrak{so}_3$ no map $\operatorname{ad} x$ has a real eigenvalue other than $0$. Hint: $\mathbf{v} \times \mathbf{w}$ is orthogonal to $\mathbf{w}$.
:::

::: exercise exr:lalg-dim-three {level=4 source=erdmannwildon2006}
Show that every Lie algebra $L$ of dimension $3$ over $\mathbb{C}$ is isomorphic to exactly one of the following.

1. The abelian algebra.
2. The Heisenberg algebra.
3. The product $L_2 \times \mathbb{C}$, where $L_2$ has the basis $x, y$ with $[x, y] = y$.
4. The algebra with basis $x, y, z$ and $[x, y] = y$, $[x, z] = y + z$, $[y, z] = 0$.
5. The algebra $L_a$ with basis $x, y, z$ and $[x, y] = y$, $[x, z] = az$, $[y, z] = 0$, for $a \ne 0$. Here $L_a \cong L_b$ exactly when $b = a$ or $b = 1/a$.
6. $\mathfrak{sl}_2$.

Work by the dimension of $L' = [L, L]$. For $\dim L' = 2$, show first that $L'$ is abelian, using $\operatorname{tr} \operatorname{ad}[u, v] = 0$ (@prop:lalg-adjoint). For $\dim L' = 3$, show that $Z(L) = 0$ and that some $\operatorname{ad} x$ has a nonzero eigenvalue.
:::

::: exercise exr:lalg-su2 {level=4 source=stillwell2008}
Let $SU(2)$ be the group of complex $2 \times 2$ matrices $g$ with $g^{*} g = I$ and $\det g = 1$, where $g^{*}$ is the conjugate transpose. Let $\mathfrak{su}_2$ be the real space of those $x$ with $x^{*} = -x$ and $\operatorname{tr} x = 0$.

1. Show that $e^{tx} \in SU(2)$ for $x \in \mathfrak{su}_2$ and $t \in \mathbb{R}$, and that $\mathfrak{su}_2$ is a real Lie algebra of dimension $3$.
2. Let $\sigma_1$, $\sigma_2$, $\sigma_3$ be the matrices with rows $(0, 1), (1, 0)$, rows $(0, -i), (i, 0)$ and rows $(1, 0), (0, -1)$. Put $u_k = -\tfrac{i}{2} \sigma_k$. Show that $[u_1, u_2] = u_3$, $[u_2, u_3] = u_1$ and $[u_3, u_1] = u_2$.
3. Deduce that $\mathfrak{su}_2 \cong \mathfrak{so}_3$ as real Lie algebras.
4. Show that $-I$ lies in the center of $SU(2)$, while the center of $SO(3)$ is $\{I\}$. So the groups are not isomorphic.
:::

::: exercise exr:lalg-sl3-compute {level=2 compute=true}
Use @alg:lalg-structure-constants to compute the structure constants of $\mathfrak{sl}_3$ in the basis of the six units $E_{ij}$ with $i \ne j$, followed by $h_1 = E_{11} - E_{22}$ and $h_2 = E_{22} - E_{33}$. How many of the $64$ ordered pairs have a nonzero bracket, how many of the $512$ constants are nonzero, and which values occur? Run @alg:lalg-jacobi on the table.
:::

::: exercise exr:lalg-cross-lean {level=2 lean=true}
In Mathlib the cross product of two vectors `u v : Fin 3 → R` is `u ⨯₃ v`. Prove the Jacobi identity @eq:lalg-cross-jacobi in this form with `jacobi_cross`.

```lean
import Mathlib

open Matrix

example (u v w : Fin 3 → ℝ) :
    u ⨯₃ (v ⨯₃ w) + v ⨯₃ (w ⨯₃ u) + w ⨯₃ (u ⨯₃ v) = 0 := by
  sorry
```
:::
