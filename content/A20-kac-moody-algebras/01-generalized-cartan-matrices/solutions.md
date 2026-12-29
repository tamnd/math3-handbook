---
title: Solutions
---

## Check yourself

::: answer chk:gcmx-opening

1. $P_3 (2, 1) = (4 - 4, -2 + 2) = (0, 0)$, and $P_3 (1, 1) = (-2, 1)$.
2. $P_4 (-1, -1) = (-2 + 3, 3 - 2) = (1, 1) \ge 0$. So $v$ is in the cone, and it has $x < 0$ and $y < 0$, as the text says.
3. The conditions are $2x - y \ge 0$ and $-2x + 2y \ge 0$, that is $x \le y \le 2x$. They force $x \ge 0$ and then $y \ge 0$. So the cone is the wedge between the lines of $(1, 1)$ and $(1, 2)$, and it lies in the positive quadrant. This is the matrix of $B_2$, of finite type.
:::

::: answer chk:gcmx-matrices

1. The first is not one: $a_{12} = -1$ but $a_{21} = 0$. The second is one, with the label $(5, 1)$ on its edge. The third is not one, since $a_{11} = 1$.
2. Here $|a_{21}| = 3 \ge |a_{12}| = 1$. So there are three lines with the arrow at vertex $2$, and $\alpha_2$ is the short root.
3. $C = A^T$ has the rows $(2, -1, 0)$, $(-1, 2, -2)$, $(0, -1, 2)$. Now $|a_{23}| = 2$, so the arrow points to $2$: the diagram is $1 - 2 \Leftarrow 3$, which is the diagram of $C_3$.
:::

::: answer chk:gcmx-symmetrizable

1. @eq:gcmx-sym gives $-d_2 = -4 d_1$, so $D = \operatorname{diag}(1, 4)$ and $B = D^{-1} A$ has the rows $(2, -1)$ and $(-1, \frac{1}{2})$.
2. The edge $\{1, 2\}$ gives $d_2 = d_1 = 1$. The edge $\{2, 3\}$ gives $a_{23} d_3 = a_{32} d_2$, that is $-d_3 = -2$. So $D = \operatorname{diag}(1, 1, 2)$. The short root has the largest $d_i = 2/(\alpha_i, \alpha_i)$.
3. The products around the triangle are $a_{12} a_{23} a_{31} = -a$ and $a_{21} a_{32} a_{13} = -b$. By @prop:gcmx-cycles the matrix is symmetrizable exactly when $a = b$.
:::

::: answer chk:gcmx-trichotomy

1. For the first, $v = (1, 2)$ gives $Av = (0, -1)$, so it is of indefinite type by @cor:gcmx-vector-test; also $ab = 5$. For the second, $v = (1, 2)$ gives $Av = (0, 0)$, so it is of affine type.
2. Each row of $A$ has $2$ and two entries $-1$, so $Av = 0$, and part 2 of @cor:gcmx-vector-test applies. This is $A_2^{(1)}$.
3. $A(5, 3) = (1, 1) > 0$, and $A^T (5, 3) = (10 - 3, -15 + 6) = (7, -9)$. Part 2 of the theorem compares types, not vectors. The vector $(3, 5)$ gives $A^T (3, 5) = (1, 1) > 0$.
:::

::: answer chk:gcmx-forms

1. $P_4$ is symmetric, so $D = I$ and $B = P_4$. For $v = (1, 1)$ we get $v^T B v = 2 - 3 - 3 + 2 = -2$.
2. The new matrix $N'$ has the same zero entries as $N$, so it is irreducible, and $N \le N'$ with $N \ne N'$. Part 1 of @lem:gcmx-monotone gives $\rho(N) < \rho(N')$. From $P_1$, the entry $a_{12} = -2$ gives $B_2$, of finite type, and $a_{12} = -4$ gives $A_2^{(2)}$, of affine type.
3. The triangle is of affine type, since $(1, 1, 1)$ is in its kernel. On two vertices it has the submatrix $A_2$, which is of finite type by @prop:gcmx-affine-submatrix. If it contained a matrix $B'$ of affine type there, @lem:gcmx-monotone would give $2 = \rho(2I - B') \le \rho(2I - A_2) < 2$.
:::

::: answer chk:gcmx-classification

1. $E_6^{(2)}$ is $0 - 1 - 2 \Leftarrow 3 - 4$ with the marks $1, 2, 3, 2, 1$. The rule reads $2 = 2$ at $0$, $4 = 1 + 3$ at $1$, $6 = 2 + 2 \cdot 2$ at $2$, where the arrow points, $4 = 3 + 1$ at $3$, and $2 = 2$ at $4$. $D_4^{(3)}$ is $0 - 1 \Lleftarrow 2$ with the marks $1, 2, 1$. The rule reads $2 = 2$ at $0$, $4 = 1 + 3 \cdot 1$ at $1$, and $2 = 2$ at $2$.
2. In step (g), $p = 2$, $q = 3$ and $r = 7 \ge 6$, so it contains $T_{2,3,6} = E_8^{(1)}$. It is larger, so it is of indefinite type by @cor:gcmx-contains. It is $E_{10}$ of @sec:gcmx-hyperbolic.
3. Step (e), with $m = 3$: the path $p_0, \dots, p_3$ carries $C_3^{(1)}$. Here the path is $C_3^{(1)}$ itself, so it is of affine type and not in the finite list.
:::

::: answer chk:gcmx-marks

1. The vector $(1, 2, 1)$ is in the kernel of $A$, and $(1, 1, 1)$ is in the kernel of $A^T$, whose rows are $(2, -2, 0)$, $(-1, 2, -1)$ and $(0, -2, 2)$. So $h = 4$ and $h^\vee = 3$, as in the row $C_\ell^{(1)}$ with $\ell = 2$.
2. $c = A\theta = (6 - 6, -3 + 4) = (0, 1)$, so $\hat a_{10} = 0$ and $\hat a_{20} = -1$. Since $c_2 = 1$ and $\theta_2 = 2$, $(\theta, \theta) = (\alpha_2, \alpha_2)$, so $\hat a_{02} = -1$ and $\hat a_{01} = 0$. In the order $0, 1, 2$ the rows of $\hat A$ are $(2, 0, -1)$, $(0, 2, -3)$ and $(-1, -1, 2)$. This is $0 - 2 \Rrightarrow 1$, that is $G_2^{(1)}$, with the marks $1, 3, 2$.
3. By @eq:gcmx-transposes, the marks of $(B_\ell^{(1)})^T$ are the marks $1, 1, 2, \dots, 2, 1$ of $A_{2\ell-1}^{(2)}$, with $\ell + 1$ entries. Their sum is $3 + 2(\ell - 2) = 2\ell - 1$. The marks of $(A_{2\ell-1}^{(2)})^T$ are those of $B_\ell^{(1)}$, with the sum $2 + 2(\ell - 1) = 2\ell$.
:::

::: answer chk:gcmx-hyperbolic

1. Yes, since $ab = 6 \ge 5$, and it is compact hyperbolic, since its proper submatrices are $(2)$.
2. $E_4$ is the path $1, 3, 4, 2$, which is $A_4$, with $\det = 5$. For $E_5$, expand along the row of the end vertex $5$: $\det E_5 = 2 \det E_4 - \det(A_2 \times A_1) = 10 - 6 = 4$. Both agree with $9 - n$. $E_5$ is $D_5$, with $\det D_5 = 4$.
3. With $a_{12} = -2$, $v = (1, 1, 1)$ gives $Av = (-1, 0, 0)$, so the type is indefinite (@cor:gcmx-vector-test). Its proper connected subdiagrams are $B_2$, $A_2$ and $A_1$, all of finite type. So it is compact hyperbolic. It is the matrix of @ex:gcmx-not-symmetrizable.
:::

::: answer chk:gcmx-next

1. The relation $[h_i, e_j] = a_{ij} e_j$: the row index belongs to $h_i$ and the column index to $e_j$, as in @eq:gcmx-entry.
2. For example $P_1$ of finite type, $P_2$ of affine type and $P_4$ of indefinite type.
3. For $A_1^{(1)}$: $\delta = \alpha_0 + \alpha_1$ and $K = h_0 + h_1$. For $A_2^{(2)}$: $\delta = 2\alpha_0 + \alpha_1$ and $K = h_0 + 2h_1$.
:::

## Exercises

::: solution exr:gcmx-size-two
For an indecomposable matrix with $a_{12} = -a$ and $a_{21} = -b$, the Perron root is $\sqrt{ab}$ (@sec:gcmx-trichotomy), so it is of finite type exactly when $ab \le 3$. This gives $(a, b) = (1, 1)$, which is $A_2$; $(1, 2)$ and $(2, 1)$, which are $B_2$ in its two numberings; and $(1, 3)$ and $(3, 1)$, which are $G_2$ in its two numberings. The decomposable matrix $2I$ has two blocks $(2)$ of finite type; it is $A_1 \times A_1$. So there are six matrices of four types.
:::

::: solution exr:gcmx-transpose-type

1. $2I - A$ has the rows $(0, -a_{12})$ and $(-a_{21}, 0)$, so its characteristic polynomial is $t^2 - a_{12} a_{21}$. The transpose gives the same. If $A$ is indecomposable, the Perron roots agree, and part 1 of @thm:gcmx-trichotomy gives the same type. If not, $A = A^T = 2I$.
2. $G_2^T$ has the rows $(2, -1)$ and $(-3, 2)$, and $w = (3, 5)$ gives $G_2^T w = (1, 1)$.
:::

::: solution exr:gcmx-marks-p3
The kernel of $A$ is given by $2x - 4y = 0$, so the marks are $(2, 1)$. $A^T$ has the rows $(2, -1)$ and $(-4, 2)$, its kernel is given by $2x - y = 0$, and the comarks are $(1, 2)$. So $h = h^\vee = 3$. @eq:gcmx-sym gives $-4 d_2 = -d_1$, so $d = (1, \frac{1}{4})$ and $a_i / d_i = (2, 4)$, which is proportional to $(1, 2)$. The row $A_2^{(2)}$ of the table, with $a_{01} = -4$, has the same numbers.
:::

::: solution exr:gcmx-zero-entry

1. Condition 3 fails. @eq:gcmx-sym for $i = 1$, $j = 2$ reads $0 \cdot d_2 = -d_1$, so $d_1 = 0$.
2. Since $a_{12} = 0$, the Serre relation says $[e_1, e_2] = 0$. Apply $\operatorname{ad} f_2$ and the Jacobi identity: $0 = [f_2, [e_1, e_2]] = [[f_2, e_1], e_2] + [e_1, [f_2, e_2]]$. The first term is $0$, since $[e_1, f_2] = 0$. The second is $[e_1, -h_2] = [h_2, e_1] = a_{21} e_1 = -e_1$. So $e_1 = 0$, and the generator $e_1$ is lost.
:::

::: solution exr:gcmx-trees

1. For $n = 1$ take $D = (1)$. Let $n \ge 2$, let $\ell$ be a leaf with the neighbour $p$, and let $A'$ be $A$ without row and column $\ell$. Its diagram is a tree, so by induction there are $d_i > 0$, $i \ne \ell$, with @eq:gcmx-sym for $A'$. Put $d_\ell = d_p a_{\ell p} / a_{p \ell} > 0$. Then @eq:gcmx-sym holds for the pair $(\ell, p)$, and for $(\ell, j)$ with $j \ne p$ both sides are $0$.
2. Here $a_{10} = -2$, $a_{01} = -1$, $a_{\ell-1, \ell} = -2$ and $a_{\ell, \ell-1} = -1$. @eq:gcmx-sym gives $d_1 = 2 d_0$, then equal $d_i$ along the single edges, and $d_\ell = d_{\ell-1}/2$. So $d = (1, 2, \dots, 2, 1)$. The marks are $(1, 2, \dots, 2, 1)$, so $a_i / d_i = (1, 1, \dots, 1)$, which are the comarks in the table.
:::

::: solution exr:gcmx-minors
Let $J$ be a nonempty set of indices. After a relabelling, $A_J$ is block diagonal, with the indecomposable blocks $A_{J_1}, \dots, A_{J_s}$ (@sec:gcmx-matrices), so $\det A_J$ is the product of their determinants. If $A$ is of finite type, each block is of finite type by part 3 of @cor:gcmx-contains, also for $J$ the set of all indices. If $A$ is of affine type and $J$ is proper, each block is of finite type by @prop:gcmx-affine-submatrix. A block of finite type has a positive determinant by part 3 of @thm:gcmx-trichotomy. Finally $\det A = 0$ for affine type, since $A$ has rank $n - 1$.
:::

::: solution exr:gcmx-path
Put $\theta = k\pi/(n+1)$ and $v_j = \sin(j\theta)$, with $v_0 = \sin 0 = 0$ and $v_{n+1} = \sin(k\pi) = 0$. Then $(Nv)_j = v_{j-1} + v_{j+1} = 2 \sin(j\theta) \cos\theta$, by the formula for $\sin(x - y) + \sin(x + y)$. Also $v_1 = \sin\theta \ne 0$, so $v$ is an eigenvector for $2\cos\theta$. These $n$ eigenvalues are distinct, so they are all eigenvalues of $N$. The largest is $2\cos(\pi/(n+1))$, with the eigenvector $\sin(j\pi/(n+1)) > 0$. So the Perron root is $2\cos(\pi/(n+1)) < 2$, and $A_n$ is of finite type. As $n$ grows, it tends to $2$, the Perron root of the cycle $A_n^{(1)}$, which contains the path.
:::

::: solution exr:gcmx-det-tree
Fix $p$ and $q$ and put $f(r) = \det T_{p,q,r}$. Expanding along the last vertex of a path, as in the proof of @prop:gcmx-e10, gives $\det A_k = 2 \det A_{k-1} - \det A_{k-2}$, so $\det A_k = k + 1$, also for the empty matrix $A_0$ with $\det = 1$. Now $T_{p,q,1}$ is a path of $p + q - 1$ vertices, so $f(1) = p + q$. For $r \ge 2$ expand along the end vertex of the arm of $r$ vertices:
$$ f(r) = 2 f(r - 1) - f(r - 2) , $$
where $f(0)$ means the determinant after the removal of the whole arm with its centre. What is left are two paths of $p - 1$ and $q - 1$ vertices, so $f(0) = pq$. The differences $f(r) - f(r-1)$ are constant, so $f(r) = pq + r(p + q - pq)$, which is the formula. Now $E_n = T_{2,3,n-3}$ gives $6 + 5(n - 3) - 6(n - 3) = 9 - n$, and $D_n = T_{2,2,n-2}$ gives $4 + 4(n - 2) - 4(n - 2) = 4$.
:::

::: solution exr:gcmx-star
Order $p \le q \le r$; the tree is connected, so the matrix is indecomposable. If $p \ge 3$, then $s \le 1$, with equality only for $(3, 3, 3)$. If $p = 2$ and $q \ge 4$, then $s \le 1$, with equality only for $(2, 4, 4)$. If $p = 2$ and $q = 3$, then $s > 1$ exactly for $r \le 5$, and $s = 1$ for $r = 6$. If $p = q = 2$, then $s > 1$. So $s > 1$ gives $D_{r+2}$, $E_6$, $E_7$ and $E_8$, of finite type by @thm:gcmx-classification. The case $s = 1$ gives $E_6^{(1)}$, $E_7^{(1)}$ and $E_8^{(1)}$, of affine type. If $s < 1$, @exr:gcmx-det-tree gives $\det T_{p,q,r} < 0$. A matrix of finite type has a positive determinant and one of affine type has determinant $0$, so the type is indefinite.
:::

::: solution exr:gcmx-dl-marks
The vertices $0$ and $1$ are joined to $2$, the vertices $\ell - 1$ and $\ell$ to $\ell - 2$, and $2, \dots, \ell - 2$ form a path. All edges are single. At the four leaves the rule reads $2 \cdot 1 = 2$. At an inner vertex of the path it reads $2 \cdot 2 = 2 + 2$. At vertex $2$ it reads $4 = 1 + 1 + 2$, and in the same way at $\ell - 2$. For $\ell = 4$ the vertex $2$ has the four leaves as neighbours, and $4 = 1 + 1 + 1 + 1$. The sum is $4 + 2(\ell - 3) = 2\ell - 2$, the Coxeter number of $D_\ell$, as part 3 of @prop:gcmx-highest-root says.
:::

::: solution exr:gcmx-ade

1. For $n = 1$, $M = (0)$ has the one eigenvalue $0 < 2$, and $G = A_1$. Let $n \ge 2$. Then $A = 2I - M$ is a symmetric generalized Cartan matrix with entries $0$ and $-1$ off the diagonal, and it is indecomposable since $G$ is connected. Its $N$ is $M$. By @thm:gcmx-trichotomy, the Perron root of $M$ is less than $2$ exactly when $A$ is of finite type. By @thm:gcmx-classification its diagram is in the finite list, and it has single edges only. This leaves $A_n$, $D_n$, $E_6$, $E_7$ and $E_8$.
2. In the same way, the Perron root is $2$ exactly for the affine diagrams with single edges: the cycles $A_\ell^{(1)}$ with $\ell \ge 2$, $D_\ell^{(1)}$, $E_6^{(1)}$, $E_7^{(1)}$ and $E_8^{(1)}$.
:::

::: solution exr:gcmx-count-three
Let $A$ be hyperbolic of size $3$ and $a_{ij} \ne 0$. The submatrix on $\{i, j\}$ is indecomposable and proper, so it is of finite or affine type, and $a_{ij} a_{ji} \le 4$. So $|a_{ij}| \le 4$. The program runs through all matrices of size $3$ with entries $0, -1, \dots, -4$ off the diagonal and condition 3. It keeps the connected ones of indefinite type whose submatrices of size $2$ are not of indefinite type. Then it keeps one matrix of each class under the six renumberings. The test `TestHyperbolicThree` in `examples/A20/cartan` does this. It finds $123$ classes, $31$ of them compact, which are the numbers of [@carbone2010] for rank $3$. It also finds that $44$ of the $123$ are symmetrizable.
:::

::: solution exr:gcmx-signature
The size $n$ is at least $2$, since $(2)$ is of finite type. $B = D^{-1} A$ is symmetric. Fix $i$, and let $V_i$ be the hyperplane $x_i = 0$. On $V_i$ the form $x^T B x$ is given by the submatrix $B'$ without row and column $i$. After a relabelling, $B'$ is block diagonal, and each block belongs to an indecomposable proper principal submatrix of $A$, which is of finite or affine type. By part 2 of @thm:gcmx-form each block is positive semidefinite. So $x^T B x \ge 0$ on $V_i$.

Choose an orthonormal basis of eigenvectors of $B$. The eigenvectors for the negative eigenvalues span a space $W$ on which the form is negative definite. If $\dim W \ge 2$, then $W \cap V_i$ has dimension at least $2 + (n - 1) - n = 1$, and a vector $x \ne 0$ in it has $x^T B x < 0$ and $x^T B x \ge 0$. So $B$ has at most one negative eigenvalue. By part 2 of @thm:gcmx-form, $B$ is not positive semidefinite, so it has exactly one.

Let $Bv = 0$ with $v \ne 0$, and choose $i$ with $v_i \ne 0$. Then $\mathbb{R}^n = V_i \oplus \mathbb{R} v$. For $x = y + tv$ with $y \in V_i$ we get $x^T B x = y^T B y + 2t v^T B y + t^2 v^T B v = y^T B y \ge 0$. So $B$ would be positive semidefinite, which is false. So $0$ is not an eigenvalue.
:::

::: solution exr:gcmx-e10-lattice

1. $E_{10}$ is symmetric with $2$ on the diagonal, so $(x, x) = 2 \sum_i x_i^2 + 2 \sum_{i < j} a_{ij} x_i x_j$ is even. A linear map $\varphi$ is $x \mapsto c^T x$ with $c_i = \varphi(\alpha_i) \in \mathbb{Z}$. We need $E_{10} y = c$. Since $\det E_{10} = -1$, the inverse $E_{10}^{-1}$ is minus the adjugate matrix, with integer entries. So $y = E_{10}^{-1} c \in L$, and it is unique.
2. Vertex $9$ ends the long arm of $E_9$, as vertex $0$ ends it in $E_8^{(1)}$ (@ex:gcmx-e8-marks). So $\delta = (2, 3, 4, 6, 5, 4, 3, 2, 1, 0)$. For $i \le 9$, $(\delta, \alpha_i)$ is row $i$ of $E_9 \delta'$, where $\delta'$ omits the last entry, so it is $0$. Next $(\delta, \alpha_{10}) = -\delta_9 = -1$, and $(\delta, \delta) = \sum_i \delta_i (\delta, \alpha_i) = 0$.
3. For $i \le 8$, $(\alpha_i, \alpha_{10}) = 0$, since vertex $10$ is joined only to $9$, and $(\alpha_i, \delta) = 0$ by part 2. So the two spans are orthogonal, and their matrices are the submatrix $E_8$ and $\begin{pmatrix} 0 & -1 \\ -1 & 2 \end{pmatrix}$. They span $L$, since $\alpha_9 = \delta - \sum_{i \le 8} \delta_i \alpha_i$. The ten vectors are a basis, since the determinant of their matrix is $1 \cdot (-1) \ne 0$.
:::

::: solution exr:gcmx-rank-bound
Let $A$ be hyperbolic with $n \ge 11$ vertices. We find a contradiction. A subdiagram is the diagram of a principal submatrix.

*Step 1.* If $A$ contains a matrix $B'$ of affine type on a set $J$, then $|J| \ge n - 1$, and for $|J| = n - 1$ the submatrix $A_J$ is $B'$. Indeed, if $|J| \le n - 2$, add a vertex $k$ joined to $J$. Then $A_{J \cup \{k\}}$ is indecomposable and proper, and it contains $B'$ on fewer vertices. By part 1 of @cor:gcmx-contains it is of indefinite type, which is not allowed. For $|J| = n - 1$ the same part says that $A_J$ is $B'$ or of indefinite type.

*Step 2.* Since $n - 1 \ge 10$, $A$ contains no affine diagram with at most $9$ vertices. Steps (a), (c) and (d) of @lem:gcmx-exclusion use diagrams with at most $5$ vertices. So each edge has one or two lines, with the other entry $-1$, and each vertex has at most three neighbours. Step (e) with $m = 1$ shows that no end of a double edge has three neighbours.

*Step 3: no cycle.* Take a shortest cycle, on a set $Z$ of $k$ vertices. It has no chord, so $A_Z$ contains $A_{k-1}^{(1)}$, and $k \ge n - 1 \ge 10$ by Step 1. If $k = n$, then $A$ is a cycle. It is not $A_{n-1}^{(1)}$, so it has a double edge $pq$. With the next two vertices $p', p''$ beyond $p$ and the next vertex $q'$ beyond $q$, we get the path $p'' - p' - p = q - q'$, which contains $F_4^{(1)}$ or $E_6^{(2)}$ by step (f). If $k = n - 1$, the last vertex $x$ has one neighbour $c$ in $Z$, since two neighbours would give a cycle of at most $k/2 + 2 < k$ vertices. Then $x$, $c$ and the three nearest vertices of $Z$ on each side of $c$ contain $T_{2,4,4} = E_7^{(1)}$. Both cases contradict Step 2.

*Step 4.* So $A$ is a tree. Call each vertex with three neighbours, and each double edge, a *feature*. Without features $A$ is $A_n$. With one feature it is a path with one double edge or some $T_{p,q,r}$. Steps (f) and (g) show that it is then of finite type or contains one of $F_4^{(1)}$, $E_6^{(2)}$, $E_6^{(1)}$, $E_7^{(1)}$, $E_8^{(1)}$. These have at most $9$ vertices. So $A$ has at least two features.

*Step 5.* Let $f$ and $g$ be features with no feature on the path between them. Step (c) or (e) gives an affine diagram on a set $J(f, g)$: the path from $f$ to $g$, with the two other neighbours of $f$ and of $g$ if these are vertices. By Step 1, $|J(f, g)| \ge n - 1$.

Suppose that there are three features. Then some feature has two such partners. To see this, take a feature $f$ and a partner $g$ of $f$, and walk from $g$ to a third feature. The first feature after $g$ on the walk is a partner of $g$. If this feature is $f$, the next feature on the walk is a second partner of $f$. Call the feature with two partners $g$, and call its partners $f$ and $h$. In a tree, the paths from $g$ to $f$ and to $h$ leave $g$ in different directions, since the vertex where they part would be a feature between. With Step 2, this shows that $J(f, g)$ and $J(g, h)$ share only $g$ and its neighbours, at most $4$ vertices. So $n \ge 2(n - 1) - 4$, and $n \le 6$.

*Step 6.* So there are exactly two features $f, g$. Put $J = J(f, g)$, with the affine diagram $B'$ on it. If $J$ has all $n$ vertices, then $A$ and $B'$ are trees on the same vertices, so they have the same edges. An edge with more lines in $A$ would be a third feature or would have the entries $-2, -2$. So $A = B'$, which is of affine type. Hence $|J| = n - 1$ and $A_J = B'$. The last vertex $x$ is joined to one vertex $c$ of $J$. There is no third feature, so the edge $xc$ is single and $c$ is a leaf of $B'$. Two cases remain.

- $c$ is the end $p_0$ of a double edge $p_0 p_1$ of $B'$. The next two edges $p_1 p_2$ and $p_2 p_3$ of the path are single, since $|J| \ge 10$. So $x - p_0 = p_1 - p_2 - p_3$ contains $F_4^{(1)}$ or $E_6^{(2)}$ by step (f).
- $c$ is an outer neighbour of a branch point $b$. Let $c'$ be the other one, and $b, s_1, \dots, s_5$ the start of the path toward the other feature. It has single edges, since $|J| \ge 10$. Then $x, c, c', b, s_1, \dots, s_5$ carry the tree $T_{2,3,6} = E_8^{(1)}$.

Both contradict Step 2. So no hyperbolic diagram has more than $10$ vertices.
:::

::: solution exr:gcmx-lean
The lemma `CartanMatrix.E_det` rewrites the determinant of `CartanMatrix.E n` as an expression in `n`, under a side condition on `n` that `norm_num` proves. Then `norm_num` evaluates it. This proof was checked with Mathlib at the commit `fc4f59e`.

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Tactic

example : (CartanMatrix.E 8).det = 1 ∧ (CartanMatrix.E 10).det = -1 := by
  constructor
  · rw [CartanMatrix.E_det (by norm_num)]
    norm_num
  · rw [CartanMatrix.E_det (by norm_num)]
    norm_num
```
:::
