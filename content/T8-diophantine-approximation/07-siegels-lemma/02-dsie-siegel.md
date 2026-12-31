---
title: Siegel's lemma with successive minima
---

The bound $(NA)^{M/(N-M)}$ of @lem:dgsc-siegel uses only the size of the coefficients. For the system of @ex:dgsc-two-equations it is $7.348$, but a solution of size $1$ exists. The integer solutions form a lattice, and Chapter 1 says how long its short vectors are.

In this section $1 \leq M < N$, and $A$ is an $M \times N$ matrix of integers of rank $M$. Let $V = \{x \in \mathbb{R}^N : Ax = 0\}$, a space of dimension $N - M$, and let $\Lambda = V \cap \mathbb{Z}^N$. We use the length $\lvert x\rvert_2 = (x_1^2 + \dots + x_N^2)^{1/2}$, and an isometry $V \to \mathbb{R}^{N-M}$ carries lattices over to $V$. If the columns of an $N \times r$ matrix $B$ are a basis of a lattice in a space of dimension $r$, then its covolume is $\sqrt{\det(B^{\mathsf T}B)}$.

## The covolume

The *minors* of $A$ are the $M \times M$ determinants of $M$ of its columns. Not all of them are zero.

::: proposition prop:dsie-kernel-lattice (The lattice of solutions) {lean="none: the pinned Mathlib has the covolume of a lattice that spans the space, and no Cauchy-Binet formula"}
Let $D$ be the greatest common divisor of the minors of $A$. Then $\Lambda$ is a lattice in $V$, and
$$ \operatorname{covol}(\Lambda) = \frac{\sqrt{\det(AA^{\mathsf T})}}D . $$ {#eq:dsie-covolume}
The number $\det(AA^{\mathsf T})$ is the sum of the squares of the minors.
:::

::: proof
The last sentence is the Cauchy-Binet formula (A2, @cor:wedge-cauchy-binet) for $A$ and $A^{\mathsf T}$.

By @thm:fab-smith (A3) there are matrices $P$ and $Q$ of integers with determinants $\pm1$ such that $PAQ = (\Delta \mid 0)$, where $\Delta$ is a diagonal $M \times M$ matrix with the entries $d_1, \dots, d_M > 0$. By @prop:fab-smith-minors, $d_1 \cdots d_M = D$. Let $Q_2$ be the matrix of the last $N - M$ columns of $Q$, and let $A'$ be the matrix of the first $M$ rows of $Q^{-1}$.

*A basis of $\Lambda$.* For $x \in \mathbb{Z}^N$ put $z = Q^{-1}x \in \mathbb{Z}^N$. Then $PAx = (\Delta \mid 0)z$. So $Ax = 0$ if and only if $z_1 = \dots = z_M = 0$, and this means that $x$ is an integer combination of the columns of $Q_2$. So these columns are a basis of $\Lambda$. They are $N - M$ independent vectors, so $\Lambda$ is a lattice in $V$.

*Two determinants.* We have $A = P^{-1}(\Delta \mid 0)Q^{-1} = P^{-1}\Delta A'$. Hence
$$ \det(AA^{\mathsf T}) = \det(\Delta)^2\det(A'A'^{\mathsf T}) = D^2\det(A'A'^{\mathsf T}) . $$ {#eq:dsie-divide}
It remains to show that $\det(A'A'^{\mathsf T}) = \det(Q_2^{\mathsf T}Q_2)$, since the right side is $\operatorname{covol}(\Lambda)^2$. Let $T = (A'^{\mathsf T} \mid Q_2)$, an $N \times N$ matrix, and let $A''$ be the matrix of the last $N - M$ rows of $Q^{-1}$. From $Q^{-1}Q = I$ we read off $A'Q_2 = 0$ and $A''Q_2 = I$. So
$$ Q^{-1}T = \begin{pmatrix} A'A'^{\mathsf T} & 0 \\ A''A'^{\mathsf T} & I \end{pmatrix}, \qquad T^{\mathsf T}T = \begin{pmatrix} A'A'^{\mathsf T} & 0 \\ 0 & Q_2^{\mathsf T}Q_2 \end{pmatrix} . $$
The first matrix gives $\det(T) = \pm\det(A'A'^{\mathsf T})$. The second one gives $\det(T)^2 = \det(A'A'^{\mathsf T})\det(Q_2^{\mathsf T}Q_2)$. As $\det(A'A'^{\mathsf T}) \neq 0$ by @eq:dsie-divide, the two determinants are equal.
:::

Why does $D$ appear? The equations $x + 2y + 3z = 0$ and $2x + 4y + 6z = 0$ have the same solutions. The second row has length $\sqrt{56}$ and $D = 2$, and the quotient is $\sqrt{14}$ for both. In @fig:dsie-kernel the cell of this lattice has the area $\sqrt{14} = 3.741\ldots$

::: figure fig:dsie-kernel {fig=t8-dsie-kernel width=0.8}
The integer solutions of $x + 2y + 3z = 0$ in their plane, drawn without distortion. The vectors $(1, 1, -1)$ and $(2, -1, 0)$ are a basis. The shaded cell has the area $\sqrt{3 \cdot 5 - 1} = \sqrt{14}$.
:::

## Many short solutions

Let $V_r$ be the volume of the unit ball of $\mathbb{R}^r$, and let
$$ c(N) = \max_{1 \leq r < N}\frac{2^r}{V_r} . $$ {#eq:dsie-cn}
For example $c(3) = \frac4\pi$ and $c(4) = \frac6\pi$.

::: theorem thm:dsie-siegel (Siegel's lemma for all solutions) {lean="none: Mathlib has only the bound for one solution, Int.Matrix.exists_ne_zero_int_vec_norm_le"}
Let $A$ be an $M \times N$ matrix of integers of rank $M < N$, and let $D$ be the greatest common divisor of its minors. The system $Ax = 0$ has $N - M$ linearly independent solutions $x_1, \dots, x_{N-M} \in \mathbb{Z}^N$ with
$$ \prod_{i=1}^{N-M}\lvert x_i\rvert_2 \leq c(N)\,\frac{\sqrt{\det(AA^{\mathsf T})}}D . $$ {#eq:dsie-siegel}
Since $\lvert x\rvert_\infty \leq \lvert x\rvert_2$, the same bound holds for the product of the $\lvert x_i\rvert_\infty$.
:::

::: proof
Let $r = N - M$, and identify $V$ with $\mathbb{R}^r$ by an isometry. Let $K$ be the unit ball. Its volume is $V_r$. By @prop:dgeo-minima-attained there are independent $x_1, \dots, x_r \in \Lambda$ with $\lvert x_i\rvert_2 = \lambda_i$, the successive minima of $K$. A ball is an ellipsoid, so part 2 of @thm:dgeo-second-theorem gives $\lambda_1 \cdots \lambda_rV_r \leq 2^r\operatorname{covol}(\Lambda)$. Now use @eq:dsie-covolume and $2^r/V_r \leq c(N)$.
:::

The constant $c(N)$ depends only on $N$. The smallest $x_i$ is at most the geometric mean of all of them, so there is a solution $x \neq 0$ with
$$ \lvert x\rvert_\infty \leq \Bigl(c(N)\sqrt{\det(AA^{\mathsf T})}/D\Bigr)^{1/(N-M)} . $$ {#eq:dsie-one-solution}
If all coefficients are at most $a$ in absolute value, then $\sqrt{\det(AA^{\mathsf T})} \leq (\sqrt N\,a)^M$, because the root is at most the product of the lengths of the $M$ rows, and each length is at most $\sqrt N\,a$. So for large $a$ the bound has the same power of $a$ as the simple lemma. The gain is in the other solutions, and in systems with a small covolume.

::: pitfall pit:dsie-not-a-basis (Independent solutions need not be a basis)
The vectors $x_i$ span $V$, but they need not generate $\Lambda$. In @ex:dgeo-not-a-basis no basis attains the minima. A basis needs a larger constant.
:::

::: example ex:dsie-kernel-six (The system of Section 5.3)
Let $A$ have the rows $(3, -7, 2, 9, -4, 1)$ and $(5, 1, -8, 2, 6, -3)$. Then
$$ AA^{\mathsf T} = \begin{pmatrix} 160 & -17 \\ -17 & 139 \end{pmatrix}, \qquad \det(AA^{\mathsf T}) = 21951 . $$
Two of the $15$ minors are $38$, from the columns $1, 2$, and $-39$, from the columns $1, 4$. So $D = 1$, and the covolume is $\sqrt{21951} = 148.158\ldots$ These four solutions are independent:
$$ \begin{aligned} b_1 &= (1, 1, 0, 0, -1, 0) , & b_2 &= (1, 0, 1, 0, 2, 3) , \\ b_3 &= (2, -2, 2, -2, 1, -2) , & b_4 &= (0, 2, 3, 2, 2, -2) . \end{aligned} $$
The matrix of their scalar products has the determinant $21951$. So $b_1, \dots, b_4$ are a basis of $\Lambda$. Their lengths $\sqrt3$, $\sqrt{15}$, $\sqrt{21}$ and $5$ are the four minima. Their product is $153.704\ldots$ The solutions span a space of dimension $r = 4$, so the proof of @thm:dsie-siegel allows the factor $\frac{2^4}{V_4} = \frac{32}{\pi^2}$ and the product $\frac{32}{\pi^2}\sqrt{21951} = 480.371\ldots$ In the sup norm the product is $1 \cdot 3 \cdot 2 \cdot 3 = 18$.
:::

The function `Kernel` in `examples/T8/auxiliary` finds such bases with the Euclidean algorithm, one equation after the other.

## The sharp form

For the sup norm the constant $c(N)$ can be replaced by $1$.

::: theorem thm:dsie-bombieri-vaaler (Bombieri and Vaaler) {lean="none: the pinned Mathlib has no volumes of slices of a cube and no successive minima"}
Let $A$ be an $M \times N$ matrix of integers of rank $M < N$, and let $D$ be the greatest common divisor of its minors. The system $Ax = 0$ has $N - M$ linearly independent solutions $x_i \in \mathbb{Z}^N$ with
$$ \prod_{i=1}^{N-M}\lvert x_i\rvert_\infty \leq \frac{\sqrt{\det(AA^{\mathsf T})}}D . $$ {#eq:dsie-bombieri-vaaler}
:::

This is the **Bombieri-Vaaler theorem** over $\mathbb{Q}$ [@bombierivaaler1983]. We state it without proof, and no later proof uses it. The proof takes the cube in place of the ball: the slice of the cube $\lvert x\rvert_\infty \leq 1$ by $V$ has at least the volume $2^{N-M}$. The constant $1$ is the best, as the equation $x_N = 0$ shows.

The theorem also holds over a number field $K$ of degree $d$. Let the $\lvert\cdot\rvert_v$ be the normalized absolute values of $K$, as in @def:dbak-height. For $x \in K^N$, $x \neq 0$, let $H(x) = \prod_v\max_j\lvert x_j\rvert_v^{1/d}$. The size of the matrix is
$$ H_2(A) = \Bigl(\prod_{v \nmid \infty}\max_J\lvert\det A_J\rvert_v \cdot \prod_{\sigma}\det\bigl(\sigma(A)\,\overline{\sigma(A)}^{\mathsf T}\bigr)^{1/2}\Bigr)^{1/d} . $$
Here $A_J$ runs over the $M \times M$ parts of $A$, and $\sigma$ over the embeddings of $K$ into $\mathbb{C}$. Then $Ax = 0$ has $N - M$ independent solutions in $\mathcal{O}_K^N$ with
$$ \prod_{i=1}^{N-M}H(x_i) \leq \lvert d_K\rvert^{(N-M)/(2d)}H_2(A) , $$ {#eq:dsie-bv-field}
where $d_K$ is the discriminant of $K$ [@bombierigubler2006, Section 2.9]. For $K = \mathbb{Q}$ this is @eq:dsie-bombieri-vaaler. The discriminant takes the place of the constant $c_K$ of @cor:dgsc-siegel-number-field. @exr:dsie-quadratic-siegel proves a weaker bound of this kind for real quadratic fields.

::: check chk:dsie-siegel
1. Find the covolume of the lattice of integer solutions of $6x + 10y + 15z = 0$, and of $6x + 10y = 0$ in $\mathbb{Z}^2$.
2. Compute $c(5)$, and say which $r$ gives the maximum.
3. Why does @thm:dsie-siegel need the hypothesis that $A$ has rank $M$?
:::
