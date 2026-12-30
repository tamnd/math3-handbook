---
title: Contractions inside unitaries
---

A matrix $A$ with $\lVert A \rVert \le 1$ is a [contraction]{.idx}. A unitary matrix is a contraction, and so is each corner of one: if $U$ is unitary and $A$ is its upper left $n \times n$ block, then $\lVert A \rVert \le \lVert U \rVert = 1$. This section proves the converse. Each contraction is a corner of a unitary matrix, and the powers of $A$ can be corners of the powers of one unitary matrix. Facts about unitary matrices, which are normal, then pass down to all contractions.

## The Halmos dilation

Let $A \in M_n$ be a contraction. For each $x$, $\langle x, (I - A^*A)x \rangle = \lVert x \rVert^2 - \lVert Ax \rVert^2 \ge 0$, so $I - A^*A$ is positive semidefinite. The same holds for $I - AA^*$, since $\lVert A^* \rVert = \lVert A \rVert$. By @thm:spec-square-root they have positive square roots
$$ D_A = (I - A^*A)^{1/2} , \qquad D_{A^*} = (I - AA^*)^{1/2} . $$

::: lemma lem:usim-defect (The two square roots and A) {lean="none: the lemma is not in Mathlib in this form"}
For a contraction $A \in M_n$, $AD_A = D_{A^*}A$ and $D_AA^* = A^*D_{A^*}$.
:::

::: proof
From $A(I - A^*A) = A - AA^*A = (I - AA^*)A$ we get $A(I - A^*A)^j = (I - AA^*)^jA$ for each $j$, and so $Ap(I - A^*A) = p(I - AA^*)A$ for each polynomial $p$. Let $F$ be the finite set of the eigenvalues of $I - A^*A$ and of $I - AA^*$, and let $p$ be a polynomial with $p(t) = \sqrt t$ for all $t \in F$. For a positive semidefinite $M = \sum_i \mu_i u_iu_i^*$ with all $\mu_i \in F$, the matrix $p(M) = \sum_i \sqrt{\mu_i}\, u_iu_i^*$ is positive semidefinite and squares to $M$. By the uniqueness in @thm:spec-square-root, $p(M) = M^{1/2}$. So $p(I - A^*A) = D_A$ and $p(I - AA^*) = D_{A^*}$, and the first identity follows. The second is the adjoint of the first.
:::

::: theorem thm:usim-halmos (Halmos dilation) {lean="none: the theorem is not in Mathlib"}
Let $A \in M_n$ be a contraction. Then
$$ U = \begin{pmatrix} A & D_{A^*} \\ D_A & -A^* \end{pmatrix} \in M_{2n} $$ {#eq:usim-halmos}
is unitary, and $A$ is its upper left $n \times n$ block.
:::

::: proof
The matrices $D_A$ and $D_{A^*}$ are Hermitian. So
$$ U^*U = \begin{pmatrix} A^* & D_A \\ D_{A^*} & -A \end{pmatrix} \begin{pmatrix} A & D_{A^*} \\ D_A & -A^* \end{pmatrix} = \begin{pmatrix} A^*A + D_A^2 & A^*D_{A^*} - D_AA^* \\ D_{A^*}A - AD_A & D_{A^*}^2 + AA^* \end{pmatrix} . $$
The diagonal blocks are $I$ by the definition of $D_A$ and $D_{A^*}$, and the other blocks are $0$ by @lem:usim-defect. So $U^*U = I$, and the square matrix $U$ is unitary.
:::

A unitary matrix $U \in M_m$ with $m \ge n$ whose upper left $n \times n$ block is $A$ is a **unitary dilation** of $A$. The matrix of @eq:usim-halmos is the Halmos dilation [@halmos1950b]. For a number the picture is plane geometry.

::: example ex:usim-halmos-number (The Halmos matrix of a number)
Let $A = \tfrac35$, a contraction in $M_1$. Then $D_A = D_{A^*} = (1 - \tfrac{9}{25})^{1/2} = \tfrac45$ and
$$ U = \begin{pmatrix} \tfrac35 & \tfrac45 \\ \tfrac45 & -\tfrac35 \end{pmatrix} . $$
This is the reflection of the plane in the line through $0$ at the angle $\alpha$ with $\cos 2\alpha = \tfrac35$. It takes $e_1$ to $(\tfrac35, \tfrac45)$, and the first coordinate of $Ue_1$ is the corner $\tfrac35$ (@fig:usim-dilation).
:::

::: figure fig:usim-dilation {fig=a17-usim-dilation width=0.9}
A contraction as a corner of a unitary matrix. (a) The blocks of the Halmos dilation, with the corner $A$ shaded. (b) For $A = \tfrac35$ the dilation is a reflection, and the corner is the first coordinate of $Ue_1$.
:::

The corner of $U^2$ is $A^2 + D_{A^*}D_A$, which is not $A^2$ in general. For the number $\tfrac35$ it is $\tfrac{9}{25} + \tfrac{16}{25} = 1$, since $U^2 = I$. A larger matrix repairs this.

::: theorem thm:usim-egervary (Egerváry dilation) {lean="none: the theorem is not in Mathlib"}
Let $A \in M_n$ be a contraction and $N \ge 1$. There is a unitary $U \in M_{(N+1)n}$ such that the upper left $n \times n$ block of $U^k$ is $A^k$ for $k = 0, 1, \dots, N$.
:::

::: proof
Write the vectors of $\mathbb{C}^{(N+1)n}$ as block columns $v = (v_0, v_1, \dots, v_N)$ with $v_j \in \mathbb{C}^n$. Define $U$ by
$$ (Uv)_0 = Av_0 + D_{A^*}v_N , \qquad (Uv)_1 = D_Av_0 - A^*v_N , \qquad (Uv)_j = v_{j-1} \quad (2 \le j \le N) . $$
For $N = 1$ this is the Halmos dilation. In general $U$ moves the blocks $v_1, \dots, v_{N-1}$ one place down, and it acts on the pair $(v_0, v_N)$ by the Halmos matrix of @eq:usim-halmos with the result in the places $0$ and $1$. Both parts keep the length, and their images lie in orthogonal blocks:
$$ \lVert Uv \rVert^2 = \lVert Av_0 + D_{A^*}v_N \rVert^2 + \lVert D_Av_0 - A^*v_N \rVert^2 + \sum_{j=1}^{N-1} \lVert v_j \rVert^2 = \lVert v \rVert^2 , $$
where the first two terms add up to $\lVert v_0 \rVert^2 + \lVert v_N \rVert^2$ by @thm:usim-halmos. A square matrix that keeps all lengths is unitary.

Now fix $x \in \mathbb{C}^n$ and let $v^{(k)} = U^k(x, 0, \dots, 0)$. We claim that for $0 \le k \le N$,
$$ v^{(k)} = \bigl( A^kx, \ D_AA^{k-1}x, \ D_AA^{k-2}x, \ \dots, \ D_Ax, \ 0, \dots, 0 \bigr) , $$
with $D_AA^{k-j}x$ in the place $j$ for $1 \le j \le k$ and $0$ in the places $j > k$. For $k = 0$ this is the definition. If it holds for some $k < N$, then $v^{(k)}_N = 0$, so $(Uv^{(k)})_0 = A^{k+1}x$ and $(Uv^{(k)})_1 = D_AA^kx$, and the other blocks move down one place. This is the claim for $k + 1$. The block $0$ of $v^{(k)}$ is $A^kx$, so the upper left block of $U^k$ is $A^k$.
:::

The proof shows why $N$ matters. At $k = N + 1$ the block $v^{(N)}_N = D_Ax$ comes back into the place $0$, and the corner of $U^{N+1}$ is $A^{N+1} + D_{A^*}D_A$. Egerváry gave this construction in 1954 [@egervary1954].

## Von Neumann's inequality

::: theorem thm:usim-von-neumann (Von Neumann's inequality) {lean="none: the theorem is not in Mathlib"}
Let $A \in M_n$ be a contraction and $p$ a polynomial with complex coefficients. Then
$$ \lVert p(A) \rVert \le \max_{|z| \le 1} |p(z)| . $$
:::

::: proof
If $p$ is constant, both sides are $|p(0)|$. Otherwise let $N = \deg p$ and take $U$ from @thm:usim-egervary. Let $E$ be the $(N+1)n \times n$ matrix whose upper block is $I$ and whose other blocks are $0$. Then $E^*ME$ is the upper left block of $M$, and $E^*U^kE = A^k$ for $0 \le k \le N$. By linearity, $p(A) = E^*p(U)E$. Since $E^*E = I$, we get $\lVert E^*p(U)E \rVert \le \lVert p(U) \rVert$.

The unitary $U$ is normal, so $U = VDV^*$ with $V$ unitary and $D$ diagonal. The diagonal entries $\mu_i$ of $D$ satisfy $|\mu_i| = 1$, since $U$ keeps lengths. Then $p(U) = Vp(D)V^*$ is normal with the eigenvalues $p(\mu_i)$. By @prop:spec-normal-norm,
$$ \lVert p(A) \rVert \le \lVert p(U) \rVert = \max_i |p(\mu_i)| \le \max_{|z| = 1} |p(z)| \le \max_{|z| \le 1} |p(z)| . $$
:::

The result is **von Neumann's inequality**. Von Neumann proved it for contractions on every Hilbert space [@vonneumann1951b], and the proof above with Egerváry's matrix is the finite form. The inequality says that the closed unit disc is a *spectral set* for each contraction: a polynomial that is small on the disc is small at $A$. For $A = N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $p(z) = 1 + z$,
$$ \lVert I + N \rVert = \frac{1 + \sqrt 5}{2} \approx 1.618 \le 2 = \max_{|z| \le 1} |1 + z| . $$
The constant $1$ in front of the maximum needs $\lVert A \rVert \le 1$. For $\begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$ the inequality fails (@exr:usim-von-neumann-fails).

## Averages of unitaries

::: proposition prop:usim-average (A contraction is an average of two unitaries) {lean="none: the theorem is not in Mathlib"}
Each contraction $A \in M_n$ is $\tfrac12(U_+ + U_-)$ for two unitary matrices $U_+, U_- \in M_n$.
:::

::: proof
By @cor:spec-svd, $A = V\Sigma W^*$ with $V, W$ unitary and $\Sigma = \operatorname{diag}(\sigma_1, \dots, \sigma_n)$. Here $0 \le \sigma_i \le \sigma_1 = \lVert A \rVert \le 1$ (@prop:man-norm-formulas). Put
$$ U_\pm = V\bigl( \Sigma \pm i(I - \Sigma^2)^{1/2} \bigr)W^* . $$
The middle factor is diagonal with the entries $\sigma_i \pm i(1 - \sigma_i^2)^{1/2}$, of size $1$. So it is unitary, and so is $U_\pm$. The average of $U_+$ and $U_-$ is $V\Sigma W^* = A$.
:::

For $n = 1$ this is the plane fact of @fig:usim-average. Conversely, an average of unitaries has norm at most $1$. So the contractions are exactly the convex combinations of unitary matrices.

::: figure fig:usim-average {fig=a17-usim-average width=0.5}
A number $a$ with $|a| \le 1$ is the midpoint of a chord of the unit circle: the chord through $a$ at right angles to the radius. Its ends are $u_\pm = e^{i\varphi}\bigl( r \pm i(1 - r^2)^{1/2} \bigr)$ for $a = re^{i\varphi}$.
:::

Two more unitary matrices with given blocks are useful later, in the study of convex functions of matrices.

::: proposition prop:usim-complete-isometry (Unitary matrices with given blocks) {lean="none: the theorem is not in Mathlib"}
Let $A_1, \dots, A_m \in M_n$ satisfy $\sum_{i=1}^m A_i^*A_i = I$. Then there is a unitary $U \in M_{mn}$ whose first block column is $(A_1, A_2, \dots, A_m)$. Also, for all $A, B \in M_n$, the unitary
$$ Q = \frac{1}{\sqrt 2} \begin{pmatrix} I & I \\ I & -I \end{pmatrix} \quad \text{gives} \quad Q^* \begin{pmatrix} A & 0 \\ 0 & B \end{pmatrix} Q = \frac12 \begin{pmatrix} A + B & A - B \\ A - B & A + B \end{pmatrix} . $$
:::

::: proof
Let $V \in \mathbb{C}^{mn \times n}$ be the block column with the blocks $A_1, \dots, A_m$. Then $V^*V = \sum_i A_i^*A_i = I$, so the $n$ columns of $V$ are orthonormal. Extend them to an orthonormal basis of $\mathbb{C}^{mn}$ by @alg:cip-gram-schmidt, applied to the columns of $V$ followed by the standard basis. The matrix $U$ with the columns of $V$ first and the new vectors after them is unitary. For the second part, $Q^* = Q$ and $Q^2 = I$, and the product follows by block multiplication.
:::

## A question of Crouzeix

Von Neumann's inequality compares $p(A)$ with $p$ on the disc. Crouzeix asked for a bound with $W(A)$ in place of the disc: is there a constant $C$ such that
$$ \lVert p(A) \rVert \le C \max_{z \in W(A)} |p(z)| $$ {#eq:usim-crouzeix}
for all $n$, all $A \in M_n$ and all polynomials $p$? The nilpotent $N$ with $p(z) = z$ shows that $C \ge 2$ (@exr:usim-crouzeix-two). Crouzeix and Palencia proved @eq:usim-crouzeix with $C = 1 + \sqrt 2$ [@crouzeixpalencia2017]. Crouzeix conjectured that $C = 2$ is enough. In August 2026 Lorist and Schwenninger posted a preprint that claims a proof with $C = 2$ [@lorist2026]; it has not been refereed. On 23 September 2026 OpenAI posted a manuscript that claims the constant $2$ for every bounded operator and for polynomials with matrix coefficients [@openai2026crouzeix]; it has not been refereed either.

::: check chk:usim-dilations
1. Write down the Halmos dilation of the number $A = 0$ and of $A = 1$.
2. Let $A = \tfrac12 I_2$. Find two unitary matrices with the average $A$.
3. Check von Neumann's inequality for $A = \tfrac12$ and $p(z) = z^2 - z$.
:::
