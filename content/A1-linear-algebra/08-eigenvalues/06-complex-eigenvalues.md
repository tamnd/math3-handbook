---
title: Complex eigenvalues
---

The rotation $Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ turns every vector of the plane by $90^\circ$, so no real vector keeps its direction. Its characteristic polynomial is $p_Q(\lambda) = \lambda^2 + 1$, with no real roots. But $\lambda^2 + 1$ has the two [complex]{.idx} roots $i$ and $-i$. Try $\lambda = i$ with complex vectors:
$$ Q\begin{bmatrix} 1 \\ -i \end{bmatrix} = \begin{bmatrix} i \\ 1 \end{bmatrix} = i\begin{bmatrix} 1 \\ -i \end{bmatrix} . $$
So $(1, -i)$ is an eigenvector of $Q$ for the eigenvalue $i$, in the space $\mathbb{C}^2$ of pairs of complex numbers. This section shows that complex eigenvalues are always available, and that they describe rotation.

## Complex vectors and matrices

The methods of Chapters 2 to 7 use only the four operations of arithmetic on the entries. They work with complex numbers in place of real ones. The space $\mathbb{C}^n$ is the set of lists of $n$ complex numbers, with complex [[scalar-multiple|scalar multiples]], and a complex matrix multiplies such vectors by the same rule as before. Elimination, rank, null spaces, inverses and determinants all work the same way, and so do the theorems about them. In the words of Chapter 4, $\mathbb{C}$ is a [[field]], and the linear algebra of the earlier chapters holds over every field.

So @def:eigenvector and @def:eigenvalue make sense for a complex $n \times n$ matrix $A$, with eigenvectors in $\mathbb{C}^n$ and eigenvalues in $\mathbb{C}$. @thm:eigenvalue-root holds with the same proof. A real matrix is a complex matrix whose entries happen to be real. Its complex eigenvalues are all the complex roots of $p_A$, and the real ones among them are the eigenvalues of the earlier sections.

The [fundamental theorem of algebra]{.idx} (@thm:fta-fundamental) says that each polynomial of degree $n \ge 1$ with complex coefficients is a product of $n$ factors of degree one (@cor:fta-linear-factors). For $p_A$, which has the leading coefficient 1,
$$ p_A(\lambda) = (\lambda - \lambda_1)(\lambda - \lambda_2) \cdots (\lambda - \lambda_n) $$ {#eq:eig-factor-complex}
for complex numbers $\lambda_1, \dots, \lambda_n$, listed with their algebraic multiplicities. So each $n \times n$ matrix has exactly $n$ complex eigenvalues, counted with multiplicity. The next theorem extends the checks of @ex:eig-three-by-three.

::: theorem thm:trace-det-eigenvalues (Trace and determinant from the eigenvalues)
Let $A$ be an $n \times n$ matrix with the complex eigenvalues $\lambda_1, \dots, \lambda_n$, listed with their algebraic multiplicities. Then
$$ \lambda_1 + \lambda_2 + \dots + \lambda_n = \operatorname{tr} A \qquad\text{and}\qquad \lambda_1\lambda_2 \cdots \lambda_n = \det A . $$ {#eq:eig-trace-det}
:::

::: proof
Multiply out the product @eq:eig-factor-complex. The term with $\lambda^{n-1}$ comes from choosing $\lambda$ in $n - 1$ brackets and $-\lambda_j$ in the remaining one, so its coefficient is $-(\lambda_1 + \dots + \lambda_n)$. The constant term comes from choosing $-\lambda_j$ in every bracket, so it is $(-1)^n\lambda_1 \cdots \lambda_n$. These are the formulas of Vieta (@thm:fta-vieta). By @prop:eig-charpoly-coefficients, whose proof works for complex matrices too, the same coefficients are $-\operatorname{tr} A$ and $(-1)^n\det A$. Compare.
:::

::: lean thm:trace-det-eigenvalues
:::

For the rotation $Q$, the eigenvalues $i$ and $-i$ add up to $0 = \operatorname{tr} Q$ and multiply to $1 = \det Q$.

## Conjugate pairs

The [conjugate]{.idx} of a complex vector $\mathbf{v}$ is the vector $\bar{\mathbf{v}}$ of the conjugates of its entries. For a real matrix $A$, the rules $\overline{zw} = \bar{z}\bar{w}$ and $\overline{z + w} = \bar{z} + \bar{w}$ give $\overline{A\mathbf{v}} = A\bar{\mathbf{v}}$.

::: proposition prop:eig-conjugate (Conjugate pairs)
Let $A$ be a real $n \times n$ matrix. If $A\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \neq \mathbf{0}$, then $A\bar{\mathbf{v}} = \bar{\lambda}\bar{\mathbf{v}}$. So the non-real eigenvalues of $A$ come in pairs $\lambda, \bar{\lambda}$, with conjugate eigenvectors.
:::

::: proof
Take the conjugate of both sides of $A\mathbf{v} = \lambda\mathbf{v}$. The left side gives $\overline{A\mathbf{v}} = A\bar{\mathbf{v}}$ because $A$ is real. The right side gives $\bar{\lambda}\bar{\mathbf{v}}$. And $\bar{\mathbf{v}} \neq \mathbf{0}$.
:::

::: lean prop:eig-conjugate
:::

By @thm:fta-conjugate-roots the pairs also have the same algebraic multiplicity. A real $3 \times 3$ matrix has either three real eigenvalues or one real eigenvalue and one conjugate pair. In both cases it has at least one real eigenvalue, so it has a real eigenvector. A real map of space always has an axis that it keeps, and a rotation of space turns about such an axis.

## Rotation and scaling

The complex eigenvalues of a real $2 \times 2$ matrix have a picture. Start with the matrices
$$ C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} = r\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} , $$ {#eq:eig-rotation-scaling}
where $r = \sqrt{a^2 + b^2}$ and $(a, b) = (r\cos\theta, r\sin\theta)$. The matrix $C$ turns each vector by the angle $\theta$ and multiplies its length by $r$. It is a [rotation-scaling matrix]{.idx}. Its trace is $2a$ and its determinant is $a^2 + b^2$, so $p_C(\lambda) = \lambda^2 - 2a\lambda + a^2 + b^2$, with the roots $\lambda = a \pm bi$. The [modulus]{.idx} of each eigenvalue is $r$, the factor of scaling, and its [argument]{.idx} is $\pm\theta$, the angle of the rotation. If you identify the vector $(x, y)$ with the complex number $x + iy$, then $C$ is the multiplication by $a + bi$.

The next proposition shows that every real $2 \times 2$ matrix with non-real eigenvalues is a rotation-scaling matrix in a suitable basis.

::: proposition prop:eig-real-form (The real form)
Let $A$ be a real $2 \times 2$ matrix with an eigenvalue $\lambda = a - bi$, where $a, b$ are real and $b \neq 0$. Let $\mathbf{v} = \mathbf{x} + i\mathbf{y}$ be an eigenvector for $\lambda$, with $\mathbf{x}, \mathbf{y}$ in $\mathbb{R}^2$. Then the real matrix $P = [\mathbf{x} \; \mathbf{y}]$ is invertible, and
$$ A = PCP^{-1} , \qquad C = \begin{bmatrix} a & -b \\ b & a \end{bmatrix} . $$
:::

::: proof
Expand $A\mathbf{v} = \lambda\mathbf{v}$ into real and imaginary parts:
$$ A\mathbf{x} + iA\mathbf{y} = (a - bi)(\mathbf{x} + i\mathbf{y}) = (a\mathbf{x} + b\mathbf{y}) + i(-b\mathbf{x} + a\mathbf{y}) . $$
Since $A\mathbf{x}$ and $A\mathbf{y}$ are real, $A\mathbf{x} = a\mathbf{x} + b\mathbf{y}$ and $A\mathbf{y} = -b\mathbf{x} + a\mathbf{y}$. The columns of $PC$ are $a\mathbf{x} + b\mathbf{y}$ and $-b\mathbf{x} + a\mathbf{y}$, so $AP = PC$.

It remains to show that $\mathbf{x}$ and $\mathbf{y}$ are independent. Suppose not. Then both are multiples of one real vector $\mathbf{u} \neq \mathbf{0}$, say $\mathbf{x} = s\mathbf{u}$ and $\mathbf{y} = t\mathbf{u}$, and $\mathbf{v} = (s + it)\mathbf{u}$ with $s + it \neq 0$. Divide $A\mathbf{v} = \lambda\mathbf{v}$ by $s + it$ to get $A\mathbf{u} = \lambda\mathbf{u}$. The left side is real. The imaginary part of the right side is $-b\mathbf{u} \neq \mathbf{0}$. This is a contradiction, so $P$ is invertible and $A = PCP^{-1}$.
:::

::: lean prop:eig-real-form
:::

::: example ex:eig-real-form (A spiral)
Let $A = \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix}$. Its trace is 2 and its determinant is $-3 + 8 = 5$, so $p_A(\lambda) = \lambda^2 - 2\lambda + 5$ and $\lambda = 1 \pm 2i$. For $\lambda = 1 - 2i$,
$$ A - \lambda I = \begin{bmatrix} 2 + 2i & -2 \\ 4 & -2 + 2i \end{bmatrix} . $$
The first row gives $(2 + 2i)v_1 = 2v_2$, so $\mathbf{v} = (1, 1 + i)$. The second row agrees: $4 + (-2 + 2i)(1 + i) = 4 - 4 = 0$. So $\mathbf{x} = (1, 1)$ and $\mathbf{y} = (0, 1)$, and with $a = 1$, $b = 2$,
$$ \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} 1 & -2 \\ 2 & 1 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ -1 & 1 \end{bmatrix} . $$
Check $AP = PC$: both sides are $\begin{bmatrix} 1 & -2 \\ 3 & -1 \end{bmatrix}$. In the basis $\mathbf{x}, \mathbf{y}$ the matrix $A$ turns by $\theta = \arctan 2 \approx 63.4^\circ$ and stretches by $r = |1 + 2i| = \sqrt{5}$. In the usual basis the circles of this rotation become ellipses, and the points $A^k\mathbf{x}_0$ move along a spiral. @fig:rotation-scaling uses the matrix $0.42A$, with $r = 0.42\sqrt{5} \approx 0.94 < 1$, so the spiral winds inward.
:::

::: figure fig:rotation-scaling {fig=a1-rotation-scaling}
The points $\mathbf{x}_k = (0.42A)^k\mathbf{x}_0$ for $A = \begin{bmatrix} 3 & -2 \\ 4 & -1 \end{bmatrix}$, $\mathbf{x}_0 = (1, 0)$ and $k = 0, \dots, 30$. (a) In the usual coordinates the points turn on a sequence of shrinking ellipses. (b) In the coordinates of the basis $\mathbf{x} = (1, 1)$, $\mathbf{y} = (0, 1)$ the same points turn by $63.4^\circ$ at each step on shrinking circles, with the factor $0.94$.
:::

::: pitfall pit:eig-complex-not-none
"No real eigenvalues" does not mean "no eigenvalues". Every square matrix has complex eigenvalues. A real matrix without real eigenvalues has no real eigenvectors, and its action mixes a rotation into every direction.
:::

::: pitfall pit:eig-real-form-order
In @prop:eig-real-form the sign matters. If you take the eigenvector for $a + bi$ instead of $a - bi$, the same construction gives $C$ with $b$ replaced by $-b$, a rotation by $-\theta$. Both answers are correct for their own basis, but you must not mix the eigenvalue of one with the eigenvector of the other.
:::

::: check chk:eig-complex
1. Find the complex eigenvalues of $\begin{bmatrix} 1 & -1 \\ 1 & 1 \end{bmatrix}$, their modulus and their argument.
2. A real $3 \times 3$ matrix has the eigenvalues $2$ and $1 + i$. Find its third eigenvalue, its trace and its determinant.
3. Explain why a real $2 \times 2$ matrix with $\det A < 0$ has two real eigenvalues.
:::
