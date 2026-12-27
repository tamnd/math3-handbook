---
title: The regularized determinant
---

The kernel $\log |x - y|$ has no values on the diagonal, so the integral $c_1 = \int k(x, x) \, dx$ has no meaning. But the kernel is in $L^2$, and only the trace makes trouble. Hilbert removed it from the determinant in 1904, and T. Carleman showed in 1921 that the rest exists for each kernel in $L^2$.

For a matrix $A$ with the eigenvalues $\mu_1, \dots, \mu_n$ we have $\det(I - A) = \prod_j (1 - \mu_j)$ and $\operatorname{tr} A = \sum_j \mu_j$. So
$$ \det(I - A) \, e^{\operatorname{tr} A} = \prod_{j=1}^n (1 - \mu_j) \, e^{\mu_j} . $$ {#eq:fdet-det2-matrix}
The factor $(1 - z)e^z = 1 - \frac{z^2}{2} - \cdots$ has no term with $z$. So we can hope that the product needs only $\sum |\mu_j|^2 < \infty$. The next inequality is the reason.

::: lemma lem:fdet-factor (The factor of the product) {lean="none: a short estimate that the library does not have in this form"}
For each $z \in \mathbb{C}$ we have $|(1 - z) e^z| \le e^{|z|^2/2}$.
:::

::: proof
Let $z = x + iy$. Then $|(1 - z)e^z|^2 = (1 - 2x + |z|^2) \, e^{2x}$, and $1 + t \le e^t$ with $t = |z|^2 - 2x$ gives $|(1 - z)e^z|^2 \le e^{|z|^2}$.
:::

Equality holds exactly for $|z|^2 = 2 \operatorname{Re} z$, which is a circle (@fig:fdet-circle).

::: figure fig:fdet-circle {fig=n24-fdet-circle width=0.86}
The number $|(1 - z)e^z| \, e^{-|z|^2/2}$ on the circles $|z| = r$ for $r = 0.5$, $1$ and $2$, as a function of the angle $\theta$ of $z = re^{i\theta}$ (left picture). It is 1 exactly on the circle with center 1 and radius 1 (right picture), and it is 0 at $z = 1$.
:::

## Operators of finite rank

Let $H$ be a separable complex Hilbert space. The norm of a Hilbert-Schmidt operator (@def:cst-hilbert-schmidt) is $\lVert A \rVert_{\mathrm{HS}}$, and $\lVert A \rVert \le \lVert A \rVert_{\mathrm{HS}}$. Let $A$ have finite rank, and let $V$ be a subspace of finite dimension that contains the range of $A$. We define $\det(I - A)$ and $\operatorname{tr} A$ as the determinant and the trace for the restrictions to $V$. A larger $V$ gives the same numbers: in a basis that starts in the smaller space, the new rows of $A$ are 0. For finitely many operators we can take one $V$ for all of them. Then the rules for matrices hold. Put
$$ \det\nolimits_2(I - A) = \det(I - A) \, e^{\operatorname{tr} A} = \prod_j (1 - \mu_j) \, e^{\mu_j} . $$

::: theorem thm:fdet-regularized (The regularized determinant) {lean="none: the library has no determinant for Hilbert-Schmidt operators"}
There is exactly one continuous function $A \mapsto \det_2(I - A)$ on the space of the Hilbert-Schmidt operators on $H$ that has the values above for operators of finite rank. It has these properties for all Hilbert-Schmidt operators $A$ and $B$.

1. $|\det_2(I - A)| \le \exp \big( \tfrac12 \lVert A \rVert_{\mathrm{HS}}^2 \big)$.
2. $|\det_2(I - A) - \det_2(I - B)| \le \lVert A - B \rVert_{\mathrm{HS}} \, \exp \big( \tfrac12 ( \lVert A \rVert_{\mathrm{HS}} + \lVert B \rVert_{\mathrm{HS}} + 1 )^2 \big)$.
3. $\det_2(I - A) = 0$ if and only if $I - A$ is not invertible.
4. $\lambda \mapsto \det_2(I - \lambda A)$ is an entire function of order at most 2.
:::

The plan of the proof has four steps:

1. For finite rank, Schur's triangular form and @lem:fdet-factor give the bound 1.
2. Cauchy's estimate for a holomorphic function of one variable turns the bound 1 into the bound 2.
3. The bound 2 extends the function from the operators of finite rank, which are dense.
4. For part 3 we approximate a solution of $u = Au$, or the inverse of $I - A$.

::: proof
We write $\lVert \cdot \rVert$ for $\lVert \cdot \rVert_{\mathrm{HS}}$ in this proof.

*Step 1.* Let $A$ have finite rank, and let $V$ contain the range of $A$. By @thm:spec-schur there is an orthonormal basis $v_1, \dots, v_n$ of $V$ in which $A|_V$ is upper triangular with the eigenvalues $\mu_i = \langle v_i, A v_i \rangle$ on the diagonal. So $\sum_i |\mu_i|^2 \le \sum_i |A v_i|^2 \le \lVert A \rVert^2$, and @lem:fdet-factor gives $|\det_2(I - A)| \le e^{\sum_i |\mu_i|^2/2} \le e^{\lVert A \rVert^2/2}$.

*Step 2.* Let $A$ and $B$ have finite rank and $\delta = \lVert A - B \rVert > 0$. The function
$$ f(z) = \det\nolimits_2 \big( I - \tfrac12(A + B) - z(A - B) \big) $$
is a polynomial in $z$ times the exponential of a linear function, so it is entire. We have $f(\frac12) = \det_2(I - A)$ and $f(-\frac12) = \det_2(I - B)$. Hence $|f(\frac12) - f(-\frac12)| \le \max |f'(t)|$ over $-\frac12 \le t \le \frac12$. By Cauchy's estimate (@thm:cif-estimates) on the circle with center $t$ and radius $\frac1\delta$, and by step 1,
$$ |f'(t)| \le \delta \max_{|z| \le \frac12 + \frac1\delta} |f(z)| \le \delta \, \exp \Big( \tfrac12 \big( \tfrac12 \lVert A + B \rVert + \tfrac\delta2 + 1 \big)^2 \Big) . $$
Since $\lVert A + B \rVert$ and $\delta$ are at most $\lVert A \rVert + \lVert B \rVert$, this is the bound 2.

*Step 3.* Let $A$ be a Hilbert-Schmidt operator and $\Pi_n$ the orthogonal projection onto the span of the first $n$ vectors of an orthonormal basis $(e_j)$. Then $\lVert A - A\Pi_n \rVert^2 = \sum_{j > n} |Ae_j|^2 \to 0$. So the operators of finite rank are dense. If $A_n \to A$ with $A_n$ of finite rank, then the numbers $\det_2(I - A_n)$ form a Cauchy sequence by the bound 2. Their limit does not depend on the choice of the $A_n$, since two sequences can be mixed into one. This defines the only continuous extension. The bounds 1 and 2 go over to the limit. For part 4, the entire functions $\det_2(I - \lambda A_n)$ converge uniformly for bounded $\lambda$ by the bound 2. So the limit is entire (@thm:cif-weierstrass), and by the bound 1 it is at most $\exp(\frac12 |\lambda|^2 \lVert A \rVert^2)$, so its order is at most 2.

*Step 4, a zero.* Let $I - A$ be not invertible. By @thm:fred-spectrum there is a vector $u$ with $|u| = 1$ and $u = Au$. Take $A_n$ of finite rank with $A_n \to A$ and put $A_n' x = A_n x + \langle u, x \rangle (u - A_n u)$. This operator has finite rank, $A_n' u = u$, and $\lVert A_n' - A_n \rVert = |u - A_n u| = |(A - A_n)u| \to 0$. So $A_n' \to A$, and $\det_2(I - A_n') = 0$ since 1 is an eigenvalue. Hence $\det_2(I - A) = 0$.

*Step 4, no zero.* Let $I - A$ be invertible. Put $B = -A(I - A)^{-1}$. Then $B$ is a Hilbert-Schmidt operator, $(I - A)^{-1} = I - B$, and $(I - A)(I - B) = I$ gives $A + B - AB = 0$. For operators $A_n, B_n$ of finite rank let $C_n = A_n + B_n - A_n B_n$. The product rule for determinants and $\operatorname{tr} C_n = \operatorname{tr} A_n + \operatorname{tr} B_n - \operatorname{tr} A_nB_n$ give
$$ \det\nolimits_2(I - C_n) = \det\nolimits_2(I - A_n) \, \det\nolimits_2(I - B_n) \, e^{- \operatorname{tr} A_n B_n} . $$ {#eq:fdet-det2-product}
Let $A_n \to A$ and $B_n \to B$. Then $C_n \to 0$, so the left side goes to $\det_2(I) = 1$. For an orthonormal basis $(v_i)$ of a space $V$ that contains the ranges, $|\operatorname{tr} A_nB_n| = |\sum_i \langle A_n^* v_i, B_n v_i \rangle| \le \lVert A_n \rVert \lVert B_n \rVert$, and this is bounded. So $|\det_2(I - A_n) \det_2(I - B_n)|$ stays above a positive number, and the limit $\det_2(I - A) \det_2(I - B)$ is not 0.
:::

The limit is the **regularized determinant** of $I - A$. The formula $\det_2(I - A) = \prod_j (1 - \mu_j) e^{\mu_j}$ remains true for all Hilbert-Schmidt operators, with the nonzero eigenvalues repeated by their multiplicity [@simon2005, Chapter 9]. We do not use it.

## The connection with Fredholm's determinant

Let $K$ be the operator with a kernel $k$ on $L^2[a, b]$. By @thm:cst-hilbert-schmidt-kernel it is a Hilbert-Schmidt operator if $k \in L^2([a, b]^2)$, and $\lVert K \rVert_{\mathrm{HS}}^2 = \iint |k|^2$. The theorem in N7 is for $[0, 1]$. Its proof uses only that the functions $e_m(x) \, \overline{e_n(y)}$ are an orthonormal basis of $L^2(X \times X)$ if $(e_n)$ is one of $L^2(X)$. So it is true for each compact metric space $X$ with a finite Borel measure.

For a continuous kernel the two determinants differ by an explicit factor:
$$ \det\nolimits_2(I - \lambda K) = D(\lambda) \, \exp \Big( \lambda \int_a^b k(x, x) \, dx \Big) . $$ {#eq:fdet-det2-series}
To prove it, let first $k(x, y) = \sum_{i \le N} a_i(x) b_i(y)$ be degenerate, and let $A_{ij} = \int b_i a_j$. We may take the $a_j$ to be linearly independent. Let $V$ be their span. Then $K a_j = \sum_i A_{ij} a_i$, so $A$ is the matrix of $K$ on $V$. Hence $\det(I - \lambda K) = \det(I - \lambda A) = D(\lambda)$ by @eq:fdet-degenerate-determinant, and $\operatorname{tr} K = \sum_i A_{ii} = \int k(x, x) \, dx$.

A continuous $k$ is a uniform limit of polynomials $k_n$ (@cor:sw-several-variables), and these are degenerate. Then $D_{k_n}(\lambda) \to D_k(\lambda)$ by @thm:fdet-limit, and the integrals over the diagonal converge. The operators converge in the Hilbert-Schmidt norm, since $\iint |k_n - k|^2 \to 0$. So @eq:fdet-det2-series follows from @thm:fdet-regularized.

The right side of @eq:fdet-det2-series is Fredholm's series with $k(x, x)$ replaced by 0 on the diagonal of each matrix, and this was Hilbert's idea [@hilbert1904]. To see this, let $c_n$ be the integral of $\det(k(x_i, x_j))$, let $c_n^\circ$ be the integral with 0 on the diagonal, and let $t = \int_a^b k(x, x) \, dx$. A determinant is a linear function of each row. So $\det(k(x_i, x_j))$ is a sum over all sets $J$ of rows. In the term of $J$, each row $i \in J$ keeps only its diagonal entry $k(x_i, x_i)$, and the other rows have 0 on the diagonal. The integral of a term with $j$ elements in $J$ is $t^j c^\circ_{n-j}$. Hence
$$ c_n = \sum_{j=0}^n \binom nj t^j c^\circ_{n-j} , \qquad D(\lambda) = \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} c_n = e^{-\lambda t} \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} c^\circ_n , $$
by the product of two power series. The factor $e^{-\lambda t}$ goes to the other side, and this is the claim.

For $n = 2$ the integrand of $c_2^\circ$ is $-k(x, y) k(y, x)$, and no value on the diagonal occurs.

::: example ex:fdet-det2-min (Two determinants for one kernel)
For $k(x, y) = \min(x, y)$ on $[0, 1]$ we have $D(\lambda) = \cos \sqrt\lambda$ and $\int_0^1 x \, dx = \frac12$. So $\det_2(I - \lambda K) = e^{\lambda/2} \cos \sqrt\lambda$. For $\lambda = 1$ this is $.8908$. The two functions have the same zeros. Their series are
$$ \cos \sqrt\lambda = 1 - \frac\lambda2 + \frac{\lambda^2}{24} - \cdots , \qquad e^{\lambda/2} \cos \sqrt\lambda = 1 - \frac{\lambda^2}{12} - \cdots , $$
and $\frac{1}{12} = \frac12 \iint \min(x, y)^2 \, dx \, dy$.
:::

::: example ex:fdet-det2-log (A kernel without a diagonal)
Let $k(x, y) = |x - y|^{-\alpha}$ on $[0, 1]$ with $0 < \alpha < \frac12$. Then $k \in L^2$ (@exr:fdet-weak-hs), and $\det_2(I - \lambda K)$ is an entire function whose zeros are exactly the characteristic values of $k$. The function $D$ does not exist, since the diagonal is infinite. For $\frac12 \le \alpha < 1$ the operator $K$ is compact but not a Hilbert-Schmidt operator, and $\det_2$ is not defined either.
:::

::: check chk:fdet-regularized
1. Let $A$ be the matrix $\begin{bmatrix} \frac12 & 1 \\ 0 & -\frac12 \end{bmatrix}$. Compute $\det(I - A)$, $\det_2(I - A)$ and the bound of part 1 of @thm:fdet-regularized.
2. Let $A$ be a Hilbert-Schmidt operator with no eigenvalue except possibly 0. Show that $\det_2(I - \lambda A) = e^{\beta\lambda^2}$ with a constant $\beta$. Use @thm:ent-hadamard, and the derivative at $\lambda = 0$.
3. Why is $\det_2(I - A) \det_2(I - B)$ in general not equal to $\det_2((I - A)(I - B))$? Give two numbers $A, B$ as an example.
:::
