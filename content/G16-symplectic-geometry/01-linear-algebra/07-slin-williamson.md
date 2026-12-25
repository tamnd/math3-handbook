---
title: The normal form of an ellipsoid
---

Orthogonal maps bring a positive definite quadratic form to a sum of squares, and the half axes of its ellipsoid are the invariants. Symplectic maps are a different group. They can make one half axis longer if they make another one shorter. This section finds which numbers survive. They are areas, not lengths.

## Areas instead of half axes

::: theorem thm:slin-williamson (Williamson) {lean="none: planned for the Lean file of this chapter"}
Let $Q$ be a positive definite quadratic form on $\mathbb{R}^{2n}$. There are a matrix $P \in \operatorname{Sp}(2n)$ and numbers $0 < r_1 \le \dots \le r_n$ with
$$ Q(Pz) = \sum_{j=1}^n \frac{|z_j|^2}{r_j^2} , \qquad |z_j|^2 = q_j^2 + p_j^2 . $$ {#eq:slin-williamson}
The numbers $r_j$ are unique. If $Q(z) = \langle Sz, z \rangle$, then the eigenvalues of $J_0S$ are $\pm i/r_j^2$.
:::

::: proof
Let $S$ be the symmetric matrix of $Q$, and let $B = S^{1/2}J_0S^{1/2}$. This matrix is skew and invertible. A real eigenvalue of a skew matrix is $0$, so $B$ has none. By @cor:spec-real-normal-form there are an orthonormal basis $x_1, \dots, x_n, y_1, \dots, y_n$ and numbers $d_1 \ge \dots \ge d_n > 0$ with $Bx_j = d_jy_j$ and $By_j = -d_jx_j$. Let $R$ be the orthogonal matrix with these columns, and let $D = \operatorname{diag}(d_1, \dots, d_n, d_1, \dots, d_n)$. Then $R^{\mathsf T}BR = DJ_0 = J_0D$. Put
$$ P = S^{-1/2}RD^{1/2} . $$ {#eq:slin-williamson-map}
We get $P^{\mathsf T}SP = D^{1/2}R^{\mathsf T}RD^{1/2} = D$, which is @eq:slin-williamson with $r_j^2 = 1/d_j$. Also $B^{-1} = -S^{-1/2}J_0S^{-1/2}$, and so
$$ P^{\mathsf T}J_0P = -D^{1/2}(R^{\mathsf T}BR)^{-1}D^{1/2} = -D^{1/2}(DJ_0)^{-1}D^{1/2} = J_0 . $$
So $P$ is symplectic. Equal numbers $d_j$ do no harm, because the basis need not be unique.

Now let $P$ be any symplectic matrix with $P^{\mathsf T}SP = D$ of the form above. By @eq:slin-matrix-tests $J_0P^{\mathsf T} = P^{-1}J_0$, so $J_0D = P^{-1}(J_0S)P$. The matrix $J_0D$ has the eigenvalues $\pm id_j$, and $J_0S$ has the same ones. So $Q$ determines the $d_j$ with their multiplicities.
:::

The right side of @eq:slin-williamson is the **Williamson normal form** of $Q$. The set $E = \{ Q < 1 \}$ is an open ellipsoid. In the new coordinates it is $E(\pi r_1^2, \dots, \pi r_n^2)$, where
$$ E(a_1, \dots, a_n) = \Bigl\{ z \in \mathbb{C}^n : \sum_{j=1}^n \frac{\pi|z_j|^2}{a_j} < 1 \Bigr\} . $$ {#eq:slin-ellipsoid}
The number $a_j = \pi r_j^2$ is the area of the disc in which this ellipsoid meets the plane of $z_j$. These areas have a meaning in mechanics. The flow of $Q$ turns the plane of $z_j$ by $z_j \mapsto e^{-2it/r_j^2}z_j$, which has the period $\pi r_j^2$. So the areas are the periods of the normal modes.

::: example ex:slin-half-axes (Half axes 1, 2, 3, 4)
Let $Q = \sum_j (q_j^2/a_j^2 + p_j^2/b_j^2)$, so the ellipsoid has the half axes $a_j$ and $b_j$ along the coordinates. The map $q_j \mapsto \sqrt{a_j/b_j}\,q_j$, $p_j \mapsto \sqrt{b_j/a_j}\,p_j$ is symplectic and gives $Q = \sum_j |z_j|^2/(a_jb_j)$. So $r_j^2 = a_jb_j$. In $\mathbb{R}^4$ take the half axes $1, 2, 3, 4$. If $1$ and $2$ belong to the first pair and $3$ and $4$ to the second, then $r_1^2 = 2$ and $r_2^2 = 12$. With the pairs $(1, 3)$ and $(2, 4)$ they are $3$ and $8$. An orthogonal map takes one of these ellipsoids to the other, but no symplectic linear map does.
:::

::: example ex:slin-tilted (A form with a mixed term)
Let $Q = 2q_1^2 + 2q_1q_2 + 2q_2^2 + p_1^2 + p_2^2$. The matrix $K = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ of the part in $q$ has the eigenvalues $3$ and $1$. The rotation by $45$ degrees, used for $q$ and for $p$ at the same time, is in $U(2)$. It gives $3q_1^2 + p_1^2 + q_2^2 + p_2^2$. So the half axes of the first pair are $1/\sqrt3$ and $1$, and $r_1^2 = 1/\sqrt3 = .577$ and $r_2^2 = 1$. @fig:slin-williamson shows sections of this ellipsoid. The section by the plane of $q_1$ and $p_1$ has the area $\pi/\sqrt2 = 2.221$, which is neither $\pi r_1^2 = 1.814$ nor $\pi r_2^2 = 3.142$.
:::

::: figure fig:slin-williamson {fig=g16-slin-williamson width=1.0}
Sections of the ellipsoid $2q_1^2 + 2q_1q_2 + 2q_2^2 + p_1^2 + p_2^2 < 1$ through its center. (a) The plane of $q_1$ and $q_2$: the axes of the ellipse are not the coordinate axes. (b) The plane of $q_1$ and $p_1$. (c), (d) After a symplectic map to the normal form the sections by the planes of $z_1$ and $z_2$ are discs of the areas $\pi r_1^2 = 1.814$ and $\pi r_2^2 = 3.142$.
:::

The theorem gives a method. The code finds the numbers $r_j$ from the eigenvalues of the symmetric matrix $-B^2$, which are the numbers $1/r_j^4$, each twice.

::: algorithm alg:slin-williamson (The numbers of Williamson)
Input: the positive definite symmetric matrix $S$ of $Q$. Output: $r_1^2 \le \dots \le r_n^2$.

1. Compute $S^{1/2}$ from the eigenvalues and eigenvectors of $S$.
2. Compute $B = S^{1/2}J_0S^{1/2}$ and the symmetric matrix $-B^2 = B^{\mathsf T}B$.
3. Sort the $2n$ eigenvalues of $-B^2$ from large to small, and take each second one, $m_1 \ge \dots \ge m_n$.
4. Return $r_j^2 = 1/\sqrt{m_j}$.
:::

```go file=examples/G16/linear/linear.go region=williamson
// Williamson returns the numbers r_1^2 <= ... <= r_n^2 of the form
// Q(z) = <Sz, z>. The areas of the normal form are pi r_j^2.
func Williamson(s Mat) []float64 {
    root := Power(s, 0.5)
    b := Mul(root, J0(len(s)/2), root)
    m, _ := Eigen(Mul(T(b), b))
    sort.Sort(sort.Reverse(sort.Float64Slice(m)))
    var r2 []float64
    for j := 0; j < len(m); j += 2 {
        r2 = append(r2, 1/math.Sqrt(m[j]))
    }
    return r2
}
```

## The numbers grow with the ellipsoid

::: corollary cor:slin-williamson-monotone (Monotone areas) {lean="none: rests on the theorem of Williamson"}
Let $Q$ and $Q'$ be positive definite quadratic forms on $\mathbb{R}^{2n}$ with $\{ Q < 1 \} \subseteq \{ Q' < 1 \}$. Then $r_j \le r_j'$ for each $j$.
:::

::: proof
The inclusion means $Q' \le Q$, since both forms scale with the square. Extend $Q$ to $\mathbb{C}^{2n}$ by $Q(x + iy) = Q(x) + Q(y)$, and extend $Q'$ in the same way. Let $h(y) = \langle iJ_0y, y \rangle$ be the Hermitian form of the Hermitian matrix $iJ_0$. The matrix $T = S^{-1/2}(iJ_0)S^{-1/2} = -iB^{-1}$ is Hermitian and has the eigenvalues $\pm r_j^2$. So its eigenvalue with the number $k \le n$ in decreasing order is $r_{n+1-k}^2$. In @thm:man-courant-fischer we put $x = S^{1/2}y$. Then $\langle Tx, x \rangle = h(y)$ and $|x|^2 = Q(y)$, so
$$ r_{n+1-k}^2 = \max_{\dim X = k}\ \min_{0 \ne y \in X}\ \frac{h(y)}{Q(y)} , \qquad 1 \le k \le n , $$ {#eq:slin-minimax}
where $X$ runs through the complex subspaces of $\mathbb{C}^{2n}$. Take an $X$ for which the maximum for $Q$ is attained. The value is positive, so $h > 0$ on $X$ without $0$. There $h/Q \le h/Q'$. So the minimum for $Q'$ on this $X$ is at least $r_{n+1-k}^2$, and the maximum for $Q'$ is too.
:::

For half axes along the coordinates this says only that products of larger numbers are larger. The point is that it holds for all positions of the two ellipsoids. The next section gives a second reason for $r_1 \le r_1'$.

If $Q$ is not definite, the eigenvalues of $J_0S$ come in groups $\lambda, -\lambda, \bar\lambda, -\bar\lambda$, and $J_0S$ need not be diagonalizable. Williamson [@williamson1936] found the normal forms of all real quadratic Hamiltonians. We state this without proof and do not use it.

::: check chk:slin-williamson
1. Find $r_1$ for $Q = q^2 + 9p^2$ on $\mathbb{R}^2$, and a symplectic $P$ that gives the normal form.
2. Which of the numbers $r_1$, $r_2$, $r_1r_2$ of an ellipsoid in $\mathbb{R}^4$ can you read off from its volume $\frac12\pi^2r_1^2r_2^2$?
3. An ellipsoid $E \subset \mathbb{R}^4$ lies in the ball $B^4(2)$ and contains $B^4(1)$. What do you know about $r_1$ and $r_2$?
:::
