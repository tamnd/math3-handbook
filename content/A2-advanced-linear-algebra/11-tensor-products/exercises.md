---
title: Exercises
---

::: exercise exr:tp-coordinates {level=1}
In $F^2 \otimes F^3$ let $e_1, e_2$ and $f_1, f_2, f_3$ be the standard bases.

1. Write $(e_1 + 2e_2) \otimes (f_1 - f_3)$ in the basis $e_i \otimes f_j$, and as a $2 \times 3$ table of coefficients.
2. Write $t = 2\, e_1 \otimes f_1 + e_1 \otimes f_2 + 4\, e_2 \otimes f_1 + 2\, e_2 \otimes f_2$ as one pure tensor $v \otimes w$.
3. Is $e_1 \otimes f_1 + e_1 \otimes f_2 + e_2 \otimes f_2$ a pure tensor?
:::

::: exercise exr:tp-bilinear-check {level=1}
Which of these maps are bilinear? For each map that is not bilinear, give vectors at which a rule of @def:tp-bilinear fails.

1. $(x, y) \mapsto x^{\mathsf T} M y$ on $\mathbb{R}^n \times \mathbb{R}^n$, for a fixed $n \times n$ matrix $M$.
2. $(A, B) \mapsto AB - BA$ on pairs of $n \times n$ matrices.
3. $(x, y) \mapsto x + y$ on $\mathbb{R} \times \mathbb{R}$.
4. $(p, q) \mapsto p(1)\, q'(0)$ on pairs of real polynomials.
5. $(x, y) \mapsto \|x\|\, \|y\|$ on $\mathbb{R}^2 \times \mathbb{R}^2$, with the Euclidean length.
:::

::: exercise exr:tp-complexify {level=1}
Let $R = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$ with $0 < \theta < \pi$.

1. Show that $u = (1, -i)$ is an eigenvector of $R_{\mathbb{C}}$, and find its eigenvalue.
2. Write $u = x + iy$ with real $x$ and $y$, and check the formulas @eq:tp-real-plane.
3. Which plane does @prop:tp-real-plane give here, and what is the matrix of $R$ in the basis $x, y$?
:::

::: exercise exr:tp-strassen-expand {level=1}
Expand $M_1 + M_4 - M_5 + M_7$, $M_2 + M_4$ and $M_1 - M_2 + M_3 + M_6$ from @eq:tp-strassen-products, with the entry of $A$ on the left in each term. Check that they are the entries $C_{11}$, $C_{21}$ and $C_{22}$ of $AB$.
:::

::: exercise exr:tp-rank-2x2 {level=2}
A tensor in $F^2 \otimes F^2$ is $t = \sum_{i, j} t_{ij}\, e_i \otimes e_j$.

1. Prove that $t$ has rank 1 exactly when $t \ne 0$ and $t_{11} t_{22} - t_{12} t_{21} = 0$.
2. Find the rank of $e_1 \otimes e_2 - e_2 \otimes e_1$ and of $2\, e_1 \otimes e_1 + 6\, e_1 \otimes e_2 + e_2 \otimes e_1 + 3\, e_2 \otimes e_2$, and write each as a sum of that many pure tensors.
3. Over the field $\mathbb{F}_2$ with two elements, $\mathbb{F}_2^2 \otimes \mathbb{F}_2^2$ has 16 elements. How many of them are pure tensors?
:::

::: exercise exr:tp-kronecker-eigen {level=2}
1. Let $A = \begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix}$ and $B = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$. Find the eigenvalues of $A \otimes B$ and of $A \otimes I_2 + I_2 \otimes B$. Is $A \otimes B$ invertible?
2. Let $L$ be the $n \times n$ matrix with 2 on the diagonal, $-1$ next to the diagonal and 0 elsewhere. Its eigenvalues are $2 - 2\cos\bigl(k\pi/(n+1)\bigr)$ for $k = 1, \dots, n$. The matrix $L \otimes I_n + I_n \otimes L$ is the discrete Laplacian on an $n \times n$ grid of points. Find its eigenvalues, and its smallest eigenvalue for $n = 3$.
:::

::: exercise exr:tp-sylvester-solve {level=2}
Let $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ and $C = \begin{bmatrix} 3 & 4 \\ 3 & 4 \end{bmatrix}$.

1. For $B = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$, write the $4 \times 4$ matrix of the system @eq:tp-sylvester and solve $AX + XB = C$.
2. For $B' = \begin{bmatrix} -1 & 0 \\ 0 & 5 \end{bmatrix}$, show that $AX + XB' = C$ has infinitely many solutions, and find a matrix $C'$ for which $AX + XB' = C'$ has none. Explain both facts with @cor:tp-sylvester.
:::

::: exercise exr:tp-distributive {level=2}
Let $V_1$, $V_2$ and $W$ be finite-dimensional.

1. Prove the fourth isomorphism of @thm:tp-isomorphisms: there is exactly one linear map $\psi : (V_1 \oplus V_2) \otimes W \to (V_1 \otimes W) \oplus (V_2 \otimes W)$ with $\psi((v_1 + v_2) \otimes w) = (v_1 \otimes w, v_2 \otimes w)$, and it is an isomorphism. (Write $v_1 + v_2$ for the element $(v_1, v_2)$ of $V_1 \oplus V_2$.)
2. Deduce that $F^k \otimes W$ is isomorphic to the direct sum of $k$ copies of $W$.
:::

::: exercise exr:tp-unique {level=2}
Let $(T, \otimes)$ and $(T', \otimes')$ be two tensor products of $V$ and $W$, and let $\varphi : T \to T'$ and $\psi : T' \to T$ be the linear maps with $\varphi(v \otimes w) = v \otimes' w$ and $\psi(v \otimes' w) = v \otimes w$.

1. Apply the universal property of $T$ to the bilinear map $\otimes$ itself, and deduce that $\psi \circ \varphi$ is the identity of $T$.
2. Show that $\varphi$ is an isomorphism, which completes part 2 of @thm:tp-universal.
:::

::: exercise exr:tp-rank-matrix {level=2}
Prove @prop:tp-rank-matrix in detail.

1. If $t$ is a sum of $r$ pure tensors, show that its coefficient matrix $C$ has rank at most $r$.
2. If $\operatorname{rank} C = r$, use a basis of the column space of $C$ to write $t$ as a sum of $r$ pure tensors.
:::

::: exercise exr:tp-associative {level=2}
Prove the second isomorphism of @thm:tp-isomorphisms.

1. For fixed $w \in W$, find a linear map $L_w : U \otimes V \to U \otimes (V \otimes W)$ with $L_w(u \otimes v) = u \otimes (v \otimes w)$.
2. Show that $(x, w) \mapsto L_w(x)$ is bilinear on $(U \otimes V) \times W$, and deduce a linear map $\alpha$ with $\alpha((u \otimes v) \otimes w) = u \otimes (v \otimes w)$.
3. Show with bases that $\alpha$ is an isomorphism.
:::

::: exercise exr:tp-complexify-basis {level=2}
Prove @prop:tp-complex-basis in detail: show that $x$ and $y$ in part 1 are unique, that the tensors $1 \otimes e_k$ are independent over $\mathbb{C}$, and that the matrix of $T_{\mathbb{C}}$ is the matrix of $T$.
:::

::: exercise exr:tp-kronecker-eigen-proof {level=2}
Complete the proof of @prop:tp-kronecker-eigen. Show that $R \otimes R'$ is upper triangular with the diagonal entries $\lambda_i \mu_k$, and that the same similarity sends $A \otimes I_m + I_n \otimes B$ to an upper triangular matrix with the diagonal entries $\lambda_i + \mu_k$.
:::

::: exercise exr:tp-trace-cyclic {level=2}
Let $V$ and $W$ be finite-dimensional, $T : V \to W$ and $S : W \to V$.

1. Let $T = \Phi(\alpha \otimes w)$ and $S = \Phi(\gamma \otimes v)$ with $\alpha \in V^{*}$, $w \in W$, $\gamma \in W^{*}$ and $v \in V$. Compute $ST$ and $TS$ as images under $\Phi$, and show with @prop:tp-trace-contraction that $\operatorname{tr}(ST) = \operatorname{tr}(TS)$.
2. Deduce $\operatorname{tr}(ST) = \operatorname{tr}(TS)$ for all $S$ and $T$.
3. Show that $\operatorname{tr}(ABC) = \operatorname{tr}(CAB)$ for square matrices, and find $2 \times 2$ matrices with $\operatorname{tr}(ABC) \ne \operatorname{tr}(BAC)$.
:::

::: exercise exr:tp-sym-alt {level=2}
Let $V$ have the basis $e_1, \dots, e_n$ over a field in which $2 \ne 0$, and let $\sigma : V \otimes V \to V \otimes V$ be the swap $v \otimes w \mapsto w \otimes v$. Let $\mathrm{Sym}$ be the set of tensors with $\sigma t = t$ and $\mathrm{Alt}$ the set of tensors with $\sigma t = -t$.

1. Prove that $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$.
2. Show that the tensors $e_i \otimes e_j + e_j \otimes e_i$ with $i \le j$ form a basis of $\mathrm{Sym}$ and the tensors $e_i \otimes e_j - e_j \otimes e_i$ with $i < j$ a basis of $\mathrm{Alt}$. Find the two dimensions.
3. Under @eq:tp-matrices, which matrices correspond to $\mathrm{Sym}$ and to $\mathrm{Alt}$?
4. Over $\mathbb{F}_2$, show that $e_1 \otimes e_1$ lies in both sets. Which part of the proof of part 1 fails?
:::

::: exercise exr:tp-strassen-count {level=2}
1. Check that $T(n) = 7 n^{\log_2 7} - 6n^2$ satisfies $T(1) = 1$ and $T(n) = 7T(n/2) + 18(n/2)^2$ for $n = 2^k$.
2. Winograd's variant of Strassen's method uses 15 additions of blocks in place of 18. Solve the recurrence $T(n) = 7T(n/2) + 15(n/2)^2$, $T(1) = 1$, in the form $a n^{\log_2 7} + b n^2$.
3. With a cutoff $c = 2^j$, the count is $T_c(c) = 2c^3 - c^2$ and $T_c(n) = 7T_c(n/2) + 18(n/2)^2$ for $n > c$. Compute $T_c(1024)$ for $c = 1, 2, 4, \dots, 1024$, with a program or by hand, and find the best cutoff by this count. How does it compare with the cutoff that @fig:tp-strassen-speed suggests?
:::

::: exercise exr:tp-strassen-speed {level=2 compute=true}
The test `TestCrossover` in `examples/A2/strassen` measures `Plain` and `Strassen` and prints one line for each size. Run it on your computer with `STRASSEN_TIMES=1 GOMAXPROCS=1 go test -run TestCrossover -v ./A2/strassen/` from the folder `examples`.

1. Find the size from which Strassen's product is faster on your computer, and compare it with @fig:tp-strassen-speed.
2. Change the cutoff from 64 to 16, 32, 128 and 256, and repeat. Which cutoff is best at $n = 1024$?
3. Change the functions `add` and `sub` so that they write into a matrix that you allocate once for each level, and measure again.
:::

::: exercise exr:tp-lean-finrank {level=2 lean=true}
In Mathlib the tensor product of two modules is `TensorProduct R M N`, written `M ⊗[R] N`. The theorem `Module.finrank_tensorProduct` says that `finrank` of a tensor product is the product of the two values of `finrank`, and `Module.finrank_fin_fun` says that `finrank R (Fin n → R) = n`.

1. State and prove in Lean that `Module.finrank ℚ ((Fin 2 → ℚ) ⊗[ℚ] (Fin 3 → ℚ)) = 6`.
2. Explain which part of @thm:tp-basis this checks, and which part it does not.
:::

::: exercise exr:tp-lean-trace {level=3 lean=true}
In Mathlib, `A ⊗ₖ B` is the Kronecker product of matrices (after `open scoped Kronecker`), indexed by pairs, and `Matrix.trace_kronecker` is the rule 4 of @prop:tp-kronecker-rules.

1. Find `Matrix.trace_kronecker` and `Matrix.det_kronecker` in Mathlib and compare their statements with @prop:tp-kronecker-rules and @prop:tp-kronecker-det. Why does `det_kronecker` need a commutative ring and `trace_kronecker` does not?
2. Prove `Matrix.trace (A ⊗ₖ B) = Matrix.trace A * Matrix.trace B` for square matrices over a commutative ring without `trace_kronecker`. (The lemmas `Matrix.kronecker_apply`, `Fintype.sum_prod_type` and `Finset.sum_mul_sum` help.)
:::

::: exercise exr:tp-kron-rank {level=3}
1. Prove that $\operatorname{rank}(A \otimes B) = \operatorname{rank} A \cdot \operatorname{rank} B$ for matrices of any sizes. (Hint: write $A = P D Q$ with $P$ and $Q$ invertible and $D$ the matrix with $I_r$ in the top left corner and zeros elsewhere, and do the same for $B$.)
2. Deduce that $A \otimes B$ is invertible exactly when $A$ and $B$ are square and invertible.
:::

::: exercise exr:tp-rank-omega-proof {level=3}
Complete the proof of @thm:tp-rank-omega.

1. Put $B = I$ in $AB = \sum_{k=1}^{r} u_k(A)\, v_k(B)\, W_k$ and show that $r \ge m^2$.
2. Explain why the formula stays true when the entries of $A$ and $B$ are blocks.
3. Derive the recurrence for $C(k)$ and show that $C(k)/r^k \le 1 + sk$.
4. Treat the sizes $n$ that are not powers of $m$.
:::

::: exercise exr:tp-rank-r-vs-c {level=3}
Let $t = e_1 \otimes e_1 \otimes e_1 - e_1 \otimes e_2 \otimes e_2 - e_2 \otimes e_1 \otimes e_2 - e_2 \otimes e_2 \otimes e_1$ in $\mathbb{R}^2 \otimes \mathbb{R}^2 \otimes \mathbb{R}^2$. Write $t = e_1 \otimes S_1 + e_2 \otimes S_2$, where $S_1, S_2 \in \mathbb{R}^2 \otimes \mathbb{R}^2$ are read as $2 \times 2$ matrices by @eq:tp-matrices.

1. Check that $t = (e_1 + e_2) \otimes e_1 \otimes e_1 + (e_2 - e_1) \otimes e_2 \otimes e_2 - e_2 \otimes (e_1 + e_2) \otimes (e_1 + e_2)$, so that the rank of $t$ over $\mathbb{R}$ is at most 3.
2. Find $\det(sS_1 + uS_2)$ for real $s$ and $u$.
3. Suppose $t = a_1 \otimes M_1 + a_2 \otimes M_2$ with $a_k \in \mathbb{R}^2$ and matrices $M_k$ of rank at most 1. Find real $(s, u) \ne (0, 0)$ for which $sS_1 + uS_2$ is a multiple of $M_2$, and derive a contradiction with part 2. Conclude that $t$ has rank 3 over $\mathbb{R}$.
4. With $z = e_1 + i e_2$ and $\bar z = e_1 - i e_2$ in $\mathbb{C}^2$, show that $t = \tfrac12\, z \otimes z \otimes z + \tfrac12\, \bar z \otimes \bar z \otimes \bar z$. So $t$ has rank 2 over $\mathbb{C}$.
:::

::: exercise exr:tp-w-rank {level=3}
Prove that the tensor $t$ of @eq:tp-w-tensor has rank 3 over every field, so that the limit in @sec:tp-bases leaves the set of tensors of rank at most 2. (Hint: write $t = e_1 \otimes S_1 + e_2 \otimes S_2$ as in @exr:tp-rank-r-vs-c, and find all the matrices of rank at most 1 of the form $sS_1 + uS_2$.)
:::

::: exercise exr:tp-c-tensor-c {level=3}
Make $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ a complex vector space by the left factor, as in @def:tp-complexification, so that it is the complexification of the real plane $\mathbb{C}$.

1. Show that there is exactly one real linear map $\psi : \mathbb{C} \otimes_{\mathbb{R}} \mathbb{C} \to \mathbb{C}^2$ with $\psi(z \otimes w) = (zw, z\bar w)$, and that it is complex linear.
2. Compute $\psi$ on the real basis $1 \otimes 1$, $1 \otimes i$, $i \otimes 1$, $i \otimes i$, and prove that $\psi$ is an isomorphism.
3. Find the tensors that $\psi$ sends to $(1, 0)$ and to $(0, 1)$.
4. The operator $J$ of multiplication by $i$ on the real plane $\mathbb{C}$ has the matrix $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$. Show that the two tensors of part 3 are eigenvectors of $J_{\mathbb{C}}$, and find the eigenvalues.
:::

::: exercise exr:tp-winograd {level=4 source=winograd1971}
Prove that the tensor $\langle 2, 2, 2 \rangle$ of @eq:tp-matmul-tensor has rank exactly 7: no bilinear algorithm multiplies two $2 \times 2$ matrices with six products. Follow Winograd's paper. One way starts from a decomposition with six terms, chooses a product whose linear form in $A$ is not zero, and restricts $A$ to the kernel of that form, so that a bilinear map with fewer products is left. A count of the outputs that this map must still produce gives the contradiction.
:::

::: exercise exr:tp-alphatensor {level=4 source=fawzi2022 compute=true}
A decomposition of $\langle n, n, n \rangle$ with $r$ terms is three matrices $U$, $V$, $W$ of size $n^2 \times r$: column $k$ holds the coefficients of $u_k$, $v_k$ and $W_k$.

1. Write a program that checks a decomposition: for all $i, j, j', l, i', l'$ it compares $\sum_k U[(i, j), k]\, V[(j', l), k]\, W[(i', l'), k]$ with 1 when $j = j'$, $i = i'$ and $l = l'$, and with 0 otherwise. Let it work over the integers and modulo 2.
2. Test it on Strassen's decomposition, read from @fig:tp-strassen-products, and on the decomposition with 49 terms that two levels of Strassen's method give for $4 \times 4$ matrices.
3. Fawzi and others published their decompositions with their paper. Take the decomposition of $\langle 4, 4, 4 \rangle$ with 47 terms modulo 2 and check it with your program.
:::

## Talk about it

- A tensor with three indices is a box of numbers, and many statements about matrices fail for boxes: the rank is hard to compute, it depends on the field, and limits can raise it. Discuss which property of matrices you would miss most, and why the proofs for matrices do not carry over.
- Strassen's method is faster for large matrices but loses accuracy for some entries, and the faster algorithms for $\omega$ are never used. Discuss when a method with a smaller exponent is worth its cost in practice.
- Teach the identity $\operatorname{tr}(ST) = \operatorname{tr}(TS)$ to someone with the string pictures of @fig:tp-contraction, with no indices and no sums.
- Small project: draw the seven products of Strassen on a poster, as in @fig:tp-strassen-products, and show with colors how the four entries of $C$ collect them. Or measure Strassen's method on your computer (@exr:tp-strassen-speed) and show the plot of the crossover.
