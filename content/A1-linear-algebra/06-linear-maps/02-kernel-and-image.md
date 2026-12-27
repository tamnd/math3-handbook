---
title: Kernel and image
---

Chapter 4 gave each matrix two subspaces: the null space $N(A)$, the solutions of $A\mathbf{x} = \mathbf{0}$, and the column space $C(A)$, the vectors $A\mathbf{x}$. These two subspaces exist for each linear map. They tell which information the map loses and which vectors it can reach.

::: definition def:kernel (Kernel)
Let $T \colon V \to W$ be a linear map. The **kernel** of $T$ is the set of the vectors that $T$ sends to zero,
$$ \ker T = \{\, \mathbf{v} \in V \mid T\mathbf{v} = \mathbf{0} \,\} . $$
:::

::: definition def:image (Image)
Let $T \colon V \to W$ be a linear map. The **image** of $T$ is the set of the values of $T$,
$$ \operatorname{im} T = \{\, T\mathbf{v} \mid \mathbf{v} \in V \,\} . $$
:::

::: lean def:image
:::

The kernel lies in the domain $V$, and the image lies in the target $W$. For the map of a matrix $A$, the kernel is the null space and the image is the column space: $\ker A = N(A)$ and $\operatorname{im} A = C(A)$. Some books call the image the range of $T$, and some call the kernel the null space of $T$.

::: proposition prop:kernel-image-subspaces (Kernel and image are subspaces)
Let $T \colon V \to W$ be linear. Then $\ker T$ is a subspace of $V$, and $\operatorname{im} T$ is a subspace of $W$.
:::

::: proof
We use @thm:subspace-test. By @prop:linear-map-rules, $T\mathbf{0} = \mathbf{0}$, so $\mathbf{0}$ lies in both sets. If $T\mathbf{u} = \mathbf{0}$ and $T\mathbf{v} = \mathbf{0}$, then $T(\mathbf{u} + \mathbf{v}) = \mathbf{0} + \mathbf{0} = \mathbf{0}$ and $T(c\mathbf{u}) = c\mathbf{0} = \mathbf{0}$, so the kernel is closed under sums and multiples. For the image, the sum of $T\mathbf{u}$ and $T\mathbf{v}$ is $T(\mathbf{u} + \mathbf{v})$, and $c\,T\mathbf{u} = T(c\mathbf{u})$, so sums and multiples of values are values.
:::

::: lean prop:kernel-image-subspaces
:::

@fig:kernel-image shows both subspaces for a map of $\mathbb{R}^3$ to itself. The map flattens space onto a plane, and a whole line of vectors goes to the origin.

::: figure fig:kernel-image {fig=a1-kernel-image width=0.95}
The kernel and the image of the map of $A = \begin{bmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. (a) In the domain, the kernel is the line through $(1, 1, -1)$; $A$ sends each of its points to $\mathbf{0}$. (b) In the target, the image is the plane $z = x + y$, spanned by the images $A\mathbf{e}_1$, $A\mathbf{e}_2$, $A\mathbf{e}_3$, the columns of $A$.
:::

::: example ex:kernel-image (Kernels and images)
1. For the derivative $D \colon \mathcal{P}_n \to \mathcal{P}_n$, the kernel is the set of the constant polynomials, since $p' = 0$ exactly when $p$ is constant. The image is $\mathcal{P}_{n-1}$: each polynomial of degree at most $n - 1$ is the derivative of one of degree at most $n$, and no derivative has degree $n$.
2. For evaluation at $a$, the kernel is the set of the polynomials with $p(a) = 0$. These are the multiples $(x - a)q$ of $x - a$. The image is all of $\mathbb{R}$, since the constant polynomial $c$ has the value $c$.
3. For the trace on $\mathbb{R}^{2 \times 2}$, the kernel is the set of the matrices $\begin{bmatrix} a & b \\ c & -a \end{bmatrix}$, and the image is $\mathbb{R}$.
4. For the zero map $V \to W$, the kernel is $V$ and the image is $\{\mathbf{0}\}$. For the identity map, the kernel is $\{\mathbf{0}\}$ and the image is $V$.
:::

## Injective and surjective maps

A map $T \colon V \to W$ is [injective]{.idx} if different vectors have different images: $T\mathbf{u} = T\mathbf{v}$ only when $\mathbf{u} = \mathbf{v}$. It is [surjective]{.idx} if each vector of $W$ is an image, that is, if $\operatorname{im} T = W$. A map that is both is [bijective]{.idx}. These words make sense for any [[function>|function]]. For linear maps the kernel decides the first one.

::: proposition prop:kernel-injective (Injective maps)
A linear map $T$ is injective exactly when $\ker T = \{\mathbf{0}\}$.
:::

::: proof
Suppose that $T$ is injective, and let $T\mathbf{v} = \mathbf{0}$. Since also $T\mathbf{0} = \mathbf{0}$, injectivity gives $\mathbf{v} = \mathbf{0}$. So the kernel is $\{\mathbf{0}\}$. Conversely, suppose that $\ker T = \{\mathbf{0}\}$ and $T\mathbf{u} = T\mathbf{v}$. Then $T(\mathbf{u} - \mathbf{v}) = T\mathbf{u} - T\mathbf{v} = \mathbf{0}$, so $\mathbf{u} - \mathbf{v}$ lies in the kernel, and $\mathbf{u} = \mathbf{v}$.
:::

::: lean prop:kernel-injective
:::

For a general function, injectivity asks about every pair of points. For a linear map it is enough to look at the points that go to $\mathbf{0}$. The derivative on $\mathcal{P}_n$ is not injective, since $D1 = D0 = 0$. The integral $J \colon \mathcal{P}_n \to \mathcal{P}_{n+1}$ is injective: if $Jp = 0$, then $p = DJp = 0$. It is not surjective, since each value $Jp$ has $(Jp)(0) = 0$, and the constant polynomial $1$ is not a value.

## The solutions of $T\mathbf{v} = \mathbf{w}$

Chapter 2 found that the solutions of $A\mathbf{x} = \mathbf{b}$ are one particular solution plus the solutions of $A\mathbf{x} = \mathbf{0}$ (@thm:solution-structure). The proof used only linearity, so it holds for each linear map.

::: proposition prop:fibers (Solutions of a linear equation)
Let $T \colon V \to W$ be linear, and let $T\mathbf{v}_0 = \mathbf{w}$. Then $T\mathbf{v} = \mathbf{w}$ exactly when $\mathbf{v} - \mathbf{v}_0$ lies in $\ker T$. So the solutions of $T\mathbf{v} = \mathbf{w}$ are the vectors $\mathbf{v}_0 + \mathbf{k}$ with $\mathbf{k}$ in $\ker T$.
:::

::: proof
By linearity, $T(\mathbf{v} - \mathbf{v}_0) = T\mathbf{v} - \mathbf{w}$. This is $\mathbf{0}$ exactly when $T\mathbf{v} = \mathbf{w}$.
:::

::: lean prop:fibers
:::

So the set of solutions of $T\mathbf{v} = \mathbf{w}$ is empty when $\mathbf{w}$ is not in the image, and otherwise it is a copy of the kernel, moved by $\mathbf{v}_0$. @fig:fibers shows these copies for a map of the plane to the line. Each solution set is a line parallel to the kernel, and the lines fill the plane without meeting.

::: figure fig:fibers {fig=a1-fibers width=0.6}
The solution sets of $T(x, y) = x + 2y = w$ for $w = -2, -1, \dots, 3$. The kernel, the line $x + 2y = 0$, is drawn bold. Each other solution set is the kernel moved by one solution $\mathbf{v}_0$, here $\mathbf{v}_0 = (w, 0)$.
:::

::: example ex:differential-equation (A differential equation)
Find all polynomials $p$ in $\mathcal{P}_3$ with $p' = 3x^2 + 1$. One solution is $p_0 = x^3 + x$. The kernel of $D$ is the set of the constants, so by @prop:fibers the solutions are $x^3 + x + c$ for any number $c$. This is the constant of integration of calculus. Here it appears as the kernel of the derivative.
:::

The same picture holds for the linear differential equations of calculus and physics. All solutions of such an equation are one solution plus the solutions of the homogeneous equation, because the left side is a linear map of functions.

::: pitfall pit:kernel-in-domain
The kernel and the image live in different spaces. For $T \colon \mathbb{R}^3 \to \mathbb{R}^2$ the kernel is a subspace of $\mathbb{R}^3$ and the image is a subspace of $\mathbb{R}^2$. A vector in both sets makes no sense unless $V = W$. Even for an operator the two subspaces can meet: for $T(x, y) = (y, 0)$ both are the $x$-axis.
:::

::: pitfall pit:kernel-zero
The kernel $\{\mathbf{0}\}$ is not empty: it contains the zero vector. Each kernel and each image is a subspace and so contains $\mathbf{0}$. A kernel is never the empty set.
:::

The Lean library of this book defines the kernel and the image as sets, proves that they are Mathlib's `LinearMap.ker` and `LinearMap.range`, and proves @prop:kernel-image-subspaces and @prop:kernel-injective.

::: lean def:kernel
:::

::: check chk:kernel-and-image
1. Find the kernel and the image of the map $(x, y, z) \mapsto (x - y, y - z)$ of $\mathbb{R}^3$ to $\mathbb{R}^2$.
2. Is the map $p \mapsto (p(0), p(1))$ of $\mathcal{P}_2$ to $\mathbb{R}^2$ injective? Is it surjective?
3. Find all $p$ in $\mathcal{P}_2$ with $p(0) = 2$, using one solution and the kernel of evaluation at $0$.
:::
