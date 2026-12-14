---
title: Exercises
---

::: exercise exr:which-linear {level=1}
Which of these maps are linear? For each map that is not linear, find vectors that break one of the two rules.

1. $T(x, y) = (x + y,\ xy)$ on $\mathbb{R}^2$
2. $T(x, y, z) = (2x - z,\ 0)$ of $\mathbb{R}^3$ to $\mathbb{R}^2$
3. $p \mapsto p(0) + p(1)$ of $\mathcal{P}_2$ to $\mathbb{R}$
4. $p \mapsto p^2$ of $\mathcal{P}_1$ to $\mathcal{P}_2$
5. $A \mapsto BA$ on $\mathbb{R}^{2 \times 2}$, for a fixed matrix $B$
6. $A \mapsto A^{\mathsf T}A$ on $\mathbb{R}^{2 \times 2}$
:::

::: exercise exr:standard-matrices {level=1}
Find the standard matrix of each linear map.

1. The rotation of the plane by the angle $\theta$ counterclockwise.
2. The projection of the plane onto the line $y = x$, which sends $\mathbf{v}$ to the nearest point of the line.
3. The map $(x, y, z) \mapsto (x - y,\ 2z)$ of $\mathbb{R}^3$ to $\mathbb{R}^2$.
4. The map $(x, y, z) \mapsto (z, x, y)$ of $\mathbb{R}^3$ to itself. What is its cube?
:::

::: exercise exr:matrix-in-bases {level=1}
Let $T \colon \mathcal{P}_2 \to \mathbb{R}^2$ send $p$ to $(p(0), p(1))$.

1. Find the matrix of $T$ in the basis $1, x, x^2$ of $\mathcal{P}_2$ and the standard basis of $\mathbb{R}^2$.
2. Find its matrix in the basis $1, x, x(x - 1)$ of $\mathcal{P}_2$ and the standard basis of $\mathbb{R}^2$.
3. Read the kernel of $T$ from the second matrix, and check the rank-nullity theorem.
:::

::: exercise exr:kernels-images {level=2}
Find the kernel and the image of each map, and their dimensions. Check the rank-nullity theorem in each case.

1. $D^2$, the second derivative, on $\mathcal{P}_4$.
2. The trace on $\mathbb{R}^{3 \times 3}$.
3. $A \mapsto A - A^{\mathsf T}$ on $\mathbb{R}^{n \times n}$.
4. $X \mapsto MX$ on $\mathbb{R}^{2 \times 2}$, with $M = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$.
:::

::: exercise exr:shift-polynomial {level=2}
Let $S \colon \mathcal{P}_2 \to \mathcal{P}_2$ send $p(x)$ to $p(x + 1)$.

1. Show that $S$ is linear, and find its matrix in the basis $1, x, x^2$.
2. Show that $S$ is invertible, and find the matrix of $S^{-1}$.
3. Find the matrix of the derivative $D$ in the basis $1,\ x + 1,\ (x + 1)^2$. Compare it with the matrix in the basis $1, x, x^2$, and explain the result with $DS = SD$.
:::

::: exercise exr:x-derivative {level=2}
Let $T \colon \mathcal{P}_3 \to \mathcal{P}_3$ send $p$ to $xp'$.

1. Find the matrix of $T$ in the basis $1, x, x^2, x^3$.
2. Find the kernel and the image of $T$.
3. For which numbers $c$ is $T - cI$ an isomorphism?
:::

::: exercise exr:projection-change {level=2}
Let $T$ be the projection of the plane onto the line $y = 2x$.

1. Find the matrix of $T$ in the basis $(1, 2)$, $(-2, 1)$.
2. Use @thm:change-of-basis to find its standard matrix $A$.
3. Check that $A^2 = A$, and explain this with the picture.
:::

::: exercise exr:sequence-shifts {level=2}
Let $L$ and $R$ be the left and right shifts on the space of all sequences of @ex:linear-map-examples.

1. Show that $LR = I$ but $RL \neq I$.
2. Find the kernel and the image of $L$, of $R$ and of $RL$.
3. Explain why there are no operators $S$ and $T$ on a space of finite dimension with $ST = I$ and $TS \neq I$.
:::

::: exercise exr:isomorphism-basis {level=2}
Let $T \colon V \to W$ be an isomorphism, and let $\mathbf{v}_1, \dots, \mathbf{v}_k$ be vectors of $V$. Prove:

1. if the $\mathbf{v}_i$ are linearly independent, then so are the $T\mathbf{v}_i$;
2. if the $\mathbf{v}_i$ span $V$, then the $T\mathbf{v}_i$ span $W$;
3. for each subspace $U$ of $V$ of finite dimension, the set $T(U)$ of the vectors $T\mathbf{u}$ is a subspace of $W$ with $\dim T(U) = \dim U$.
:::

::: exercise exr:affine-moves {level=2}
Use $3 \times 3$ matrices in homogeneous coordinates.

1. Find the matrix of the reflection across the line $y = 1$.
2. Find the matrix of the rotation by $90^\circ$ counterclockwise about the point $(1, 2)$.
3. Show that a rotation by $\theta$ about one point, followed by the rotation by $-\theta$ about another point, is a translation.
:::

::: exercise exr:rank-nullity-second-proof {level=3}
Here is a second proof of @thm:rank-nullity-maps. Let $\mathbf{w}_1, \dots, \mathbf{w}_r$ be a basis of $\operatorname{im} T$, choose $\mathbf{u}_i$ with $T\mathbf{u}_i = \mathbf{w}_i$, and let $\mathbf{k}_1, \dots, \mathbf{k}_q$ be a basis of $\ker T$. Prove that $\mathbf{u}_1, \dots, \mathbf{u}_r, \mathbf{k}_1, \dots, \mathbf{k}_q$ is a basis of $V$. Why does this proof need to know first that $\operatorname{im} T$ has finite dimension?
:::

::: exercise exr:kernel-equals-image {level=3}
1. Prove that no linear map $T \colon \mathbb{R}^3 \to \mathbb{R}^3$ has $\ker T = \operatorname{im} T$.
2. Find a linear map $T \colon \mathbb{R}^4 \to \mathbb{R}^4$ with $\ker T = \operatorname{im} T$.
3. Show that $\ker T = \operatorname{im} T$ implies $T^2 = 0$, and that $T^2 = 0$ implies $\operatorname{im} T \subseteq \ker T$.
:::

::: exercise exr:product-rank {level=3 lean=true}
Let $T \colon V \to W$ and $S \colon W \to U$ be linear, with $V$ of finite dimension.

1. Prove that $\operatorname{rank}(ST) \le \operatorname{rank} S$ and $\operatorname{rank}(ST) \le \operatorname{rank} T$.
2. Deduce that $\operatorname{rank}(AB) \le \min(\operatorname{rank} A, \operatorname{rank} B)$ for matrices.
3. Find $2 \times 2$ matrices $A$ and $B$ of rank 1 with $AB = 0$.
:::

::: exercise exr:st-and-ts {level=3 lean=true}
Let $T \colon V \to W$ and $S \colon W \to V$ be linear. Suppose that $ST\mathbf{v} = \lambda\mathbf{v}$ for a number $\lambda \neq 0$ and a vector $\mathbf{v} \neq \mathbf{0}$.

1. Prove that $T\mathbf{v} \neq \mathbf{0}$ and $TS(T\mathbf{v}) = \lambda\,T\mathbf{v}$.
2. Show by an example with $V = \mathbb{R}^2$ and $W = \mathbb{R}$ that the statement fails for $\lambda = 0$.

Chapter 8 calls such a $\lambda$ an eigenvalue. The exercise shows that $ST$ and $TS$ have the same nonzero eigenvalues.
:::

::: exercise exr:space-of-maps {level=3}
Let $V$ and $W$ have the bases $\mathcal{B}$ with $n$ vectors and $\mathcal{C}$ with $m$ vectors.

1. Show that $T \mapsto [T]_{\mathcal{C}\mathcal{B}}$ is an isomorphism of $\mathcal{L}(V, W)$ to $\mathbb{R}^{m \times n}$.
2. Deduce that $\dim \mathcal{L}(V, W) = mn$.
3. Describe the linear maps that correspond to the matrices with one entry 1 and all other entries 0.
:::

::: exercise exr:rank-normal-form {level=3}
Let $T \colon V \to W$ be linear of rank $r$, with $\dim V = n$ and $\dim W = m$.

1. Find bases $\mathcal{B}$ of $V$ and $\mathcal{C}$ of $W$ in which $[T]_{\mathcal{C}\mathcal{B}}$ has the entries $1$ at the places $(1, 1), \dots, (r, r)$ and $0$ elsewhere. Use the proof of @thm:rank-nullity-maps.
2. Deduce that two $m \times n$ matrices $A$ and $B$ have the same rank exactly when $B = Q^{-1}AP$ for invertible matrices $P$ and $Q$.
:::

::: exercise exr:hermite-interpolation {level=3}
Let $H \colon \mathcal{P}_3 \to \mathbb{R}^4$ send $p$ to $(p(0), p'(0), p(1), p'(1))$.

1. Prove that $H$ is an isomorphism. Show only that its kernel is $\{\mathbf{0}\}$.
2. Find the polynomial $p$ with $Hp = (1, 0, 0, 0)$.
3. Explain what the result means for a curve that must pass two points with given slopes, as in the design of fonts and car bodies.
:::

::: exercise exr:sylvester-rank {level=4 lean=true source=hornjohnson2013}
Let $A$ be an $m \times n$ matrix and $B$ an $n \times p$ matrix. Prove [Sylvester's rank inequality]{.idx}
$$ \operatorname{rank} A + \operatorname{rank} B - n \le \operatorname{rank}(AB) . $$
Apply @thm:rank-nullity-maps to the map of $A$ on the subspace $C(B)$, whose image is $C(AB)$. Deduce that $AB = 0$ forces $\operatorname{rank} A + \operatorname{rank} B \le n$, and find, for each $r \le n$, matrices with $AB = 0$ and equality.
:::

::: exercise exr:rodrigues-rotation {level=4 compute=true source=foley1990}
Let $\mathbf{k}$ be a unit vector of $\mathbb{R}^3$, and let $K$ be the matrix of $\mathbf{v} \mapsto \mathbf{k} \times \mathbf{v}$ of @ex:standard-matrix.

1. Write $\mathbf{v} = (\mathbf{k} \cdot \mathbf{v})\mathbf{k} + \mathbf{v}_\perp$, with $\mathbf{v}_\perp$ orthogonal to $\mathbf{k}$. Show that the rotation by the angle $t$ about the axis $\mathbf{k}$ sends $\mathbf{v}$ to
$$ (\cos t)\,\mathbf{v} + (\sin t)\,\mathbf{k} \times \mathbf{v} + (1 - \cos t)(\mathbf{k} \cdot \mathbf{v})\,\mathbf{k} . $$
2. Deduce the formula of Rodrigues for its matrix, $R = (\cos t)I + (\sin t)K + (1 - \cos t)\,\mathbf{k}\mathbf{k}^{\mathsf T}$.
3. Compute $R$ for the rotation by $120^\circ$ about the axis through $(1, 1, 1)$, and show that it sends $\mathbf{e}_1$ to $\mathbf{e}_2$, $\mathbf{e}_2$ to $\mathbf{e}_3$ and $\mathbf{e}_3$ to $\mathbf{e}_1$.
4. Write a program that returns the $4 \times 4$ matrix of the rotation by $t$ about the line through a point $\mathbf{c}$ with the direction $\mathbf{k}$. Test it: the points of the line must not move, and the matrix applied three times with $t = 120^\circ$ must give the identity.
:::

## Talk about it

- Explain to a friend why the derivative is a linear map, and why the constant of integration is its kernel. Which rules of calculus are the two rules of linearity?
- Discuss with a partner what a matrix is: a table of numbers, or a linear map written in two bases. What changes when the bases change, and what stays?
- Explain with a drawing why a translation of the plane is not linear, and how one more coordinate makes it linear.
- A small project: write a program that draws a cube in perspective from several camera positions, with the matrices of @sec:graphics, and print the pictures. Find the vanishing points of the edges.
