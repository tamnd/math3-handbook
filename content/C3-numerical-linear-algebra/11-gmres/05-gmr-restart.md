---
title: Restarts and short recurrences
---

Step $k$ of GMRES needs all $k$ basis vectors, and $k$ steps cost about $2 n k^2$ operations. For a large matrix and a slow convergence this is too much, so in practice one restarts.

::: definition def:gmr-restarted (Restarted GMRES)
**Restarted GMRES**, or GMRES($m$), runs $m$ steps of GMRES from $x_0$, replaces $x_0$ by $x_m$, and repeats. Each $m$ steps form a cycle.
:::

::: lean def:gmr-restarted
:::

The storage is $m + 1$ vectors, and a cycle costs about $2 n m^2$ operations besides the $m$ products. The residual still does not increase, since each cycle starts from the last iterate. But each cycle forgets the Krylov space of the one before, and the method can stall.

::: proposition prop:gmr-stagnation (Stagnation on the cyclic shift) {lean="none: the statement needs the Krylov spaces of the cyclic shift for every k < n and the run of GMRES(m) through its restarts, a long computation on indices that is not done here"}
Let $S$ be the cyclic shift of order $n$, with $S e_j = e_{j + 1}$ for $j < n$ and $S e_n = e_1$, and let $b = e_1$, $x_0 = 0$. Then GMRES has $r_k = e_1$ for $k < n$ and $r_n = 0$. GMRES($m$) with $m < n$ never changes $x_0$.
:::

::: proof
$\mathcal{K}_k(S, e_1)$ is spanned by $e_1, \dots, e_k$, so $S \mathcal{K}_k$ is spanned by $e_2, \dots, e_{k + 1}$. For $k < n$ this space is orthogonal to $b = e_1$. So the best $S x$ is 0, $x_k = 0$ and $r_k = e_1$. At $k = n$, $S \mathcal{K}_n = \mathbb{R}^n$ and $r_n = 0$. A cycle of GMRES($m$) ends with $x_m = 0$, so the next cycle starts from the same point.
:::

All eigenvalues of $S$ are $n$th roots of unity. For $\deg p < n$ the mean of $p$ over the $n$th roots of unity is $p(0) = 1$, so every $p \in \mathcal{P}_k^0$ with $k < n$ has $\max \lvert p(\lambda_i) \rvert \ge 1$. Here the eigenvalue bound is sharp, and $S$ is even normal.

@fig:gmr-restart shows a typical case. The matrix is $h^2$ times the centered difference matrix of $-\Delta u + w (u_x + u_y)$ on the $30 \times 30$ grid, $n = 900$. To reduce the residual by $10^{-6}$, full GMRES needs 77 products, GMRES(20) needs 127, GMRES(10) needs 189 and GMRES(5) needs 244. These counts leave out the one product per cycle that forms the new residual. Full GMRES stores 78 vectors and GMRES(5) stores 6. The best $m$ trades storage and orthogonalization against products, and it depends on the problem; a smaller $m$ is sometimes even faster.

::: figure fig:gmr-restart {fig=c3-gmr-restart width=0.85}
GMRES($m$) for $m = 5, 10, 20$ and full GMRES on the convection-diffusion matrix of the $30 \times 30$ grid with $w = 5$, against the number of products with $A$. The count leaves out the one product per cycle that forms the new residual. The labels sit where each curve reaches $10^{-6}$.
:::

## The full orthogonalization method

A second way to choose $x_k \in x_0 + \mathcal{K}_k$ is the Galerkin condition $r_k \perp \mathcal{K}_k$.

::: definition def:gmr-fom (Full orthogonalization method)
The **full orthogonalization method**, FOM, takes $x_k = x_0 + V_k y_k$ with $H_k y_k = \beta e_1$, when $H_k$ is nonsingular.
:::

::: lean def:gmr-fom
:::

Then $V_k^{\mathsf T} r_k = \beta e_1 - H_k y_k = 0$ by @eq:gmr-residual. FOM is the Arnoldi analogue of conjugate gradients, and for symmetric positive definite $A$ it is conjugate gradients. Its residual norm is $h_{k + 1, k} \lvert e_k^{\mathsf T} y_k \rvert$, and it is linked to GMRES by the cosines of @prop:gmr-givens-residual [@saad2003]:
$$ \lVert r_k^{\mathrm{F}} \rVert = \frac{\lVert r_k^{\mathrm{G}} \rVert}{\lvert c_k \rvert} , \qquad \lvert c_k \rvert = \Bigl( 1 - \frac{\lVert r_k^{\mathrm{G}} \rVert^2}{\lVert r_{k - 1}^{\mathrm{G}} \rVert^2} \Bigr)^{1/2} . $$ {#eq:gmr-fom}
When GMRES stagnates, $c_k = 0$, $H_k$ is singular and FOM has no iterate. When GMRES makes good progress, the two are close. So FOM can run on the rotations of GMRES and watch $\lvert \gamma_{k + 1} / c_k \rvert$.

::: algorithm alg:gmr-fom (FOM)
1. $r_0 \leftarrow b - A x_0$, $\gamma_1 \leftarrow \lVert r_0 \rVert$, $v_1 \leftarrow r_0 / \gamma_1$
2. for $k = 1, 2, \dots$
3. | lines 3 to 5 of @alg:gmr-gmres
4. | if $c_k \ne 0$ and $\lvert \gamma_{k + 1} \rvert \le \mathrm{tol} \cdot \lVert b \rVert \, \lvert c_k \rvert$, leave the loop
5. solve $H_k y = \gamma_1 e_1$, $x_k \leftarrow x_0 + V_k y$
:::

The Go function `FOM` returns the residual norms $h_{k + 1, k} \lvert e_k^{\mathsf T} y_k \rvert$, and the test `TestFOM` checks @eq:gmr-fom.

## Short recurrences

Conjugate gradients uses three terms and stores a few vectors, yet it is optimal. Is there such a method for every matrix? Faber and Manteuffel answered no [@faber1984]. Let $d(A)$ be the degree of the minimal polynomial of $A$, and let $A^{\dagger}$ be the adjoint of $A$ in an inner product $\langle \cdot , \cdot \rangle$ on $\mathbb{C}^n$.

::: theorem thm:gmr-faber-manteuffel (Faber and Manteuffel) {lean="none: the statement is about recurrences of a given length for every starting vector, which the text defines only informally"}
Let $s \ge 0$. Consider the iterates that minimize the error in the norm of $\langle \cdot , \cdot \rangle$ over $x_0 + \mathcal{K}_k(A, r_0)$. They satisfy a recurrence with $s + 2$ terms for every $r_0$ if and only if $d(A) \le s + 2$ or $A^{\dagger} = q(A)$ for a polynomial $q$ of degree at most $s$.
:::

For $s = 1$ the second condition says $A^{\dagger} = \alpha A + \gamma I$. In the Euclidean inner product this means that $A$ is normal with its eigenvalues on a line, such as a shifted multiple of a Hermitian matrix. For a general nonsymmetric matrix one must choose: optimal with long recurrences, as GMRES, or short recurrences without a minimum, as the methods of @sec:gmr-bicg [@liesen2013].

::: check chk:gmr-restart
1. Why does GMRES($m$) never move on the cyclic shift when $m < n$?
2. What happens to FOM when GMRES stagnates?
3. What does the Faber-Manteuffel theorem say for a nonnormal matrix?
:::
