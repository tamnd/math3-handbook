---
title: The roots of the classical algebras
---

For $\mathfrak{sl}_n$ the diagonal matrices served as $H$. In the algebra of skew-symmetric matrices the only diagonal matrix is $0$. We first change the model of $\mathfrak{so}_m$ so that $H$ becomes diagonal.

## One model for $\mathfrak{so}_m$ and $\mathfrak{sp}_{2n}$

For a square matrix $S$, the matrices $x$ with $x^TS + Sx = 0$ form a Lie algebra (@def:lalg-classical). It is $\mathfrak{so}_m$ for $S = I$ and $\mathfrak{sp}_{2n}$ for $S = J_n$. We write $i' = n + i$ for $1 \leq i \leq n$ and $o = 2n + 1$, and use the following forms $B$. In Chapter 1 the letter of the form was $\beta$, which is a root here.

- for $\mathfrak{so}_{2n}$, the symmetric form with $B(e_i, e_{i'}) = B(e_{i'}, e_i) = 1$ and all other values $0$, so $S = \begin{bmatrix} 0 & I \\ I & 0 \end{bmatrix}$;
- for $\mathfrak{so}_{2n+1}$, the same values, with one more basis vector $e_o$ and $B(e_o, e_o) = 1$;
- for $\mathfrak{sp}_{2n}$, the alternating form with $B(e_i, e_{i'}) = 1 = -B(e_{i'}, e_i)$, so $S = J_n$ as in Chapter 1.

How is it related to skew-symmetric matrices? In $\mathbb{C}^{2n}$ with the standard form $\mathbf{v}^T\mathbf{w}$ and the standard basis $u_1, \dots, u_{2n}$, the vectors
$$ e_k = \tfrac{1}{\sqrt2}(u_k + iu_{n+k}), \qquad e_{k'} = \tfrac{1}{\sqrt2}(u_k - iu_{n+k}) $$ {#eq:rtsp-change-basis}
have $e_k^Te_k = \tfrac12(1 - 1) = 0$ and $e_k^Te_{k'} = \tfrac12(1 + 1) = 1$. Let $P$ be the matrix with these columns, and with one more column $u_o$ when $m$ is odd. Then $P^TP = S$, and by Chapter 1 the map $x \mapsto P^{-1}xP$ is an isomorphism from the skew-symmetric matrices onto the algebra of $S$. This needs $i \in \mathbb{C}$. Over $\mathbb{R}$ the two algebras are not isomorphic for $m \geq 3$. The skew-symmetric matrix $E_{n+k,k} - E_{k,n+k}$ maps $u_k$ to $u_{n+k}$ and $u_{n+k}$ to $-u_k$. So it has $e_k$ as an eigenvector with the eigenvalue $-i$, and $e_{k'}$ with the eigenvalue $i$. In the new model it is $-i(E_{kk} - E_{k'k'})$, a diagonal matrix.

In all three cases let $H$ be the set of the matrices
$$ h = \sum_{i=1}^n h_i(E_{ii} - E_{i'i'}), \qquad \varepsilon_i(h) = h_i . $$ {#eq:rtsp-classical-h}
So $e_i$ has the weight $\varepsilon_i$, $e_{i'}$ has the weight $-\varepsilon_i$, and $e_o$ has the weight $0$. We have $\dim H = n$.

## The four lists

::: proposition prop:rtsp-classical-roots (Roots of the classical algebras) {lean="none: a computation of the roots of the classical algebras; Mathlib does not have them"}
Let $L$ be one of the algebras in the table, over $\mathbb{C}$, with $H$ the diagonal matrices of trace $0$ for $\mathfrak{sl}_{n+1}$, and $H$ as in @eq:rtsp-classical-h for the others. Then $H$ is a maximal toral subalgebra of dimension $n$, and the roots are those in the table.

| $L$ | Condition | Roots, with $i \neq j$ | Number |
| --- | --- | --- | --- |
| $\mathfrak{sl}_{n+1}$ | $n \geq 1$ | $\varepsilon_i - \varepsilon_j$ | $n(n + 1)$ |
| $\mathfrak{so}_{2n+1}$ | $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ and $\pm\varepsilon_i$ | $2n^2$ |
| $\mathfrak{sp}_{2n}$ | $n \geq 1$ | $\pm\varepsilon_i \pm \varepsilon_j$ and $\pm2\varepsilon_i$ | $2n^2$ |
| $\mathfrak{so}_{2n}$ | $n \geq 2$ | $\pm\varepsilon_i \pm \varepsilon_j$ | $2n(n - 1)$ |

In $\pm\varepsilon_i \pm \varepsilon_j$ all four choices of signs occur.
:::

::: proof
The algebra $\mathfrak{sl}_{n+1}$ is @ex:rtsp-sln-roots. Let $L$ be one of the other three. It is semisimple by @ex:kill-semisimple.

*$H$ is maximal toral.* Each $h \in H$ is diagonal and lies in $L$, since $B(he_i, e_{i'}) + B(e_i, he_{i'}) = h_i - h_i = 0$ and $he_o = 0$. So $\operatorname{ad} h$ is diagonalizable on $\mathfrak{gl}_m$, and on the invariant subspace $L$ as well (@lem:inv-restriction-diagonalizable). So $H$ is toral. Let $x \in L$ commute with $H$. Then $x$ maps each weight space of $\mathbb{C}^m$ into itself. The weights $\pm\varepsilon_1, \dots, \pm\varepsilon_n$, and $0$ when $m$ is odd, are different, so these spaces are the lines of the basis vectors. So $x$ is diagonal, with entries $d_i$, $d_{i'}$, $d_o$. The condition $B(xe_i, e_{i'}) + B(e_i, xe_{i'}) = 0$ gives $d_{i'} = -d_i$, and $2B(xe_o, e_o) = 0$ gives $d_o = 0$. So $x \in H$.

*Root vectors.* The following matrices lie in $L$ and are eigenvectors of every $\operatorname{ad} h$. The indices satisfy $i \neq j$, and in the rows with $\varepsilon_i + \varepsilon_j$ we take $i < j$.

| Root | Vector in $\mathfrak{so}_m$ | Vector in $\mathfrak{sp}_{2n}$ |
| --- | --- | --- |
| $\varepsilon_i - \varepsilon_j$ | $E_{ij} - E_{j'i'}$ | $E_{ij} - E_{j'i'}$ |
| $\varepsilon_i + \varepsilon_j$ | $E_{ij'} - E_{ji'}$ | $E_{ij'} + E_{ji'}$ |
| $-\varepsilon_i - \varepsilon_j$ | $E_{j'i} - E_{i'j}$ | $E_{j'i} + E_{i'j}$ |
| $\varepsilon_i$, $-\varepsilon_i$ | $E_{io} - E_{oi'}$, $E_{i'o} - E_{oi}$, for $m = 2n + 1$ | none |
| $2\varepsilon_i$, $-2\varepsilon_i$ | none | $E_{ii'}$, $E_{i'i}$ |

We check the second row. The matrix $x = E_{ij'} \mp E_{ji'}$ maps $e_{j'}$ to $e_i$ and $e_{i'}$ to $\mp e_j$, and the other basis vectors to $0$. The only pair that gives a condition is $e_{j'}, e_{i'}$:
$$ B(xe_{j'}, e_{i'}) + B(e_{j'}, xe_{i'}) = B(e_i, e_{i'}) \mp B(e_{j'}, e_j) = 1 \mp B(e_{j'}, e_j) . $$
In the symmetric case $B(e_{j'}, e_j) = 1$, and the upper sign gives $0$. In the alternating case $B(e_{j'}, e_j) = -1$, and the lower sign gives $0$. The two places $(i, j')$ and $(j, i')$ both have the weight $\varepsilon_i + \varepsilon_j$, so $x$ is an eigenvector. The other rows are checked in the same way.

*There are no other roots.* The functions in the table are different and not $0$, so these vectors and a basis of $H$ are linearly independent. We count the pairs. The first three rows give $n(n - 1) + 2 \cdot \tfrac12n(n - 1) = 2n(n - 1)$ vectors, and the last rows give $2n$ more in their cases. So together with $H$ there are $2n(n - 1) + n = n(2n - 1)$ independent elements in $\mathfrak{so}_{2n}$, and $2n(n - 1) + 2n + n = n(2n + 1)$ in $\mathfrak{so}_{2n+1}$ and $\mathfrak{sp}_{2n}$. These are the dimensions of the algebras (@prop:lalg-classical-dimensions). So the vectors form a basis of $L$, and every root is in the list.
:::

## Coroots and lengths

The coroots follow from @alg:rtsp-root-spaces. For $\varepsilon_i$ in $\mathfrak{so}_{2n+1}$ the computation is that of @ex:rtsp-root-so3. In terms of the elements $a_i = E_{ii} - E_{i'i'}$ of $H$ they are
$$ h_{\varepsilon_i - \varepsilon_j} = a_i - a_j, \qquad h_{\varepsilon_i + \varepsilon_j} = a_i + a_j, \qquad h_{\varepsilon_i} = 2a_i, \qquad h_{2\varepsilon_i} = a_i . $$ {#eq:rtsp-classical-coroots}
By @prop:kill-classical the Killing form is $(m - 2)\operatorname{tr}(xy)$ on $\mathfrak{so}_m$ and $(2n + 2)\operatorname{tr}(xy)$ on $\mathfrak{sp}_{2n}$, and $\operatorname{tr}(a_ia_j) = 2\delta_{ij}$. So $t_{\varepsilon_i}$ is $\tfrac{1}{2(m-2)}a_i$ or $\tfrac{1}{4(n+1)}a_i$, and
$$ (\varepsilon_i, \varepsilon_j) = \frac{\delta_{ij}}{2(m - 2)} \ \text{ in } \mathfrak{so}_m, \qquad (\varepsilon_i, \varepsilon_j) = \frac{\delta_{ij}}{4(n + 1)} \ \text{ in } \mathfrak{sp}_{2n} . $$ {#eq:rtsp-classical-form}
So $\varepsilon_1, \dots, \varepsilon_n$ is an orthogonal basis of $E$ with vectors of equal length. We can draw the roots in $\mathbb{R}^n$ with $\varepsilon_i$ as the standard basis, up to one common factor.

::: example ex:rtsp-so5 (The roots of $\mathfrak{so}_5$)
Here $n = 2$ and $m = 5$. The eight roots are $\pm\varepsilon_1$, $\pm\varepsilon_2$ and $\pm\varepsilon_1 \pm \varepsilon_2$ (@fig:rtsp-so5), and $2 + 8 = 10 = \dim\mathfrak{so}_5$. By @eq:rtsp-classical-form the short roots $\pm\varepsilon_i$ have $(\alpha, \alpha) = \tfrac16$, and the long ones have $\tfrac13$. The ratio of the lengths is $\sqrt2$. Take $\alpha = \varepsilon_2$ and $\beta = \varepsilon_1 - \varepsilon_2$. The string of $\beta$ along $\alpha$ is $\varepsilon_1 - \varepsilon_2$, $\varepsilon_1$, $\varepsilon_1 + \varepsilon_2$, so $r = 0$, $q = 2$ and $\langle\beta, \alpha\rangle = -2$. This agrees with $\beta(2a_2) = -2$. In the other direction $\langle\alpha, \beta\rangle = \varepsilon_2(a_1 - a_2) = -1$. The coroot of the sum $\alpha + \beta = \varepsilon_1$ is $2a_1$, but $h_\alpha + h_\beta = a_1 + a_2$. So coroots do not add as roots do.
:::

::: figure fig:rtsp-so5 {fig=a9-rtsp-so5 width=0.6}
The eight roots of $\mathfrak{so}_5$: four short roots $\pm\varepsilon_i$ on the axes and four long roots $\pm\varepsilon_1 \pm \varepsilon_2$ on the diagonals. Under each root stands its root vector, with $1' = 3$, $2' = 4$ and $o = 5$.
:::

::: example ex:rtsp-sp4 (The roots of $\mathfrak{sp}_4$)
The eight roots are $\pm2\varepsilon_1$, $\pm2\varepsilon_2$ and $\pm\varepsilon_1 \pm \varepsilon_2$ (@fig:rtsp-sp4). Now the roots on the axes are long, with $(\alpha, \alpha) = \tfrac{4}{12} = \tfrac13$, and the ones on the diagonals are short, with $\tfrac{2}{12} = \tfrac16$. The picture is that of $\mathfrak{so}_5$ turned by $45$ degrees, so the axes and the diagonals change places. Chapter 9 shows that the two algebras are isomorphic.
:::

::: figure fig:rtsp-sp4 {fig=a9-rtsp-sp4 width=0.6}
The eight roots of $\mathfrak{sp}_4$: four long roots $\pm2\varepsilon_i$ on the axes and four short roots $\pm\varepsilon_1 \pm \varepsilon_2$ on the diagonals. Under each root stands its root vector, with $1' = 3$ and $2' = 4$.
:::

::: example ex:rtsp-so4 (The roots of $\mathfrak{so}_4$)
The four roots $\pm(\varepsilon_1 - \varepsilon_2)$ and $\pm(\varepsilon_1 + \varepsilon_2)$ lie on two orthogonal lines (@fig:rtsp-so4). Neither the sum nor the difference of roots from different lines is a root, so the brackets between the two copies of $\mathfrak{sl}_2$ are $0$. Together they have dimension $6 = \dim\mathfrak{so}_4$. So $\mathfrak{so}_4 = S_{\varepsilon_1 - \varepsilon_2} \oplus S_{\varepsilon_1 + \varepsilon_2}$ is a direct sum of two ideals isomorphic to $\mathfrak{sl}_2$. This is the isomorphism of @prop:lalg-so4, read from the picture.
:::

::: figure fig:rtsp-so4 {fig=a9-rtsp-so4 width=0.45}
The four roots of $\mathfrak{so}_4$ on two orthogonal lines. Each line belongs to one ideal isomorphic to $\mathfrak{sl}_2$.
:::

## The small cases

- $\mathfrak{so}_2$ has dimension $1$, so it is abelian and not semisimple. The matrices $h_1(E_{11} - E_{22})$ are the whole algebra, and there are no roots. This is why the table asks for $n \geq 2$ in the last row.
- $\mathfrak{so}_3$ has the roots $\pm\varepsilon_1$, and $\mathfrak{sp}_2 = \mathfrak{sl}_2$ has the roots $\pm2\varepsilon_1$. In both cases $L = S_\alpha \cong \mathfrak{sl}_2$.

::: check chk:rtsp-classical
1. How many roots do $\mathfrak{so}_6$ and $\mathfrak{sl}_4$ have? Compare also the dimensions of $H$.
2. Find the string of $\varepsilon_1 - \varepsilon_2$ along $2\varepsilon_2$ in $\mathfrak{sp}_4$, and check it against the coroot.
3. Write down the root vectors of $\mathfrak{so}_4$ for $\varepsilon_1 + \varepsilon_2$ and $\varepsilon_1 - \varepsilon_2$, and check that they commute.
:::
