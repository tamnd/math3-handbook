---
title: Sylvester's law of inertia
---

## The signature

Over $\mathbb{R}$, @thm:form-orthogonal-basis gives every symmetric form a diagonal matrix $\operatorname{diag}(d_1, \dots, d_n)$. Dividing $v_k$ by $\sqrt{|d_k|}$ for each $d_k \neq 0$ makes every entry $1$, $-1$ or $0$. Different orthogonal bases give different numbers $d_k$, as @fig:form-congruence showed. Sylvester's law says that the number of each sign is the same in every orthogonal basis.

::: definition def:form-signature (Signature)
Let $B$ be a symmetric bilinear form on a real space of dimension $n$, with a diagonal matrix $\operatorname{diag}(d_1, \dots, d_n)$ in some orthogonal basis. Let $n_+$, $n_-$ and $n_0$ count the positive, the negative and the zero numbers $d_k$. The pair $(n_+, n_-)$ is the **signature** of $B$, and of its quadratic form and its matrix.
:::

::: lean def:form-signature
:::

The definition makes sense only after the next theorem.

::: theorem thm:form-sylvester (Sylvester's law of inertia)
Let $Q$ be a quadratic form on a real space $V$ of dimension $n$, and let $v_1, \dots, v_n$ be an orthogonal basis with $Q(v_k) = d_k$. Then $n_+$ is the largest dimension of a subspace $U$ with $Q(u) > 0$ for every $u \neq 0$ in $U$. In the same way $n_-$ is the largest dimension of a subspace on which $Q$ is negative definite, and $n_0 = \dim \operatorname{rad} B$. So the three numbers do not depend on the orthogonal basis.
:::

::: proof
Order the basis so that $d_1, \dots, d_p > 0$ and $d_{p+1}, \dots, d_n \le 0$. For $u = \sum_k x_kv_k$ we have $Q(u) = \sum_k d_kx_k^2$. On $U = \operatorname{span}(v_1, \dots, v_p)$ this is positive for $u \neq 0$, so the largest dimension is at least $p$. Now let $W$ be a subspace on which $Q$ is positive definite, and let $N = \operatorname{span}(v_{p+1}, \dots, v_n)$. Each $u$ in $N$ has $Q(u) = \sum_{k > p} d_kx_k^2 \le 0$. So $W \cap N = 0$, and
$$ \dim W \le n - \dim N = p . $$
This proves the claim for $n_+$. Apply it to $-Q$ to get $n_-$. In an orthogonal basis the radical is spanned by the $v_k$ with $d_k = 0$, so $n_0 = \dim \operatorname{rad} B$.
:::

::: lean thm:form-sylvester
:::

@fig:form-sylvester shows two orthogonal bases for $x^2 - y^2$. Each has one vector with $Q > 0$ and one with $Q < 0$.

::: figure fig:form-sylvester {fig=a2-form-sylvester width=0.6}
The regions $Q > 0$ (coloured) and $Q < 0$ (grey) of $Q(x, y) = x^2 - y^2$, split by the isotropic lines $y = \pm x$. Black: the standard basis. Coloured: the basis $w_1 = (2, 1)$, $w_2 = (1, 2)$, which is orthogonal for $B$, with $Q(w_1) = 3$ and $Q(w_2) = -3$. The two vectors are mirror images in the line $y = x$. Every orthogonal basis has one vector in each region.
:::

::: theorem thm:form-real-classification (Real symmetric matrices up to congruence) {lean="none: Mathlib has the equivalence of a real quadratic form with a sum of squares with weights 1, minus 1 and 0, but not the matrix form up to congruence"}
Every real symmetric matrix $A$ is congruent to exactly one matrix of the form
$$ \begin{pmatrix} I_{n_+} & & \\ & -I_{n_-} & \\ & & 0 \end{pmatrix} . $$
So two real symmetric $n \times n$ matrices are congruent exactly when they have the same signature. The rank is $n_+ + n_-$.
:::

::: proof
@thm:form-orthogonal-basis and the scaling above give one such matrix. Two such matrices with different signatures are not congruent by @thm:form-sylvester. Congruence is an equivalence relation, so two matrices with the same signature are congruent to the same normal form, and so to each other.
:::

So the real symmetric $n \times n$ matrices fall into $(n + 1)(n + 2)/2$ classes, one for each pair $(n_+, n_-)$ with $n_+ + n_- \le n$. @fig:form-signature-table shows the 10 classes for $n = 3$.

::: figure fig:form-signature-table {fig=a2-form-signature-table width=0.7}
The classes of real quadratic forms in three variables, one dot at the point $(n_+, n_-)$ for each signature. The dots on one diagonal line have the same rank $n_+ + n_-$. Coloured: the four nondegenerate classes, of rank 3. The label of each dot is a form of that class, such as $x^2 + y^2 - z^2$ for $(2, 1)$.
:::

## Three ways to compute the signature

The spectral theorem gives the first way. A real symmetric $A$ is $A = ODO^{\mathsf T}$ with $O$ orthogonal and $D$ the diagonal of the eigenvalues (@thm:spectral-real). Since $O^{\mathsf T} = O^{-1}$, this is also a congruence. So $n_+$ and $n_-$ count the positive and the negative eigenvalues, each as often as its multiplicity. The matrix of @ex:form-elimination has the eigenvalues $-0.516$, $0.171$ and $11.34$, so its signature is $(2, 1)$. The pivots $1$, $-3$ and $\frac13$ give the same answer, with far less work. This is the second way, and it needs no square roots and no iteration. Exact arithmetic over $\mathbb{Q}$ gives the exact signature of a matrix with rational entries.

The Go function `Inertia` runs @alg:form-inertia over $\mathbb{Q}$ and counts the signs of the pivots. The tests compare the counts with the signs of the eigenvalues from the Jacobi method of Chapter 9, for random integer matrices up to order 12.

The third way uses the leading principal minors $D_k = \det A_k$ of the upper left $k \times k$ blocks. If every $D_k \neq 0$, no repair is needed, the pivots are $d_k = D_k/D_{k-1}$ with $D_0 = 1$, and $n_-$ is the number of sign changes in the sequence $1, D_1, \dots, D_n$ (@exr:form-jacobi-minors). With all $D_k > 0$ this is the test for positive definite matrices of A1 (@thm:positive-definite-tests). For $A = \begin{pmatrix} a & 1 \\ 1 & c \end{pmatrix}$ the minors are $a$ and $ac - 1$, and @fig:form-signature-regions shows the three regions that they give.

::: figure fig:form-signature-regions {fig=a2-form-signature-regions width=0.6}
The signature of $ax^2 + 2xy + cy^2$, with matrix $\begin{pmatrix} a & 1 \\ 1 & c \end{pmatrix}$, as a function of $a$ and $c$. Coloured: $(2, 0)$, positive definite. Dark grey: $(0, 2)$, negative definite. White: $(1, 1)$. On the hyperbola $ac = 1$ (black) the form is degenerate, with the signature $(1, 0)$ on the right branch and $(0, 1)$ on the left branch.
:::

@fig:form-signature-regions shows that the signature is constant on regions of matrices and changes only where the determinant is zero. Small changes in the entries of a nondegenerate form do not change its signature (@exr:form-signature-stable).

::: check chk:form-inertia
Find the signature of $Q(x) = x_1^2 + 4x_1x_2 + x_2^2 + 2x_3^2$ by symmetric elimination, and check it with the eigenvalues.
:::
