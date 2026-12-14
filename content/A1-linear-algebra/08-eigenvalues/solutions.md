---
title: Solutions
---

## Check yourself

::: answer chk:eig-eigenvectors
1. Yes. $\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}(1, -1) = (2, -2) = 2(1, -1)$, so the eigenvalue is 2.
2. By @prop:eig-powers, $A^4\mathbf{v} = 3^4\mathbf{v} = 81\mathbf{v}$ and $(A - 5I)\mathbf{v} = (3 - 5)\mathbf{v} = -2\mathbf{v}$.
3. The reflection keeps each vector of the $x$-axis, so $(1, 0)$ is an eigenvector for 1. It reverses each vector of the $y$-axis, so $(0, 1)$ is an eigenvector for $-1$. The matrix is $\begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$.
:::

::: answer chk:eig-charpoly
1. The trace is 3 and the determinant is $2 - 6 = -4$, so $p(\lambda) = \lambda^2 - 3\lambda - 4 = (\lambda - 4)(\lambda + 1)$. The eigenvalues are 4 and $-1$.
2. The trace is $1 + 1 + 3 = 5$ and the determinant is $1 \cdot 1 \cdot 3 = 3$, by @thm:trace-det-eigenvalues.
3. The matrix is upper triangular, so by @prop:eig-triangular its eigenvalues are 2, $-1$ and 5.
:::

::: answer chk:eig-eigenspaces
1. For $5I$, the matrix $5I - 5I = 0$ has rank 0, so $E_5 = \mathbb{R}^2$. For $\begin{bmatrix} 5 & 1 \\ 0 & 5 \end{bmatrix}$, the matrix $A - 5I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has rank 1, and $E_5$ is the $x$-axis.
2. No. By @prop:eig-union-independent the dimensions of the eigenspaces add up to at most 3, and $2 + 2 + 2 = 6$.
3. No. If $A(\mathbf{u} + \mathbf{v}) = \mu(\mathbf{u} + \mathbf{v})$, then $2\mathbf{u} + 7\mathbf{v} = \mu\mathbf{u} + \mu\mathbf{v}$, so $(2 - \mu)\mathbf{u} + (7 - \mu)\mathbf{v} = \mathbf{0}$. By @thm:eigenvectors-independent both coefficients are 0, so $\mu = 2$ and $\mu = 7$, which is impossible.
:::

::: answer chk:eig-diagonalization
1. The eigenvalues are 1 and 3. For 1, $A - I = \begin{bmatrix} 0 & 2 \\ 0 & 2 \end{bmatrix}$ gives $(1, 0)$. For 3, $A - 3I = \begin{bmatrix} -2 & 2 \\ 0 & 0 \end{bmatrix}$ gives $(1, 1)$. So $P = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $D = \begin{bmatrix} 1 & 0 \\ 0 & 3 \end{bmatrix}$. Check: $AP = \begin{bmatrix} 1 & 3 \\ 0 & 3 \end{bmatrix} = PD$.
2. Yes. It has three distinct eigenvalues, so @cor:distinct-eigenvalues applies.
3. $A^2 = PD^2P^{-1} = PIP^{-1} = I$.
:::

::: answer chk:eig-multiplicities
1. The only eigenvalue is 3, with the algebraic multiplicity 3. The matrix $A - 3I$ has the single nonzero row $(0, 1, 0)$, so its rank is 1 and the geometric multiplicity is 2. Since $2 < 3$, the matrix is not diagonalizable.
2. By @thm:multiplicity-bound it is 1 or 2.
3. For every $b$. The eigenvalues 1 and 4 are distinct, so @cor:distinct-eigenvalues applies.
:::

::: answer chk:eig-complex
1. The trace is 2 and the determinant is 2, so $\lambda^2 - 2\lambda + 2 = 0$ and $\lambda = 1 \pm i$. The modulus is $\sqrt{2}$, and the arguments are $\pm 45^\circ$. The matrix is $\sqrt{2}$ times the rotation by $45^\circ$.
2. The third eigenvalue is $1 - i$ by @prop:eig-conjugate. The trace is $2 + (1 + i) + (1 - i) = 4$ and the determinant is $2(1 + i)(1 - i) = 4$.
3. If the eigenvalues were not real, they would be a pair $\lambda, \bar{\lambda}$ with the product $\lambda\bar{\lambda} = |\lambda|^2 \ge 0$. But the product is $\det A < 0$. So they are real, and since their product is negative, one is positive and one is negative.
:::

::: answer chk:eig-recurrences
1. With $\mathbf{u}_k = (a_{k+1}, a_k)$, $A = \begin{bmatrix} 3 & -2 \\ 1 & 0 \end{bmatrix}$ and $p_A(\lambda) = \lambda^2 - 3\lambda + 2 = (\lambda - 1)(\lambda - 2)$. The eigenvalues are 1 and 2.
2. $a_k = c_1 + c_2 2^k$ with $c_1 + c_2 = 1$ and $c_1 + 2c_2 = 3$. So $c_2 = 2$, $c_1 = -1$ and $a_k = 2^{k+1} - 1$. Check: $a_2 = 3 \cdot 3 - 2 \cdot 1 = 7 = 2^3 - 1$.
3. The recurrence is the Fibonacci rule, with the same matrix $F$, so the growth is decided by $\varphi \approx 1.618$. In fact $L_k = \varphi^k + \psi^k$.
:::

::: answer chk:eig-power
1. $A\mathbf{x}_0 = (2, 1)$, scaled to $(1, 0.5)$. Then $A\mathbf{x}_1 = (2, 0.5)$, scaled to $(1, 0.25)$. The method finds the eigenvalue 2 with the eigenvector $(1, 0)$, and the second entry halves at each step, with the ratio $1/2$.
2. The ratio is $9/10$, and $0.9^k = 10^{-3}$ for $k = 3/\log_{10}(10/9) \approx 66$ steps.
3. A number near 2 but not equal to 2, such as $\sigma = 1.9$. The value $\sigma = 2$ itself makes $B - 2I$ singular, and the system of step 3 has no unique solution. With $\sigma = 1.9$ the distances to the eigenvalues 1, 2, 4 are 0.9, 0.1 and 2.1, and the ratio is $0.1/0.9 \approx 0.11$.
:::

## Exercises

::: solution exr:eig-find-two
1. $p(\lambda) = \lambda^2 - 4\lambda + 3 = (\lambda - 3)(\lambda - 1)$. For 3: $(1, 1)$. For 1: $(1, -1)$. The sum is $4 = \operatorname{tr} A$ and the product is $3 = \det A$.
2. $p(\lambda) = \lambda^2 - 3\lambda + 2 = (\lambda - 1)(\lambda - 2)$. For 1: $A - I = \begin{bmatrix} 4 & -2 \\ 6 & -3 \end{bmatrix}$ gives $(1, 2)$, and $A(1, 2) = (1, 2)$. For 2: $A - 2I = \begin{bmatrix} 3 & -2 \\ 6 & -4 \end{bmatrix}$ gives $(2, 3)$, and $A(2, 3) = (4, 6)$. The sum is 3 and the product is 2.
3. $p(\lambda) = \lambda^2 - 3\lambda + 2$ again, with the eigenvalues 1 and 2. For 1: $(1, 1)$, and $A(1, 1) = (1, 1)$. For 2: $(1, 2)$, and $A(1, 2) = (2, 4)$.
:::

::: solution exr:eig-test-vectors
$A(1, 1, 0) = (3, 3, 0)$, so $(1, 1, 0)$ is an eigenvector for 3. $A(1, -1, 0) = (-1, 1, 0)$, an eigenvector for $-1$. $A(0, 0, 1) = (0, 0, 3)$, an eigenvector for 3. $A(1, 0, 0) = (1, 2, 0)$ is not a multiple of $(1, 0, 0)$, so it is not an eigenvector. The matrix $A - 3I = \begin{bmatrix} -2 & 2 & 0 \\ 2 & -2 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ has rank 1, so $E_3$ has dimension 2, with the basis $(1, 1, 0)$, $(0, 0, 1)$.
:::

::: solution exr:eig-charpoly-three
1. The matrix is triangular, so $p(\lambda) = (\lambda - 1)(\lambda - 4)(\lambda - 6)$ and the eigenvalues are 1, 4 and 6.
2. The trace is 6. The principal minors of size 2 are $M_{11} = 0 \cdot 6 - (-11) \cdot 1 = 11$, $M_{22} = 0 \cdot 6 - 6 \cdot 0 = 0$ and $M_{33} = 0 \cdot 0 - 0 \cdot 1 = 0$, with the sum 11. Along the first row, $\det A = 6 \cdot (1 \cdot 1 - 0 \cdot 0) = 6$. So $p(\lambda) = \lambda^3 - 6\lambda^2 + 11\lambda - 6 = (\lambda - 1)(\lambda - 2)(\lambda - 3)$, with the eigenvalues 1, 2 and 3. This matrix is a companion matrix of the polynomial, as in @sec:recurrences.
:::

::: solution exr:eig-from-trace-det
1. $\lambda^2 - 5\lambda + 6 = (\lambda - 2)(\lambda - 3)$, so the eigenvalues are 2 and 3.
2. One answer is $\begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$. Its trace is 2 and its determinant is $-3$, so $p(\lambda) = \lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$.
3. $\operatorname{tr} A = 2 + 2 - 1 = 3$ and $\det A = 2 \cdot 2 \cdot (-1) = -4$. Since $\det A \neq 0$, the matrix is invertible.
:::

::: solution exr:eig-diagonalize-two
The trace is 2 and the determinant is $-3$, so the eigenvalues are 3 and $-1$. For 3, $A - 3I = \begin{bmatrix} -2 & 4 \\ 1 & -2 \end{bmatrix}$ gives $(2, 1)$. For $-1$, $A + I = \begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$ gives $(2, -1)$. So
$$ P = \begin{bmatrix} 2 & 2 \\ 1 & -1 \end{bmatrix} , \quad D = \begin{bmatrix} 3 & 0 \\ 0 & -1 \end{bmatrix} , \quad P^{-1} = \frac{1}{4}\begin{bmatrix} 1 & 2 \\ 1 & -2 \end{bmatrix} , $$
and
$$ A^k = PD^kP^{-1} = \frac{1}{4}\begin{bmatrix} 2 \cdot 3^k + 2(-1)^k & 4 \cdot 3^k - 4(-1)^k \\ 3^k - (-1)^k & 2 \cdot 3^k + 2(-1)^k \end{bmatrix} . $$
For $k = 3$ this gives $\begin{bmatrix} 13 & 28 \\ 7 & 13 \end{bmatrix}$. By products, $A^2 = \begin{bmatrix} 5 & 8 \\ 2 & 5 \end{bmatrix}$ and $A^3 = A^2A = \begin{bmatrix} 13 & 28 \\ 7 & 13 \end{bmatrix}$.
:::

::: solution exr:eig-complex-two
The trace is 4 and the determinant is $3 + 2 = 5$, so $\lambda^2 - 4\lambda + 5 = 0$ and $\lambda = 2 \pm i$, with the modulus $\sqrt{5}$. For $\lambda = 2 - i$, the second row of $A - \lambda I = \begin{bmatrix} -1 + i & -2 \\ 1 & 1 + i \end{bmatrix}$ gives $v_1 = -(1 + i)v_2$, so $\mathbf{v} = (-1 - i, 1)$. Then $\mathbf{x} = (-1, 1)$, $\mathbf{y} = (-1, 0)$, $a = 2$, $b = 1$, and
$$ P = \begin{bmatrix} -1 & -1 \\ 1 & 0 \end{bmatrix} , \qquad C = \begin{bmatrix} 2 & -1 \\ 1 & 2 \end{bmatrix} . $$
Both $AP$ and $PC$ equal $\begin{bmatrix} -3 & -1 \\ 2 & -1 \end{bmatrix}$.
:::

::: solution exr:eig-polynomial
1. By @prop:eig-powers, $A^j\mathbf{v} = \lambda^j\mathbf{v}$ for each $j$, and $I\mathbf{v} = \mathbf{v}$. So $q(A)\mathbf{v} = \sum_j c_jA^j\mathbf{v} = \sum_j c_j\lambda^j\mathbf{v} = q(\lambda)\mathbf{v}$.
2. With $q(t) = t^3 - 2t + 1$, the eigenvectors $(1, 1)$ and $(1, -2)$ of $A$ give the eigenvalues $q(5) = 116$ and $q(2) = 5$. Check: $A^3 - 2A + I = \begin{bmatrix} 79 & 37 \\ 74 & 42 \end{bmatrix}$ has the trace $121 = 116 + 5$.
3. Let $q(t) = t^2 - t$. Then $q(A) = A^2 - A = 0$. For an eigenvector $\mathbf{v}$, part 1 gives $\mathbf{0} = q(A)\mathbf{v} = (\lambda^2 - \lambda)\mathbf{v}$. Since $\mathbf{v} \neq \mathbf{0}$, $\lambda^2 = \lambda$, so $\lambda = 0$ or $\lambda = 1$.
:::

::: solution exr:eig-transpose
1. $\lambda I - A^{\mathsf T} = (\lambda I - A)^{\mathsf T}$, and by @prop:det-transpose the two matrices have the same determinant.
2. $A^{\mathsf T} = \begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$. For 5: $A^{\mathsf T} - 5I = \begin{bmatrix} -1 & 2 \\ 1 & -2 \end{bmatrix}$ gives $(2, 1)$. For 2: $A^{\mathsf T} - 2I = \begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix}$ gives $(1, -1)$. The eigenvalues are the same as for $A$, but the eigenvectors are not.
3. $(2, 1) \cdot (1, -2) = 0$. In general, let $A^{\mathsf T}\mathbf{w} = 5\mathbf{w}$ and $A\mathbf{v} = 2\mathbf{v}$. Then $5\,\mathbf{w} \cdot \mathbf{v} = (A^{\mathsf T}\mathbf{w}) \cdot \mathbf{v} = \mathbf{w} \cdot A\mathbf{v} = 2\,\mathbf{w} \cdot \mathbf{v}$, so $\mathbf{w} \cdot \mathbf{v} = 0$.
:::

::: solution exr:eig-nilpotent
1. If $N\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \neq \mathbf{0}$, then $\mathbf{0} = N^k\mathbf{v} = \lambda^k\mathbf{v}$, so $\lambda = 0$. And 0 is an eigenvalue, since $(\det N)^k = \det N^k = 0$ makes $N$ singular (@prop:eig-zero-singular).
2. If $N = PDP^{-1}$, the diagonal entries of $D$ are eigenvalues of $N$, so $D = 0$ by part 1, and $N = P0P^{-1} = 0$.
3. $N$ is triangular with zeros on the diagonal, so $p_N(\lambda) = \lambda^3$. Then $N^2 = \begin{bmatrix} 0 & 0 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ and $N^3 = N^2N = 0$.
:::

::: solution exr:eig-projection
1. $\mathbf{x} = P\mathbf{x} + (\mathbf{x} - P\mathbf{x})$ is clear. Then $P(P\mathbf{x}) = P^2\mathbf{x} = P\mathbf{x}$, and $P(\mathbf{x} - P\mathbf{x}) = P\mathbf{x} - P^2\mathbf{x} = \mathbf{0}$.
2. By part 1, the eigenspaces $E_1$ and $E_0$ together span $\mathbb{R}^n$ (if one of them is $\{\mathbf{0}\}$, the other is all of $\mathbb{R}^n$). Their bases combine into an independent list by @prop:eig-union-independent, so they give a basis of $\mathbb{R}^n$, and $P$ is diagonalizable. Then $\operatorname{tr} P$ is the sum of the eigenvalues, which is $\dim E_1$. Each $P\mathbf{x}$ is in $E_1$, and each $\mathbf{y}$ in $E_1$ is $P\mathbf{y}$, so $E_1$ is the column space of $P$, and $\dim E_1 = \operatorname{rank} P$.
3. The trace is $\frac{4}{5} + \frac{1}{5} = 1$, and the rank is 1, since the second column is half the first.
:::

::: solution exr:eig-double-root
1. For $a_k = r^k$: $p\,r^{k+1} + q\,r^k = r^k(2r^2 - r^2) = r^{k+2}$. For $a_k = k\,r^k$: $p(k + 1)r^{k+1} + qk\,r^k = r^{k+2}(2k + 2 - k) = (k + 2)r^{k+2}$.
2. By part 1 and linearity, $(c_1 + c_2 k)r^k$ is a solution for all $c_1, c_2$. Given $a_0$ and $a_1$, choose $c_1 = a_0$ and $c_2 = a_1/r - a_0$, so that the first two terms agree. A solution is fixed by its first two terms, by induction on $k$, so it equals $(c_1 + c_2 k)r^k$.
3. Here $r = 2$, $c_1 = 0$ and $c_2 = \frac{1}{2}$, so $a_k = k\,2^{k-1}$, as in @ex:eig-repeated-root.
:::

::: solution exr:eig-two-state
1. $M(b, a) = ((1 - a)b + ab, ab + (1 - b)a) = (b, a)$, so $(b, a)$ is an eigenvector for 1. $M(1, -1) = (1 - a - b, a - 1 + b) = (1 - a - b)(1, -1)$, so $(1, -1)$ is an eigenvector for $1 - a - b$. The two eigenvalues also add up to the trace $2 - a - b$.
2. Since $0 < a + b < 2$, we have $-1 < 1 - a - b < 1$. Write $(1, 0) = \frac{1}{a + b}(b, a) + \frac{a}{a + b}(1, -1)$. By @prop:eig-recurrence, $M^k(1, 0) = \frac{1}{a + b}(b, a) + \frac{a}{a + b}(1 - a - b)^k(1, -1)$, which approaches $\frac{1}{a + b}(b, a)$.
3. The limit is $\frac{1}{0.4}(0.3, 0.1) = (0.75, 0.25)$.
:::

::: solution exr:eig-defective-family
The matrix is triangular, so $p_A(t) = (t - 1)^2(t - 2)$. The eigenvalue 2 has both multiplicities equal to 1. For the eigenvalue 1, the algebraic multiplicity is 2, and $A - I = \begin{bmatrix} 0 & a & b \\ 0 & 0 & c \\ 0 & 0 & 1 \end{bmatrix}$. If $a = 0$, its rows are multiples of $(0, 0, 1)$, the rank is 1 and the geometric multiplicity is 2. If $a \neq 0$, the rows $(0, a, b)$ and $(0, 0, 1)$ are independent, the rank is 2 and the geometric multiplicity is 1. By @cor:eig-diagonalizable-multiplicities, $A$ is diagonalizable exactly when $a = 0$, for all $b$ and $c$.
:::

::: solution exr:eig-commuting
1. Let $A\mathbf{v} = \lambda\mathbf{v}$. Then $A(B\mathbf{v}) = BA\mathbf{v} = \lambda B\mathbf{v}$, so $B\mathbf{v}$ is in $E_\lambda(A)$.
2. Each eigenvalue of $A$ has the algebraic multiplicity 1, so by @thm:multiplicity-bound each eigenspace of $A$ is a line. If $\mathbf{v}$ is an eigenvector of $A$, then $B\mathbf{v}$ is on the line of $\mathbf{v}$ by part 1, so $B\mathbf{v} = \mu\mathbf{v}$ for a number $\mu$. Since $\mathbf{v} \neq \mathbf{0}$, it is an eigenvector of $B$, possibly for $\mu = 0$.
3. Let $P$ have a basis of eigenvectors of $A$ as columns. By part 2 they are also eigenvectors of $B$, so by @thm:diagonalizable-criterion both $P^{-1}AP$ and $P^{-1}BP$ are diagonal.
:::

::: hint exr:eig-shifted-power
1. From $\mathbf{x}_0 = \frac{1}{2}(1, 1) + \frac{1}{2}(1, -1)$, the vector $\mathbf{x}_k$ is a multiple of $(1 + 0.9^k, 1 - 0.9^k)$, and the error is $2 \cdot 0.9^k/(1 + 0.9^k)$. It falls below $10^{-8}$ after 182 steps.
2. The eigenvalues of $G - 0.85I$ are 0.15 and 0.05, with the ratio $1/3$, and the eigenvectors do not change. The error is about $2 \cdot 3^{-k}$, and 18 steps are enough.
3. $G - 0.95I = 0.05\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ has the eigenvalues $0.05$ and $-0.05$, of the same size. The iterates alternate between $(1, 0)$ and $(0, 1)$, as in @ex:eig-power-fail.
:::

::: solution exr:eig-cayley-hamilton
1. For $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, $A^2 = \begin{bmatrix} a^2 + bc & ab + bd \\ ac + cd & bc + d^2 \end{bmatrix}$ and $(a + d)A = \begin{bmatrix} a^2 + ad & ab + bd \\ ac + cd & ad + d^2 \end{bmatrix}$. The difference is $(bc - ad)I = -(\det A)I$.
2. Part 1 gives $A\big((\operatorname{tr} A)I - A\big) = (\det A)I$, so $A^{-1} = \frac{1}{\det A}\big((\operatorname{tr} A)I - A\big)$. For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ this is $\frac{1}{10}\begin{bmatrix} 3 & -1 \\ -2 & 4 \end{bmatrix}$, and $A$ times it is $I$.
3. Let $A = PDP^{-1}$. Then $A^j = PD^jP^{-1}$, so $p_A(A) = P\,p_A(D)\,P^{-1}$. The matrix $p_A(D)$ is diagonal with the entries $p_A(d_i)$, which are 0 because each $d_i$ is an eigenvalue. So $p_A(A) = 0$. The statement holds for all square matrices. It is the Cayley-Hamilton theorem, and the notes of this chapter tell its history.
:::

::: hint exr:eig-gershgorin
1. Row $i$ gives $(\lambda - a_{ii})v_i = \sum_{j \neq i} a_{ij}v_j$. Take sizes, use $|v_j| \le |v_i|$, and divide by $|v_i| > 0$.
2. The discs have the centres 10, 5, 1 and the radii 1, 2, 1. On the real line they cover $[9, 11]$, $[3, 7]$ and $[0, 2]$, and they do not meet. The computed eigenvalues are about $10.197$, $5.045$ and $0.758$, one in each disc. Note that the third disc touches 0, so the discs by themselves do not prove that the matrix is invertible.
3. If $|a_{ii}| > R_i$ for each $i$, then 0 lies in no disc, so 0 is not an eigenvalue. Use @prop:eig-zero-singular.
:::

::: hint exr:eig-ab-ba
1. Multiply out: both sides are $\begin{bmatrix} AB & ABA \\ B & BA \end{bmatrix}$.
2. The matrix $S = \begin{bmatrix} I_m & A \\ 0 & I_n \end{bmatrix}$ has the inverse $\begin{bmatrix} I_m & -A \\ 0 & I_n \end{bmatrix}$, so the two block matrices are similar. The first is block lower triangular with the diagonal blocks $AB$ and $0_n$, so its characteristic polynomial is $t^n p_{AB}(t)$; transpose it to use @exr:block-triangular. The second gives $t^m p_{BA}(t)$.
3. Take $m = 1$, $A = \mathbf{w}^{\mathsf T}$ and $B = \mathbf{u}$. Then $AB = \mathbf{w} \cdot \mathbf{u}$ is $1 \times 1$ and $BA = \mathbf{u}\mathbf{w}^{\mathsf T}$, so $p_{\mathbf{u}\mathbf{w}^{\mathsf T}}(t) = t^{n-1}(t - \mathbf{w} \cdot \mathbf{u})$. Since $p_{I + M}(t) = \det((t - 1)I - M) = p_M(t - 1)$, the eigenvalues of $I + \mathbf{u}\mathbf{w}^{\mathsf T}$ are those numbers plus 1, with the same multiplicities, so by @thm:trace-det-eigenvalues the determinant is $1^{n-1}(1 + \mathbf{w} \cdot \mathbf{u})$.
:::
