---
title: The Golub-Reinsch algorithm
---

After @alg:svdc-bidiagonalize the singular values of $A$ are those of the bidiagonal matrix $B$. Golub and Reinsch found them by the shifted QR algorithm on $T = B^{\mathsf T} B$, carried out on $B$ itself [@golub1970]. With the refinements of this section, their method is the QR path of the dense SVD in LAPACK.

## The implicit step

A QR step on $T$ with the shift $\mu$ factors $T - \mu I = Q R$ and replaces $T$ by $R Q + \mu I = Q^{\mathsf T} T Q$. The Golub-Reinsch step never forms $T$. It applies rotations to $B$ from the two sides and keeps $B$ bidiagonal, apart from one extra entry, the bulge. The first rotation $G_1$ acts on columns 1 and 2. It is the rotation that the QR step on $T$ would use first, so it is chosen from the first column of $T - \mu I$, which is $(d_1^{2} - \mu, \; d_1 f_1, \; 0, \dots, 0)^{\mathsf T}$. It creates the bulge $b_{21}$. A rotation of rows 1 and 2 removes it and creates $b_{13}$. A rotation of columns 2 and 3 removes that one and creates $b_{32}$, and so on, until the bulge leaves at the bottom (@fig:svdc-bulge).

::: figure fig:svdc-bulge {fig=c3-svdc-bulge width=0.95}
One implicit step on the $5 \times 5$ matrix with $d = (5, 4, 3, 2, 1)$ and all $f_i = 1$. Each frame shows the matrix after one rotation, of two columns or of two rows. The diagonal and the superdiagonal are grey, and the bulge is the accent cell marked $+$. After the eight rotations $B$ is bidiagonal again, and $f_4$ has dropped from 1 to 0.089.
:::

::: proposition prop:svdc-implicit-shift (The implicit step is a QR step) {lean="none: the proof rests on the implicit Q theorem, thm:qra-implicit-q, which is also not stated, and on the uniqueness of the QR factorization, which Mathlib does not have"}
Let $B$ be an upper bidiagonal matrix of order $n$ with all $d_i$ and $f_i$ nonzero, let $T = B^{\mathsf T} B$, and let $\mu$ not be an eigenvalue of $T$. Let $T - \mu I = Q R$ be a QR factorization. Let $\bar B = \bar U^{\mathsf T} B \bar V$ be upper bidiagonal, with $\bar U$ and $\bar V$ orthogonal and $\bar V e_1 = \pm Q e_1$. Then
$$ \bar B^{\mathsf T} \bar B = D Q^{\mathsf T} T Q D $$ {#eq:svdc-implicit}
for a diagonal matrix $D$ with entries $\pm 1$.
:::

The proof is @exr:svdc-implicit-shift. Both sides are tridiagonal, orthogonally similar to $T$ and generated from the same first vector, so the Lanczos recurrence of Chapter 10 (@eq:arn-lanczos) makes them agree. The rotations after $G_1$ act on columns $2, \dots, n$, so $\bar V e_1 = G_1 e_1$, which is $\pm Q e_1$ by the choice of $G_1$.

## Shift, deflation and the whole algorithm

The shift is the [[wilkinson-shift|Wilkinson shift]] of $T$ (@def:evc-wilkinson-shift): the eigenvalue of the trailing $2 \times 2$ block of $T$ that is closer to its last diagonal entry $t_{nn}$. This block involves only $d_{n - 1}$, $d_n$, $f_{n - 2}$ and $f_{n - 1}$. As in the symmetric QR algorithm, $f_{n - 1}$ then goes to 0 fast, and we deflate. A superdiagonal entry with
$$ \lvert f_i \rvert \le \varepsilon_{\mathrm{mach}} \bigl( \lvert d_i \rvert + \lvert d_{i + 1} \rvert \bigr) $$ {#eq:svdc-deflate}
is set to 0, which splits $B$ into two blocks. Here $\varepsilon_{\mathrm{mach}} = 2^{-52} = 2u$ is the machine epsilon. The test is relative to the neighbours, not to $\lVert B \rVert_2$. It keeps every singular value to an absolute accuracy of about $\varepsilon_{\mathrm{mach}} \lVert B \rVert_2$. Demmel and Kahan give a sharper test that also keeps the small values to high relative accuracy [@demmel1990]. Each step works on the last unreduced block.

A zero diagonal entry needs care, since the shifted step assumes $B$ unreduced and $T$ nonsingular. If $d_i = 0$, rotations of rows $i$ and $j$ for $j = i + 1, i + 2, \dots$ carry $f_i$ to the right and out of the block. If $i$ is the last index of the block, rotations of columns carry $f_{i - 1}$ up and out instead. Row $i$ or column $i$ becomes zero, and the block splits with a zero singular value.

::: algorithm alg:svdc-golub-reinsch (The Golub-Reinsch algorithm)
1. repeat at most $30n$ times, then stop with an error:
2. | set $f_i \leftarrow 0$ for every $i$ with @eq:svdc-deflate
3. | find the last unreduced block $lo, \dots, hi$; if there is none, return the $\lvert d_i \rvert$
4. | if some $\lvert d_i \rvert \le \varepsilon_{\mathrm{mach}} \lVert B \rVert$ in the block: set $d_i \leftarrow 0$, rotate $f_i$ out (or $f_{i - 1}$ if $i = hi$), and go to line 2
5. | $\mu \leftarrow$ the Wilkinson shift of the block
6. | if $\mu \le \varepsilon_{\mathrm{mach}} d_{lo}^{2}$: one zero-shift step on the block, and go to line 2
7. | $(y, z) \leftarrow (d_{lo}^{2} - \mu, \; d_{lo} f_{lo})$
8. | for $k = lo, \dots, hi - 1$:
9. | | rotate columns $k$, $k + 1$ of $B$ and $V$ so that $(y, z)$ becomes $(r, 0)$
10. | | rotate rows $k$, $k + 1$ of $B$, and columns of $U$, so that $b_{k + 1, k}$ becomes 0
11. | | if $k < hi - 1$: $(y, z) \leftarrow (b_{k, k + 1}, \; b_{k, k + 2})$
:::

Each step costs $O(n)$ flops on $B$, and $6m$ or $6n$ flops for each rotation applied to $U$ or $V$. @fig:svdc-convergence shows `GolubReinsch` on a $10 \times 8$ matrix: 16 steps find the 8 singular values. On the first block, $\lvert f_7 \rvert$ falls from $2 \cdot 10^{-3}$ to $2 \cdot 10^{-8}$ and then below $10^{-22}$, the cubic rate of the Wilkinson shift on a symmetric matrix. The singular values agree with those of LAPACK to $10^{-14}$, and `TestAgainstJacobi` compares them with the one-sided Jacobi SVD of A1.

::: figure fig:svdc-convergence {fig=c3-svdc-convergence width=0.9}
The Golub-Reinsch algorithm on a $10 \times 8$ matrix. The dots show $\lvert f_{\mathrm{last}} \rvert$, the last superdiagonal entry of the active block, after each step. Each run is labelled by that entry, from $f_7$ down to $f_1$. A run ends when the entry passes the deflation test @eq:svdc-deflate. The dashed line marks $\varepsilon_{\mathrm{mach}}$.
:::

By @thm:svdc-perturbation and the stability of rotations, the whole algorithm computes the singular values of $A + E$ with $\lVert E \rVert_2$ a modest multiple of $u \lVert A \rVert_2$. Each $\sigma_i$ has an absolute error of about $u \sigma_1$.

## Small singular values to high relative accuracy

For a bidiagonal matrix more is true. Its singular values are determined to high relative accuracy by its entries, small ones included.

::: theorem thm:svdc-demmel-kahan (Demmel and Kahan) {lean="none: the proof uses the minimax characterization of the ordered singular values and a scaling of the entries one at a time, and Mathlib has no ordered singular values"}
Let $B$ be upper bidiagonal with singular values $\sigma_1 \ge \dots \ge \sigma_n$. Let $\tilde B$ have the entries $\alpha_{ij} b_{ij}$ with $\alpha_{ij} \ne 0$, and let $\alpha = \prod \max(\lvert \alpha_{ij} \rvert, 1/\lvert \alpha_{ij} \rvert)$ over the $2n - 1$ entries. Then the singular values $\tilde \sigma_i$ of $\tilde B$ satisfy $\sigma_i / \alpha \le \tilde \sigma_i \le \alpha \sigma_i$.
:::

If every entry has a relative error of at most $\eta$, then $\alpha \le (1 - \eta)^{1 - 2n}$, about $1 + 2 n \eta$. To gain from this, the algorithm must change each entry only by small relative amounts. A shifted step subtracts $\mu$ and can lose the small values. The zero-shift step with $\mu = 0$ can be written so that every new entry is computed by products, quotients and square roots of sums of squares, with no subtraction. Demmel and Kahan showed that it computes all the singular values with a relative error bounded by a modest function of $n$ times $u$ [@demmel1990]. `ZeroShiftStep` is this step, and line 6 uses it when the shift is negligible. For the graded matrix with $d_i = 10^{-2(i - 1)}$ and $f_i = 10^{1 - 2i}$, $n = 8$, the singular values run from about 1 down to about $10^{-14}$. The test `TestZeroShift` checks that their computed product equals $\lvert \det B \rvert = \prod \lvert d_i \rvert$ to $10^{-13}$.

A1 gave another method, the one-sided Jacobi SVD (@alg:svd-jacobi). It rotates pairs of columns of $A$ until they are orthogonal, and the column norms are then the singular values. It is simpler and slower than Golub-Reinsch, and it is also accurate in a relative sense for some badly scaled matrices.

::: check chk:svdc-golub-reinsch
1. Which entries of $B$ does the first rotation of an implicit step depend on?
2. Why does the deflation test compare $f_i$ with its neighbours $d_i$ and $d_{i + 1}$ and not with $\lVert B \rVert$?
3. Why does the zero-shift step keep high relative accuracy while the shifted step may not?
:::
