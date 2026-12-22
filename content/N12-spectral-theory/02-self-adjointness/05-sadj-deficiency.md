---
title: Deficiency indices
---

The basic criterion says that a closed symmetric operator is self-adjoint when the two kernels of $A^* \mp i$ are $0$. When they are not, their sizes measure how far $A$ is from being self-adjoint.

::: definition def:sadj-deficiency-indices (Deficiency indices)
Let $A$ be symmetric. The **deficiency subspaces** of $A$ are
$$ K_+ = \ker(A^* - i) = \operatorname{ran}(A + i)^\perp , \qquad K_- = \ker(A^* + i) = \operatorname{ran}(A - i)^\perp , $$ {#eq:sadj-deficiency}
and the **deficiency indices** of $A$ are the pair $(n_+, n_-)$ of their dimensions, $n_\pm = \dim K_\pm \in \{0, 1, 2, \dots, \infty\}$.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
The two descriptions of $K_\pm$ agree by @prop:sadj-sum-product and @prop:sadj-kernel-range. Since $(\bar A)^* = A^*$, the operators $A$ and $\bar A$ have the same indices. By @thm:sadj-basic-criterion and @cor:sadj-essential-criterion, $A$ is essentially self-adjoint if and only if $n_+ = n_- = 0$.

::: example ex:sadj-momentum-indices (Momentum on three intervals)
Let $I$ be $(0, 1)$, $(0, \infty)$ or $\mathbb{R}$, and let $A_0 = -i \frac{d}{dx}$ on $C_c^\infty(I)$. The argument of @ex:sadj-momentum-adjoint, applied on each bounded interval inside $I$, shows that $A_0^* = -i \frac{d}{dx}$ on the $v \in L^2(I)$ that are absolutely continuous on each bounded closed interval in $I$ and have $v' \in L^2(I)$. The equation $A_0^* u = i u$ is $u' = -u$, with the solutions $c e^{-x}$, and $A_0^* u = -i u$ has the solutions $c e^{x}$.

1. On $(0, 1)$ both are square integrable, and the indices are $(1, 1)$.
2. On $(0, \infty)$ only $e^{-x}$ is square integrable (@fig:sadj-deficiency), and the indices are $(1, 0)$.
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
3. On $\mathbb{R}$ neither is, and the indices are $(0, 0)$. So $-i \frac{d}{dx}$ on $C_c^\infty(\mathbb{R})$ is essentially self-adjoint, and its closure is the operator $P$ of @sec:sadj-examples.

On $(-\infty, 0)$ the indices are $(0, 1)$ (@exr:sadj-half-line-indices).
:::

::: figure fig:sadj-deficiency {fig=n12-sadj-deficiency width=0.85}
The solutions $e^{-x}$ and $e^{x}$ of $-i u' = \pm i u$ on $[0, \infty)$. The shaded area under $e^{-2x}$ is $\int_0^\infty e^{-2x} \, dx = \frac{1}{2}$, so $e^{-x}$ is in $L^2(0, \infty)$; $e^{x}$ is not. The momentum on the half-line has the deficiency indices $(1, 0)$.
:::

## Von Neumann's formula

For a closed symmetric $A$ the domain of $A^*$ is $D(A)$ plus the two deficiency subspaces. Give $D(A^*)$ the graph inner product $\langle x, y \rangle_* = \langle x, y \rangle + \langle A^* x, A^* y \rangle$. Since $A^*$ is closed, $D(A^*)$ is a Hilbert space with this inner product. On $D(A)$ it is the graph inner product of $A$, so $D(A)$ is a closed subspace, and $K_\pm$ are closed subspaces, on which $\langle u, w \rangle_* = 2 \langle u, w \rangle$.

::: theorem thm:sadj-von-neumann-formula (Von Neumann's formula)
Let $A$ be closed and symmetric. Then $D(A)$, $K_+$ and $K_-$ are orthogonal in $\langle \cdot, \cdot \rangle_*$, and
$$ D(A^*) = D(A) \oplus K_+ \oplus K_- , \qquad A^*(x + u_+ + u_-) = A x + i u_+ - i u_- . $$ {#eq:sadj-von-neumann-formula}
In particular $\dim D(A^*) / D(A) = n_+ + n_-$.
:::

::: proof
Let $x \in D(A)$ and $u \in K_+$. Since $\langle A x, u \rangle = \langle x, A^* u \rangle = i \langle x, u \rangle$, $\langle x, u \rangle_* = \langle x, u \rangle + \langle A x, i u \rangle = \langle x, u \rangle + i \cdot i \langle x, u \rangle = 0$. In the same way $D(A) \perp K_-$. For $u \in K_+$ and $w \in K_-$, $\langle u, w \rangle_* = \langle u, w \rangle + \langle i u, -i w \rangle = \langle u, w \rangle - \langle u, w \rangle = 0$.

The three subspaces are closed and orthogonal, so their sum is closed. It remains to show that a $y \in D(A^*)$ orthogonal to all three is $0$. Orthogonality to $D(A)$ says that $\langle A^* y, A x \rangle = - \langle y, x \rangle$ for all $x \in D(A)$. By @eq:sadj-adjoint, $A^* y \in D(A^*)$ and $A^* A^* y = -y$. Hence $(A^* - i)(A^* + i) y = A^* A^* y + y = 0$, so $(A^* + i) y \in K_+$. For $u \in K_+$, orthogonality gives $0 = \langle u, y \rangle + \langle i u, A^* y \rangle = \langle u, y \rangle - i \langle u, A^* y \rangle = -i \langle u, (A^* + i) y \rangle$. So $(A^* + i) y$ lies in $K_+$ and is orthogonal to $K_+$, and $(A^* + i) y = 0$. Thus $y \in K_-$, and $y \perp K_-$ gives $y = 0$. The formula for $A^*$ follows from $A^* u_\pm = \pm i u_\pm$.
:::

For the momentum on $(0, 1)$, $D(\bar A_0)$ is the space $H^1_0(0, 1)$ of the $u \in H^1(0, 1)$ with $u(0) = u(1) = 0$, and the formula says $H^1(0, 1) = H^1_0(0, 1) \oplus \mathbb{C} e^{-x} \oplus \mathbb{C} e^{x}$. The two extra dimensions are the two boundary values $u(0)$ and $u(1)$: the matrix of the values of $e^{-x}$ and $e^{x}$ at $0$ and $1$ has the determinant $e - e^{-1} \ne 0$.

## The Cayley transform

The [[cayley-transform|Cayley transform]] $t \mapsto \frac{t - i}{t + i}$ of N5 takes the upper half-plane onto the unit disc and the real line onto the unit circle without the point $1$ (@fig:sadj-cayley). Its inverse is $w \mapsto i \frac{1 + w}{1 - w}$. Von Neumann applied it to operators, and so turned the study of symmetric operators into the study of isometries.

::: definition def:sadj-cayley (The Cayley transform)
Let $A$ be symmetric. The **Cayley transform of a symmetric operator** $A$ is the operator
$$ V = (A - i)(A + i)^{-1} , \qquad D(V) = \operatorname{ran}(A + i) . $$
:::

Here $(A + i)^{-1}$ exists because $A + i$ is injective by @eq:sadj-norm-identity. Part 2 of the next proposition inverts $V$ by the inverse map $w \mapsto i \frac{1 + w}{1 - w}$.

::: proposition prop:sadj-cayley (The Cayley transform is an isometry)
Let $A$ be symmetric with Cayley transform $V$.

1. $V$ is an isometry from $\operatorname{ran}(A + i)$ onto $\operatorname{ran}(A - i)$.
2. $1 - V$ is injective, its range is $D(A)$, and $A = i (1 + V)(1 - V)^{-1}$.
3. If $A$ is closed, then $A$ is self-adjoint if and only if $V$ is unitary on $\mathcal{H}$.
:::

::: proof
Let $y = (A + i) x$ with $x \in D(A)$. Then $V y = (A - i) x$, and $\lVert V y \rVert = \lVert y \rVert$ by @eq:sadj-norm-identity. As $x$ runs over $D(A)$, $V y$ runs over $\operatorname{ran}(A - i)$. This is part 1.

Subtracting and adding, $(1 - V) y = 2 i x$ and $(1 + V) y = 2 A x$. If $(1 - V) y = 0$, then $x = 0$ and $y = 0$, so $1 - V$ is injective with range $D(A)$. From $y = 2 i (1 - V)^{-1} x$ we get $A x = \frac{1}{2} (1 + V) y = i (1 + V)(1 - V)^{-1} x$. This is part 2.

An isometry is unitary on $\mathcal{H}$ when its domain and its range are $\mathcal{H}$. By part 1 this means $\operatorname{ran}(A + i) = \operatorname{ran}(A - i) = \mathcal{H}$, which is the condition of @thm:sadj-basic-criterion.
:::

So the deficiency subspaces are the orthogonal complements of the domain and of the range of $V$: $K_+ = D(V)^\perp$ and $K_- = (\operatorname{ran} V)^\perp$. The isometry $V$ fails to be unitary by the dimensions $n_+$ and $n_-$.

::: example ex:sadj-cayley-momentum (The Cayley transform of $A_0$)
For $A_\theta$ with $\theta = 0$, the eigenvector $e^{2\pi i k x}$ satisfies $V e^{2\pi i k x} = \frac{2\pi k - i}{2\pi k + i} e^{2\pi i k x}$. The unitary $V$ has the eigenvalue $-1$ for $k = 0$, and its eigenvalues accumulate at $1$ as $|k| \to \infty$ (@fig:sadj-cayley). The point $1$ itself is not an eigenvalue, as part 2 of @prop:sadj-cayley requires. For the minimal operator $\bar A_0$, $V$ is an isometry from $\{e^{-x}\}^\perp$ onto $\{e^{x}\}^\perp$, two subspaces of codimension $1$.
:::

::: figure fig:sadj-cayley {fig=n12-sadj-cayley width=0.85}
The Cayley map $t \mapsto \frac{t - i}{t + i}$ from the real line to the unit circle. The eigenvalues $2\pi k$ of the periodic momentum, $k = -3, \dots, 3$, go to the points $\frac{2\pi k - i}{2\pi k + i}$ of the circle; $0$ goes to $-1$, and large $|t|$ go near $1$.
:::

::: check chk:sadj-deficiency
1. What are the deficiency indices of a self-adjoint operator, and of $-\Delta$ on $C_c^\infty(\mathbb{R}^n)$?
2. Find $u_+$, $u_-$ and $x \in H^1_0(0, 1)$ with $1 = x + u_+ + u_-$ in von Neumann's formula for $\bar A_0$ on $(0, 1)$.
3. Compute the Cayley transform of the real number $t = 1$ and of $t = -1$.
:::
