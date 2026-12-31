---
title: Solutions
---

## Check yourself

::: answer chk:usim-opening
1. The second matrix is the transpose of the first. With the permutation matrix $U = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, which is unitary and equals $U^*$, we get $U^*\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}U = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$.
2. They are similar: with $S = \operatorname{diag}(2, 1)$, $S\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}S^{-1} = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$. They are not unitarily similar, because $\operatorname{tr} A^*A$ is $1$ for the first and $4$ for the second (@eq:usim-frobenius-invariant).
3. Let $B = U^*AU$ be Hermitian. Then $A = UBU^*$, and $A^* = UB^*U^* = UBU^* = A$.
:::

::: answer chk:usim-schur-inequality
1. The first matrix is its own Schur form, so $\operatorname{dep}(A) = 3$. The second has $A^*A = AA^* = 2I$, so it is normal and $\operatorname{dep}(A) = 0$. Indeed $\lVert A \rVert_F^2 = 4 = |1 + i|^2 + |1 - i|^2$.
2. Here $\sum_i |\lambda_i|^2 = 1 + 1 + 1 = 3 = \lVert A \rVert_F^2$. So equality holds, and $A$ is normal: $A = U\operatorname{diag}(1, 1, i)U^*$ with $U$ unitary.
3. A Hermitian matrix is normal, so equality always holds. The theorem then only says $\sum_i \lambda_i^2 = \operatorname{tr} A^2$, which is true for every Hermitian $A$.
:::

::: answer chk:usim-normal
1. We need $p(1) = 1$, $p(i) = -i$ and $p(-1) = -1$. With $p(z) = a + bz + cz^2$, the first and third conditions give $b = 1$ and $c = -a$, and the second gives $a = -i$. So $p(z) = -i + z + iz^2$.
2. $A + A^* = 2I$ commutes with every matrix, so $A$ is normal.
3. Write $A = VDV^*$ with $D = \operatorname{diag}(\lambda_i)$ and all $\lambda_i \ne 0$. Then $A^{-1}A^* = V\operatorname{diag}(\overline{\lambda_i}/\lambda_i)V^*$, and each diagonal entry has size $1$. So $A^{-1}A^*$ is unitary.
:::

::: answer chk:usim-specht
1. Both have the eigenvalues $1$ and $3$, but $\operatorname{tr} A^*A$ is $1 + 4 + 9 = 14$ for the first and $10$ for the second.
2. For a nilpotent $A \in M_2$, $\operatorname{tr} A = \operatorname{tr} A^2 = 0$. So by @prop:usim-two-by-two the number $\operatorname{tr} A^*A = \lVert A \rVert_F^2$ decides. $A$ is unitarily similar to $\begin{pmatrix} 0 & c \\ 0 & 0 \end{pmatrix}$ with $c = \lVert A \rVert_F$.
3. $A^*A^2A^* = A^*AAA^*$ comes from the word $ts^2t = tsst$, of length $4$.
:::

::: answer chk:usim-numerical-range
1. The first matrix is normal, so $W(A)$ is the segment $[-2, 2]$. The second is $2N$, so $W(A) = 2W(N)$ is the closed disc with center $0$ and radius $1$ (@ex:usim-nilpotent-disc).
2. $H_0 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ has the eigenvalues $0$ and $2$, so the largest real part is $2$. By @prop:usim-ellipse both foci are $1$, $c = (6 - 2)^{1/2} = 2$, and the major axis is $(0 + 4)^{1/2} = 2$. So $W(A)$ is the disc with center $1$ and radius $1$, and its largest real part is $2$.
3. The diagonal entries $a_{ii} = \langle e_i, Ae_i \rangle$ lie in $W(A)$, and their average is $(\operatorname{tr} A)/n = 0$. By @thm:usim-toeplitz-hausdorff, $W(A)$ is convex, so $0 \in W(A)$.
:::

::: answer chk:usim-zero-trace
1. The eigenvalues of $N$ are all $0$, so $\operatorname{tr} N = 0$ and $\operatorname{tr}(I + N) = n \ne 0$. A commutator has trace $0$.
2. $x = \tfrac{1}{\sqrt 3}(1, 1, 1)$ gives $\langle x, Ax \rangle = \tfrac13(1 + 2 - 3) = 0$.
3. The proof divides by $d_i - d_j$ for $i \ne j$. If $d_i = d_j$, then the $(i, j)$ entry of $DY_0 - Y_0D$ is $0$ for every $Y_0$, and it cannot equal $b_{ij} \ne 0$.
:::

::: answer chk:usim-numerical-radius
1. $A$ is normal, so $W(A)$ is the triangle with the vertices $1$, $-2$ and $i$, and $w(A) = \rho(A) = 2$.
2. By the answer to @chk:usim-numerical-range, $W(A)$ is the disc with center $1$ and radius $1$, so $w(A) = 2$. $A^*A = \begin{pmatrix} 1 & 2 \\ 2 & 5 \end{pmatrix}$ has the eigenvalues $3 \pm 2\sqrt 2$, so $\lVert A \rVert = (3 + 2\sqrt 2)^{1/2} = 1 + \sqrt 2$. Then $\tfrac12(1 + \sqrt 2) \approx 1.21 \le 2 \le 1 + \sqrt 2 \approx 2.41$.
3. $\langle x, A^*x \rangle = \langle Ax, x \rangle = \overline{\langle x, Ax \rangle}$. So $W(A^*)$ is the complex conjugate of $W(A)$, and the sizes of its points are the same.
:::

::: answer chk:usim-dilations
1. For $A = 0$, $D_A = D_{A^*} = 1$ and $U = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. For $A = 1$, $D_A = D_{A^*} = 0$ and $U = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$.
2. The proof of @prop:usim-average with $V = W = I$ and $\Sigma = \tfrac12 I$ gives $U_\pm = \bigl( \tfrac12 \pm \tfrac{\sqrt 3}{2} i \bigr) I$.
3. $p(\tfrac12) = \tfrac14 - \tfrac12 = -\tfrac14$, so $\lVert p(A) \rVert = \tfrac14$. On the disc, $|p(z)| = |z|\,|z - 1| \le 2$, with equality at $z = -1$. And $\tfrac14 \le 2$.
:::

## Exercises

::: solution exr:usim-schur-three
1. $\lVert A \rVert_F^2 = 3$ and $\sum_i |\lambda_i|^2 = 2$, so $\operatorname{dep}(A) = 1$. Not normal.
2. $\lVert A \rVert_F^2 = 2$, the eigenvalues are $\pm 1$, and $\operatorname{dep}(A) = 0$. Normal, since it is Hermitian.
3. $\lVert A \rVert_F^2 = 1 + 4 + 9 + 1 + 16 + 1 = 32$ and $\sum_i |\lambda_i|^2 = 3$, so $\operatorname{dep}(A) = \sqrt{29}$. Not normal.
:::

::: solution exr:usim-range-triangle
$A$ is normal, so by @prop:usim-range-basic $W(A)$ is the closed triangle with the vertices $0$, $2$ and $1 + i$. The function $|z|$ is convex, so its maximum on the triangle is at a vertex, and $w(A) = 2$. The point $1 = \tfrac12 \cdot 0 + \tfrac12 \cdot 2$ needs the weights $|x_i|^2 = \tfrac12, \tfrac12, 0$, so $x = \tfrac{1}{\sqrt 2}(1, 1, 0)$ works.
:::

::: solution exr:usim-reverse
Both matrices have the trace $4$. Also $\operatorname{tr} A^2 = 1 + 9 = 10$ for both, since the squares are triangular with the diagonals $1, 9$ and $9, 1$. And $\operatorname{tr} A^*A = 1 + 4 + 9 = 14$ for both. By @prop:usim-two-by-two they are unitarily similar.
:::

::: solution exr:usim-halmos-diag
Here $D_A = D_{A^*} = \operatorname{diag}(\tfrac45, \tfrac{12}{13})$, so
$$ U = \begin{pmatrix} \tfrac35 & 0 & \tfrac45 & 0 \\ 0 & \tfrac{5}{13} & 0 & \tfrac{12}{13} \\ \tfrac45 & 0 & -\tfrac35 & 0 \\ 0 & \tfrac{12}{13} & 0 & -\tfrac{5}{13} \end{pmatrix} . $$
Put the coordinates in the order $1, 3, 2, 4$. Then $U$ becomes the direct sum of $\begin{pmatrix} \frac35 & \frac45 \\ \frac45 & -\frac35 \end{pmatrix}$ and $\begin{pmatrix} \frac{5}{13} & \frac{12}{13} \\ \frac{12}{13} & -\frac{5}{13} \end{pmatrix}$. Each block is real, symmetric and orthogonal with determinant $-1$, so it is a reflection of the plane in a line.
:::

::: solution exr:usim-normal-product
By the cyclic rule for the trace and the normality of $A$ and $B$,
$$ \lVert BA \rVert_F^2 = \operatorname{tr}(A^*B^*BA) = \operatorname{tr}(B^*B\,AA^*) = \operatorname{tr}(BB^*A^*A) = \operatorname{tr}(B^*A^*AB) = \lVert AB \rVert_F^2 . $$
The matrices $AB$ and $BA$ have the same characteristic polynomial, so the same eigenvalues $\lambda_i$. Since $AB$ is normal, @thm:usim-schur-inequality gives $\sum_i |\lambda_i|^2 = \lVert AB \rVert_F^2 = \lVert BA \rVert_F^2$. So equality holds for $BA$, and $BA$ is normal.
:::

::: solution exr:usim-positive-commutator
$P = A^*A - AA^*$ has trace $0$. Its eigenvalues are at least $0$, and their sum is $0$, so they are all $0$. A Hermitian matrix with all eigenvalues $0$ is $0$, by @thm:spec-complex. So $A^*A = AA^*$.
:::

::: solution exr:usim-real-range
If $A = A^*$, then $\langle x, Ax \rangle = \langle Ax, x \rangle = \overline{\langle x, Ax \rangle}$ is real. Conversely, let $W(A) \subseteq \mathbb{R}$, and let $K = (A - A^*)/(2i)$. Then $\langle x, Kx \rangle = \operatorname{Im} \langle x, Ax \rangle = 0$ for every unit vector $x$. $K$ is Hermitian, and each unit eigenvector gives its eigenvalue as $\langle x, Kx \rangle = 0$. So $K = 0$, and $A = A^*$.
:::

::: solution exr:usim-square-zero
The lower bound $w(A) \ge \tfrac12 \lVert A \rVert$ is @prop:usim-radius. For the upper bound, let $x = y + z$ be a unit vector with $z \in \ker A$ and $y \perp \ker A$. Then $Ax = Ay$. Since $A^2 = 0$, the range of $A$ lies in $\ker A$, so $Ay \in \ker A$ and $\langle y, Ay \rangle = 0$. Hence
$$ |\langle x, Ax \rangle| = |\langle z, Ay \rangle| \le \lVert A \rVert \, \lVert y \rVert \, \lVert z \rVert \le \tfrac12 \lVert A \rVert \bigl( \lVert y \rVert^2 + \lVert z \rVert^2 \bigr) = \tfrac12 \lVert A \rVert . $$
:::

::: solution exr:usim-radius-equal-norm
If $A = 0$, then $\lambda = 0$ works. Otherwise let $r = w(A) = \lVert A \rVert$, and take a unit vector $x$ with $|\langle x, Ax \rangle| = r$. The Cauchy-Schwarz inequality gives $r = |\langle x, Ax \rangle| \le \lVert Ax \rVert \le r$. So equality holds in the Cauchy-Schwarz inequality, and $Ax = \lambda x$ for a number $\lambda$. Then $|\lambda| = |\langle x, Ax \rangle| = r$. Since $\rho(A) \le \lVert A \rVert$ (@prop:man-rho-norm), $\rho(A) = \lVert A \rVert$.
:::

::: solution exr:usim-crouzeix-two
$\lVert p(N) \rVert = \lVert N \rVert = 1$. By @ex:usim-nilpotent-disc, $W(N)$ is the disc of radius $\tfrac12$, so $\max_{z \in W(N)} |z| = \tfrac12$. If @eq:usim-crouzeix holds, then $1 \le C/2$, and $C \ge 2$.
:::

::: solution exr:usim-shift-radius
$H_\theta$ has the entries $\tfrac12 e^{-i\theta}$ in the places $(j, j + 1)$ and $\tfrac12 e^{i\theta}$ in the places $(j + 1, j)$. Let $E = \operatorname{diag}(1, e^{i\theta}, \dots, e^{i(n-1)\theta})$. The $(j, j + 1)$ entry of $E^*H_\theta E$ is $e^{-i(j-1)\theta} \cdot \tfrac12 e^{-i\theta} \cdot e^{ij\theta} = \tfrac12$, and the $(j + 1, j)$ entry is $\tfrac12$ as well. So $E^*H_\theta E = H_0$, and $\lambda_1(H_\theta) = \lambda_1(H_0)$ for all $\theta$.

For $\varphi = k\pi/(n + 1)$ with $1 \le k \le n$, the vector $v$ with $v_j = \sin(j\varphi)$ is not $0$. With $v_0 = v_{n+1} = 0$,
$$ (H_0v)_j = \tfrac12 \bigl( \sin((j - 1)\varphi) + \sin((j + 1)\varphi) \bigr) = \cos\varphi \, \sin(j\varphi) . $$
This gives $n$ distinct eigenvalues $\cos(k\pi/(n + 1))$, so these are all of them, and the largest is $\cos(\pi/(n + 1))$. By @eq:usim-radius-support, $w(S_n) = \cos(\pi/(n + 1))$. For $n = 2$ this is $\tfrac12$, as in @ex:usim-nilpotent-disc.
:::

::: solution exr:usim-zero-diagonal-steps
1. The unitary matrices form a closed and bounded set in $M_n$, since $U^*U = I$ is a closed condition and each column is a unit vector. The function $f$ is continuous, so it has a minimum.
2. Let $m = \tfrac12(\alpha + \delta)$. By @prop:usim-ellipse, $W(C)$ is convex, and it contains $\alpha = \langle e_1, Ce_1 \rangle$ and $\delta$, so it contains $m$. Take a unit $v_1$ with $\langle v_1, Cv_1 \rangle = m$ and a unit $v_2 \perp v_1$, and let $V$ have the columns $v_1, v_2$. The $(1,1)$ entry of $V^*CV$ is $m$, and the trace gives the $(2,2)$ entry $m$. Then $|\alpha|^2 + |\delta|^2 - 2|m|^2 = \tfrac12 |\alpha - \delta|^2 > 0$.
3. Let $U_0$ give the minimum, and let $B = U_0^*AU_0$. If $b_{ii} \ne b_{jj}$, apply part 2 to the $2 \times 2$ block of $B$ in the rows and columns $i, j$. Let $W$ act as $V$ on $e_i, e_j$ and fix the other $e_k$. Then $W^*BW$ has the same diagonal entries as $B$ outside $i, j$, and a smaller sum of $|b_{ii}|^2 + |b_{jj}|^2$. So $f(U_0W) < f(U_0)$, which is false. Hence all $b_{ii}$ are equal. Their sum is $\operatorname{tr} A = 0$, so they are $0$.
:::

::: solution exr:usim-jacobson
Since $C^{k-1}$ commutes with $X$, we get $C^k = C^{k-1}XY - C^{k-1}YX = XZ - ZX$ with $Z = C^{k-1}Y$. So $\operatorname{tr} C^k = 0$ for all $k \ge 1$. Let $\nu_1, \dots, \nu_r$ be the distinct nonzero eigenvalues of $C$, with the multiplicities $m_1, \dots, m_r \ge 1$. In a Schur form of $C$, the diagonal of $C^k$ holds the $k$-th powers of the eigenvalues, so $\sum_j m_j\nu_j^k = 0$ for $k = 1, \dots, r$. The matrix $(\nu_j^k)$ of size $r$ has the determinant $\nu_1 \cdots \nu_r \prod_{i < j}(\nu_j - \nu_i) \ne 0$, so all $m_j = 0$. This is false unless $r = 0$. So all eigenvalues of $C$ are $0$, and $C$ is nilpotent, since its Schur form is strictly upper triangular.
:::

::: solution exr:usim-von-neumann-fails
1. $A = 2N$, so $W(A)$ is the disc of radius $1$ (@ex:usim-nilpotent-disc) and $w(A) = 1$. For $p(z) = z$, $\lVert p(A) \rVert = 2$, but $\max_{|z| \le 1} |z| = 1$.
2. $(SCS^{-1})^k = SC^kS^{-1}$, so $p(SCS^{-1}) = Sp(C)S^{-1}$, and @thm:usim-von-neumann gives $\lVert p(SCS^{-1}) \rVert \le \lVert S \rVert \lVert S^{-1} \rVert \max_{|z| \le 1} |p(z)|$. With $S = \operatorname{diag}(2, 1)$ and $C = N$, $SNS^{-1} = A$, and $\lVert S \rVert \lVert S^{-1} \rVert = 2 \cdot 1 = 2$.
:::

::: solution exr:usim-corner
1. $W(A - \lambda I) = W(A) - \lambda$, and the shift keeps corners and moves eigenvalues by $\lambda$. So let $\lambda = 0$, and take a unit $x$ with $\langle x, Ax \rangle = 0$.
2. If $Ax = cx$, then $c = \langle x, Ax \rangle = 0$, against $Ax \ne 0$. Since $\langle x, Ax \rangle = 0$, the vector $Ax$ is orthogonal to $x$, and $y = Ax/\lVert Ax \rVert$ works. Let $Q$ have the columns $x, y$, and $B = Q^*AQ$. Then $W(B) \subseteq W(A)$, and $0 = \langle x, Ax \rangle \in W(B)$. The two supporting lines of $W(A)$ at $0$ have $W(B)$ on one side, and they pass through $0 \in W(B)$. So $0$ is a corner of $W(B)$.
3. An elliptical disc with axes of positive length has exactly one supporting line at each boundary point, so it has no corners. So $c = 0$ in @prop:usim-ellipse. Then $B$ is normal by @thm:usim-schur-inequality, and $W(B)$ is the segment between its eigenvalues $\mu_1, \mu_2$. A point inside a segment has only one supporting line, so $0$ is an end, say $\mu_1 = 0$. Write $B = \mu_2 P_2$ with the orthogonal projection $P_2$ onto the eigenspace of $\mu_2$, or $B = 0$ if $\mu_2 = 0$. In the first case $0 = \langle e_1, Be_1 \rangle = \mu_2 \lVert P_2e_1 \rVert^2$ gives $P_2e_1 = 0$. In both cases $Be_1 = 0$. But $Be_1 = Q^*Ax = (\langle x, Ax \rangle, \langle y, Ax \rangle) = (0, \lVert Ax \rVert) \ne 0$. So $Ax = 0$, and $\lambda$ is an eigenvalue [@donoghue1957].
:::

::: solution exr:usim-lean-triangular
Compare the $(1,1)$ entries. For $A^*A$ it is $\overline{a}a = |a|^2$, and for $AA^*$ it is $|a|^2 + |b|^2$. So $|b|^2 = 0$ and $b = 0$. In Lean, take the $(0, 0)$ entry of the hypothesis with `congrFun`, and simplify it with `Matrix.mul_apply` and `Fin.sum_univ_two` to $\bar a a = a \bar a + b \bar b$. Then `linear_combination` gives $b \bar b = 0$, and `Complex.mul_conj` with `Complex.normSq_eq_zero` gives $b = 0$. This proof was checked with Lean 4 and Mathlib on our test machine.
:::
