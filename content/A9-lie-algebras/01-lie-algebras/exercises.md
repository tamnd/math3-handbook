---
title: Exercises
---

::: exercise exr:lalg-cross-basis {level=1}
Check the Jacobi identity for the cross product on the basis vectors $\mathbf{e}_1$, $\mathbf{e}_2$, $\mathbf{e}_3$ of $\mathbb{R}^3$. Compute the three terms for the triple $(\mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3)$, and then for $(\mathbf{e}_1, \mathbf{e}_1, \mathbf{e}_2)$. Explain why @prop:lalg-jacobi-basis makes the first test enough.
:::

::: exercise exr:lalg-b2-table {level=1}
In $\mathfrak{b}_2$ take the basis $a = E_{11}$, $n = E_{12}$, $d = E_{22}$.

1. Write the full table of the brackets $[u, v]$ for $u, v \in \{a, n, d\}$.
2. List the nonzero structure constants in the basis $x_1 = a$, $x_2 = n$, $x_3 = d$.
3. Find the derived algebra $[\mathfrak{b}_2, \mathfrak{b}_2]$ and the center $Z(\mathfrak{b}_2)$.
:::

::: exercise exr:lalg-dimensions {level=1}
Use @prop:lalg-classical-dimensions to find the dimensions of $\mathfrak{so}_n$ and of $\mathfrak{sp}_{2n}$ for $n = 2$, $3$ and $4$. Then check that $\mathfrak{so}_5$ and $\mathfrak{sp}_4$ have the same dimension, and so do $\mathfrak{so}_6$ and $\mathfrak{sl}_4$. Chapter 9 shows that these pairs are isomorphic over $\mathbb{C}$.
:::

::: exercise exr:lalg-dual-module {level=1}
Let $\mathfrak{gl}_n$ act on $V = k^n$ by matrix multiplication, and on $V^*$ by $(x\varphi)(v) = -\varphi(xv)$, as in @prop:lalg-new-modules.

1. Let $\varphi_1, \dots, \varphi_n$ be the dual basis of the standard basis. Show that the matrix of $x$ on $V^*$ in this basis is $-x^{\mathsf T}$.
2. Check directly that $x \mapsto -x^{\mathsf T}$ is a homomorphism $\mathfrak{gl}_n \to \mathfrak{gl}_n$, while $x \mapsto x^{\mathsf T}$ is not one for $n = 2$ when the characteristic of $k$ is not $2$.
:::

::: exercise exr:lalg-dim-two {level=2}
Give a second proof of the first part of @prop:lalg-dim-two by the derived algebra. Let $L$ be a Lie algebra of dimension $2$ that is not abelian.

1. Show that $[L, L]$ is a line $ky$.
2. Choose $x$ with $x, y$ a basis. Show that $[x, y] = cy$ with $c \ne 0$.
3. Replace $x$ by a multiple to get $[x, y] = y$.
4. Use the dimension of $[L, L]$ to show again that $L$ is not isomorphic to the abelian algebra.
:::

::: exercise exr:lalg-so3-cross {level=2}
Give a second proof of the rule $\widehat{\mathbf{v} \times \mathbf{w}} = [\hat{\mathbf{v}}, \hat{\mathbf{w}}]$ of @prop:lalg-so3-cross. Use only the rule $\hat{\mathbf{v}} \mathbf{u} = \mathbf{v} \times \mathbf{u}$ and the Jacobi identity @eq:lalg-cross-jacobi of the cross product. Show that both matrices take every $\mathbf{u}$ to $(\mathbf{v} \times \mathbf{w}) \times \mathbf{u}$.
:::

::: exercise exr:lalg-derived-gl {level=2}
This exercise extends @prop:lalg-derived-gl from $\mathfrak{gl}_n$ to $\mathfrak{sl}_n$.

1. Show that $[\mathfrak{sl}_n, \mathfrak{sl}_n] = \mathfrak{sl}_n$ for $n \ge 3$ over every field. Use $[E_{ij}, E_{jl}] = E_{il}$ for distinct $i$, $j$, $l$.
2. Show that $[\mathfrak{sl}_2, \mathfrak{sl}_2] = \mathfrak{sl}_2$ when the characteristic of $k$ is not $2$, and that it is the line $kh$ in characteristic $2$.
3. Show that $Z(\mathfrak{sl}_n)$ is $0$ when the characteristic does not divide $n$, and is $kI$ when it does. Read the proof of @prop:lalg-derived-gl again, and notice which units $E_{ij}$ it uses.
:::

::: exercise exr:lalg-heisenberg-center {level=2}
Let $L$ be the Heisenberg algebra with basis $x, y, z$.

1. Show that $Z(L) = [L, L] = kz$.
2. Both $L$ and $\mathfrak{b}_2$ have a center and a derived algebra of dimension $1$. Show that they are not isomorphic.
:::

::: exercise exr:lalg-der-two {level=2}
Let $L$ have the basis $x, y$ with $[x, y] = y$. Find all derivations of $L$. Show that $\operatorname{Der} L$ has dimension $2$, and that every derivation is a combination of $\operatorname{ad} x$ and $\operatorname{ad} y$.
:::

::: exercise exr:lalg-gl-split {level=2}
Let the characteristic of $k$ not divide $n$.

1. Show that the map $\mathfrak{gl}_n \to \mathfrak{sl}_n \times k$, $x \mapsto \left(x - \tfrac{1}{n}(\operatorname{tr} x) I, \ \operatorname{tr} x\right)$, is an isomorphism of Lie algebras. Here $k$ is the abelian Lie algebra of dimension $1$.
2. Let $k$ have characteristic $2$. Compare the derived algebras of $\mathfrak{gl}_2$ and of $\mathfrak{sl}_2 \times k$, and show that these two algebras are not isomorphic.
:::

::: exercise exr:lalg-sl2-simple {level=3}
Give a second proof of @thm:lalg-sl2-simple by the eigenvectors of $\operatorname{ad} h$.

1. Let the characteristic of $k$ be other than $2$. Show that $\operatorname{ad} h$ has the eigenvectors $e$, $h$, $f$ with the three different eigenvalues $2$, $0$, $-2$.
2. Let $I$ be an ideal and $x = ae + bh + cf \in I$. Compute $[h, x]$ and $[h, [h, x]]$. Show that $ae$, $bh$ and $cf$ lie in $I$.
3. Conclude that a nonzero ideal contains $e$, $h$ or $f$, and then that it is $\mathfrak{sl}_2$.
4. Now let the characteristic be $2$. Show that $x = e$, $y = f$, $z = h$ satisfy the brackets of the Heisenberg algebra.
:::

::: exercise exr:lalg-so4 {level=3}
Give a second proof that $\mathfrak{so}_4 \cong \mathfrak{sl}_2 \times \mathfrak{sl}_2$ over $\mathbb{C}$. Let $W = M_2(\mathbb{C})$, the $2 \times 2$ complex matrices, a space of dimension $4$.

1. For $(a, b) \in \mathfrak{sl}_2 \times \mathfrak{sl}_2$ and $M \in W$ put $\rho(a, b)M = aM - Mb$. Show that $\rho$ is a representation of $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ on $W$.
2. Put $\beta(M, N) = \operatorname{tr} M \operatorname{tr} N - \operatorname{tr}(MN)$. Show that $\beta$ is a nondegenerate symmetric bilinear form, with $\beta(M, M) = 2 \det M$.
3. For $2 \times 2$ matrices, $\operatorname{adj} N = (\operatorname{tr} N) I - N$ and $N \operatorname{adj} N = (\operatorname{adj} N) N = (\det N) I$. Show that $\beta(M, N) = \operatorname{tr}(M \operatorname{adj} N)$, and then that $\beta(\rho(a, b)M, M) = 0$ for all $M$.
4. Deduce that $\rho$ is an isomorphism of $\mathfrak{sl}_2 \times \mathfrak{sl}_2$ onto $\mathfrak{so}(W, \beta)$, and that this algebra is a copy of $\mathfrak{so}_4$.
:::

::: exercise exr:lalg-heisenberg-der {level=3}
Let $L$ be the Heisenberg algebra with basis $x, y, z$. Show that $\operatorname{Der} L$ has dimension $6$ and that the inner derivations form a subspace of dimension $2$. Then show that the map that sends a derivation $D$ to the matrix of the map $L/kz \to L/kz$ that $D$ induces is onto $\mathfrak{gl}_2$, with the inner derivations as its kernel.
:::

::: exercise exr:lalg-so3-sl2r {level=3}
Show that the real Lie algebras $\mathfrak{so}_3$ and $\mathfrak{sl}_2(\mathbb{R})$ are not isomorphic.

1. Show that for an isomorphism $\phi : L \to L'$ and $x \in L$, the maps $\operatorname{ad} x$ and $\operatorname{ad} \phi(x)$ have the same eigenvalues.
2. Show that in $\mathfrak{sl}_2(\mathbb{R})$ the map $\operatorname{ad} h$ has the real eigenvalue $2$.
3. Use @prop:lalg-so3-cross to show that in $\mathfrak{so}_3$ no map $\operatorname{ad} x$ has a real eigenvalue other than $0$. Hint: $\mathbf{v} \times \mathbf{w}$ is orthogonal to $\mathbf{w}$.
:::

::: exercise exr:lalg-dim-three {level=4 source=lie1888}
Lie and Engel listed the Lie algebras of dimension $3$ over $\mathbb{C}$. Show that every such algebra $L$ is isomorphic to exactly one in the following list.

1. The abelian algebra.
2. The Heisenberg algebra.
3. The product $L_2 \times \mathbb{C}$, where $L_2$ has the basis $x, y$ with $[x, y] = y$.
4. The algebra with basis $x, y, z$ and $[x, y] = y$, $[x, z] = y + z$, $[y, z] = 0$.
5. The algebra $L_a$ with basis $x, y, z$ and $[x, y] = y$, $[x, z] = az$, $[y, z] = 0$, for $a \ne 0$. Here $L_a \cong L_b$ exactly when $b = a$ or $b = 1/a$.
6. $\mathfrak{sl}_2$.

Work by the dimension of $L' = [L, L]$. For $\dim L' = 2$, show first that $L'$ is abelian. Use that $\operatorname{tr} \operatorname{ad}[u, v] = 0$, since $\operatorname{ad}[u, v] = [\operatorname{ad} u, \operatorname{ad} v]$ by @prop:lalg-adjoint. For $\dim L' = 3$, show that $Z(L) = 0$ and that some $\operatorname{ad} x$ has a nonzero eigenvalue.
:::

::: exercise exr:lalg-su2 {level=4 source=stillwell2008}
Let $SU(2)$ be the group of complex $2 \times 2$ matrices $g$ with $g^{*} g = I$ and $\det g = 1$, where $g^{*}$ is the conjugate transpose. Let $\mathfrak{su}_2$ be the real space of complex $2 \times 2$ matrices $x$ with $x^{*} = -x$ and $\operatorname{tr} x = 0$.

1. Show that $e^{tx} \in SU(2)$ for $x \in \mathfrak{su}_2$ and $t \in \mathbb{R}$, and that $\mathfrak{su}_2$ is a real Lie algebra of dimension $3$.
2. Let $\sigma_1$, $\sigma_2$, $\sigma_3$ be the matrices with rows $(0, 1), (1, 0)$, rows $(0, -i), (i, 0)$ and rows $(1, 0), (0, -1)$. Put $u_k = -\tfrac{i}{2} \sigma_k$. Show that $[u_1, u_2] = u_3$, $[u_2, u_3] = u_1$ and $[u_3, u_1] = u_2$.
3. Deduce that $\mathfrak{su}_2 \cong \mathfrak{so}_3$ as real Lie algebras.
4. Show that $-I$ lies in the center of $SU(2)$, while the center of $SO(3)$ is $\{I\}$. So the groups are not isomorphic.
:::

::: exercise exr:lalg-sl3-compute {level=2 compute=true}
Use @alg:lalg-structure-constants to compute the structure constants of $\mathfrak{sl}_3$ in the basis of the six units $E_{ij}$ with $i \ne j$, followed by $h_1 = E_{11} - E_{22}$ and $h_2 = E_{22} - E_{33}$. How many of the $64$ ordered pairs of basis vectors have a nonzero bracket? How many of the $512$ constants are nonzero, and which values occur? Then run @alg:lalg-jacobi and check that no triple fails.
:::

::: exercise exr:lalg-cross-lean {level=2 lean=true}
In Mathlib the cross product of two vectors `u v : Fin 3 → R` is `u ⨯₃ v`. Prove the Jacobi identity @eq:lalg-cross-jacobi in this form with `jacobi_cross`.

```lean
import Mathlib

example (u v w : Fin 3 → ℝ) :
    u ⨯₃ (v ⨯₃ w) + v ⨯₃ (w ⨯₃ u) + w ⨯₃ (u ⨯₃ v) = 0 := by
  sorry
```
:::
