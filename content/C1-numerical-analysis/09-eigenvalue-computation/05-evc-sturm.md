---
title: Symmetric tridiagonal matrices, Sturm sequences and Jacobi
---

For a real symmetric matrix the eigenvalues are real and well conditioned (@cor:man-weyl), and the work starts with a reduction. The Householder reflections of @thm:nla-hessenberg, applied to a symmetric $A$, give a symmetric Hessenberg matrix, which is tridiagonal. With the symmetry used, the reduction costs about $\frac{4}{3} n^{3}$ flops [@golubvanloan2013, Section 8.3]. This section counts the eigenvalues of the tridiagonal matrix without computing them, and then returns to Jacobi's older method, which works on the full matrix.

## The Sturm count

Let $T$ be symmetric tridiagonal with the diagonal $a_1, \dots, a_n$ and the off-diagonal $b_1, \dots, b_{n - 1}$, and let $T_i$ be its leading $i \times i$ block.

::: definition def:evc-sturm (Sturm sequence)
The **Sturm sequence** of $T$ at the point $x$ is $q_0(x), q_1(x), \dots, q_n(x)$, where $q_i(x) = \det(T_i - xI)$. It satisfies
$$ q_0 = 1 , \qquad q_1 = a_1 - x , \qquad q_i = (a_i - x) \, q_{i - 1} - b_{i - 1}^{2} \, q_{i - 2} \quad (i \ge 2) . $$ {#eq:evc-sturm}
The [Sturm count]{.idx} $\nu(x)$ is the number of sign changes in the sequence.
:::

::: lean def:evc-sturm
:::

The recurrence comes from expanding $\det(T_i - xI)$ along its last row. It has the same form as the three-term recurrence of orthogonal polynomials (@eq:bap-three-term), and this is no accident, as Section 6 shows. In floating point we do not compute the $q_i$, which overflow. We compute the ratios $d_i = q_i / q_{i - 1}$, which are the pivots of Gaussian elimination on $T - xI$:
$$ d_1 = a_1 - x , \qquad d_i = a_i - x - \frac{b_{i - 1}^{2}}{d_{i - 1}} . $$
The sequence changes sign from $q_{i - 1}$ to $q_i$ exactly when $d_i < 0$, so $\nu(x)$ is the number of negative pivots.

::: theorem thm:evc-sturm-count (Sturm count) {lean="none: the proof needs Cauchy interlacing for the leading submatrices, which Mathlib does not have"}
Let $T$ be real symmetric tridiagonal, and let $x$ be a real number with $q_i(x) \ne 0$ for $i = 1, \dots, n$. Then $\nu(x)$ is the number of eigenvalues of $T$ that are less than $x$.
:::

::: proof
Let $\nu_i$ be the number of eigenvalues of $T_i$ less than $x$, and $\nu_0 = 0$. Since $q_i(x) = \prod (\mu - x)$ over the eigenvalues $\mu$ of $T_i$, and no factor is 0, the sign of $q_i(x)$ is $(-1)^{\nu_i}$. Now $T_{i - 1}$ is $T_i$ with its last row and column deleted, so by @cor:man-interlacing the eigenvalues $\mu'_1 \le \dots \le \mu'_{i - 1}$ of $T_{i - 1}$ and $\mu_1 \le \dots \le \mu_i$ of $T_i$ satisfy $\mu_j \le \mu'_j \le \mu_{j + 1}$. Let $m = \nu_{i - 1}$. If $m \ge 1$ then $\mu_m \le \mu'_m < x$, so $\nu_i \ge m$. If $m + 2 \le i$ then $\mu_{m + 2} \ge \mu'_{m + 1} \ge x$, so $\nu_i \le m + 1$. Hence $\nu_i - \nu_{i - 1}$ is 0 or 1, and it is 1 exactly when $q_{i - 1}(x)$ and $q_i(x)$ have opposite signs. Adding over $i$ gives $\nu_n = \nu(x)$.
:::

There is a second proof. Elimination without pivoting writes $T - xI = L D L^{\mathsf T}$ with $D = \operatorname{diag}(d_1, \dots, d_n)$, and by Sylvester's law of inertia $D$ and $T - xI$ have the same number of negative eigenvalues. The code handles a zero pivot by moving $x$ by a tiny amount to the right.

## Bisection

So the $k$-th smallest eigenvalue $\lambda_{(k)}$ lies below $x$ exactly when $\nu(x) \ge k$. Start from an interval $[\ell, h]$ that contains all the eigenvalues, for example the union of the Gershgorin intervals (@thm:man-gershgorin), and halve it:

```go file=examples/C1/eigen/eigen.go region=sturm-bisect
for hi-lo > tol {
    mid := (lo + hi) / 2
    if mid <= lo || mid >= hi {
        break // the interval holds no more floating point numbers
    }
    if SturmCount(a, b, mid) >= k {
        hi = mid // at least k eigenvalues lie below mid
    } else {
        lo = mid
    }
}
```

Each step costs $O(n)$ flops and gains one bit, so about 50 steps give the eigenvalue to the unit roundoff relative to $\lVert T \rVert$. @fig:evc-sturm shows the count as a staircase that rises by one at each eigenvalue, and the first bisection intervals for $\lambda_{(3)}$.

::: figure fig:evc-sturm {fig=c1-evc-sturm width=0.8}
The Sturm count $\nu(x)$ for the $6 \times 6$ tridiagonal matrix with diagonal $(2, -1, 3, 0, 1, 4)$ and off-diagonal 1. It rises by one at each eigenvalue (accent ticks). The bars below the axis are the first five bisection intervals for the third eigenvalue $1.2245$, starting from the Gershgorin interval $[-3, 5]$.
:::

The computed count is the exact count for a tridiagonal matrix whose entries differ from those of $T$ by a few units of roundoff in the relative sense. So the computed eigenvalues have errors of order $u \lVert T \rVert$ [@parlett1998]. Bisection has three further uses. It finds only the eigenvalues in a given interval, or only $\lambda_{(k)}$. Different eigenvalues can be found in parallel. And it gives the good shifts that inverse iteration needs for the eigenvectors (@pit:evc-rqi-target).

## The Jacobi method

The **Jacobi eigenvalue method** works on the full symmetric matrix [@jacobi1846]. Each step is a rotation $A \mapsto J^{\mathsf T} A J$ in the plane of the coordinates $p$ and $q$ that makes $a_{pq}$ zero, with the angle of @eq:jacobi-angle. A1 runs it in the cyclic order (@alg:jacobi-eigen), and each pass through all the $n(n - 1)/2$ pairs is a [sweep]{.idx}. In our Go version one sweep is:

```go file=examples/C1/eigen/eigen.go region=jacobi-eig
for p := 0; p < n-1; p++ {
    for q := p + 1; q < n; q++ {
        if a[p][q] == 0 {
            continue
        }
        theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
        t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1)) // the smaller root of t^2 + 2 theta t = 1
        if theta < 0 {
            t = -t
        }
        c := 1 / math.Sqrt(t*t+1)
        rotate(a, V, p, q, c, t*c) // A <- J^T A J makes a_pq zero
    }
}
```

A later rotation fills in entries that an earlier one made zero, so the method does not end. The measure of progress is $\operatorname{off}(A)$, the Frobenius norm of the off-diagonal part.

::: proposition prop:evc-jacobi-off (Progress of a Jacobi rotation) {lean="none: this library has no Jacobi rotation as a matrix yet, and the proof is a long computation"}
A rotation that makes $a_{pq}$ zero gives $\operatorname{off}(A')^{2} = \operatorname{off}(A)^{2} - 2 a_{pq}^{2}$. If $\lvert a_{pq} \rvert$ is the largest off-diagonal entry, then
$$ \operatorname{off}(A')^{2} \le \Bigl( 1 - \frac{2}{n (n - 1)} \Bigr) \operatorname{off}(A)^{2} . $$ {#eq:evc-jacobi-off}
:::

::: proof
The Frobenius norm does not change under $A \mapsto J^{\mathsf T} A J$. The rotation acts on the $2 \times 2$ block in the rows and columns $p, q$ as a similarity, so the Frobenius norm of that block does not change either. Its off-diagonal entries go from $a_{pq}$ to 0. So $a_{pp}^{2} + a_{qq}^{2}$ grows by $2 a_{pq}^{2}$. The other diagonal entries do not change, and the total is fixed, so $\operatorname{off}^{2}$ falls by $2 a_{pq}^{2}$. There are $n(n - 1)$ off-diagonal entries, so $\operatorname{off}(A)^{2} \le n(n - 1) a_{pq}^{2}$ for the largest one, which gives @eq:evc-jacobi-off.
:::

This bound gives only linear convergence, by a factor of about $e^{-1/2}$ in $\operatorname{off}$ per $n(n - 1)/2$ rotations. Searching for the largest entry costs $O(n^{2})$, more than the rotation, which is why the cyclic order is used. Once $\operatorname{off}(A)$ is small compared with the gaps between the eigenvalues, the cyclic method converges quadratically per sweep [@wilkinson1965; @golubvanloan2013, Section 8.5]. @fig:evc-jacobi shows both phases.

::: figure fig:evc-jacobi {fig=c1-evc-jacobi width=0.8}
$\operatorname{off}(A)$ after each rotation of the cyclic Jacobi method, for a random symmetric $8 \times 8$ matrix; the dotted lines end the sweeps of 28 rotations. After each sweep $\operatorname{off}(A)$ is $5.4$, $2.6$, $0.29$, $8.4 \cdot 10^{-3}$, $1.5 \cdot 10^{-6}$ and $5 \cdot 10^{-14}$.
:::

A sweep costs about $6 n^{3}$ multiplications with the eigenvectors, and six to ten sweeps are usual, so Jacobi is slower than tridiagonalization followed by QR. It survives for two reasons. Its rotations are independent in groups, which suits parallel machines. And it finds the small eigenvalues of some matrices to high relative accuracy, where the QR method gives only absolute accuracy [@golubvanloan2013, Section 8.5].

::: check chk:evc-sturm
1. Compute the Sturm count at $x = 0$ for the tridiagonal matrix with diagonal $(1, -2, 1)$ and off-diagonal $(1, 1)$.
2. Bisection starts on an interval of length 8. How many steps give an eigenvalue to $10^{-10}$?
3. A symmetric $3 \times 3$ matrix has $\operatorname{off}(A)^{2} = 6$ and largest off-diagonal entry $a_{12} = \sqrt{2}$. What is $\operatorname{off}(A')^{2}$ after the rotation in the plane $(1, 2)$?
:::
