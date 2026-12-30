---
title: Three algebras in low degrees
---

@lem:kmal-vacuum turns the definition into a finite computation in each degree. We use it on three matrices of size $2$ and compare the results with the free Lie algebra.

The program `examples/A20/kacmoody` computes $\mathfrak{n}_-$ of $\mathfrak{g}(A)$ for a generalized Cartan matrix $A$, one degree $-\beta$ at a time, in the order of the height. It does the following, with exact rational numbers.

1. The degree $-\alpha_i$ has the basis $f_i$, and $[e_j, f_i] = \delta_{ij}\alpha_i^\vee$.
2. For $\operatorname{ht}\beta \ge 2$, the candidates are the brackets $[f_i, b]$ with $b$ in the chosen basis of the degree $-(\beta - \alpha_i)$. They span the degree $-\beta$, since $\mathfrak{n}_-$ is spanned by brackets nested to the right.
3. Each candidate is stored as its list of images $[e_j, [f_i, b]]$, $j = 1, \dots, n$, in the lower degrees $-(\beta - \alpha_j)$. These images come from the lower degrees by
$$ [e_j, [f_i, b]] = \delta_{ij}[\alpha_i^\vee, b] + [f_i, [e_j, b]]. $$
4. By @lem:kmal-vacuum, a combination of candidates is $0$ in $\mathfrak{g}(A)$ exactly when all its images are $0$. Row reduction picks a basis among the candidates, and the rank is $\operatorname{mult}\beta = \operatorname{mult}(-\beta)$.

The program never forms $\tilde{\mathfrak{g}}(A)$ or $\mathfrak{r}$. It also gives the coordinates of every bracket, so its tests check antisymmetry and the Jacobi identity on basis elements of small height. The program takes @lem:kmal-vacuum as an input; no test proves the lemma. A number from it is a fact about one degree, proved by a finite exact computation. It says nothing about higher degrees, unless a whole height is empty.

For $\mathfrak{sl}_3$ the program finds the degrees $(1, 0)$, $(0, 1)$ and $(1, 1)$, each of dimension $1$, and nothing in height $3$. Then nothing appears in larger heights either, since each degree is spanned by brackets with the degrees one lower. This agrees with @thm:kmal-finite: $\dim \mathfrak{sl}_3 = 2 \cdot 3 + 2 = 8$.

For the affine matrix $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$, in every degree $(p, q)$ of height at most $12$, the program finds dimension $1$ when $|p - q| \le 1$ and $0$ otherwise. So the roots up to that height are the degrees $(k, k)$ and $(k, k \pm 1)$, all of multiplicity $1$, as @fig:kmal-grid-affine shows. Chapter 5 proves this pattern in all degrees.

::: figure fig:kmal-grid-affine {fig=a20-kmal-grid-affine width=0.85}
The positive degrees $(p, q)$ of height at most $12$ for $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$. Filled dots are roots, all of multiplicity $1$; they lie on the three lines $q = p$ and $q = p \pm 1$. Small open dots are degrees of dimension $0$ in which the free Lie algebra is not zero.
:::

Now take $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$, which is hyperbolic (@def:gcmx-hyperbolic). The swap of the indices is an automorphism of $A$, so $\operatorname{mult}(p, q) = \operatorname{mult}(q, p)$, and we list $p \le q$. The free Lie algebra on two letters has the dimensions given by Witt's formula (@exr:kmal-free-dims), and they are often larger. In the degree $(1, 4)$ the free algebra has one bracket, which Serre's relation kills, and the table shows more cases.

| $(p, q)$ | $\operatorname{mult}$ | free | $(p, q)$ | $\operatorname{mult}$ | free |
| --- | --- | --- | --- | --- | --- |
| $(1,1)$ | 1 | 1 | $(2,4)$ | 1 | 2 |
| $(1,2)$ | 1 | 1 | $(3,3)$ | 3 | 3 |
| $(1,3)$ | 1 | 1 | $(2,5)$ | 1 | 3 |
| $(2,2)$ | 1 | 1 | $(3,4)$ | 4 | 5 |
| $(1,4)$ | 0 | 1 | $(3,5)$ | 4 | 7 |
| $(2,3)$ | 2 | 2 | $(4,4)$ | 6 | 8 |

All other degrees $(p, q)$ with $p \le q$ and height from $2$ to $8$ have dimension $0$. The degree $(1, 4)$ is not a root, by the remark after @thm:kmal-serre. @fig:kmal-grid-hyperbolic draws the table.

::: example ex:kmal-hyperbolic-22 (The degree $(2, 2)$ by hand)
The free Lie algebra has dimension $1$ in the degree $(2, 2)$, spanned by $y = [e_2, [e_1, [e_1, e_2]]] = [e_2, x_2]$. By @eq:kmal-string-general with $a_{12} = -3$,
$$ [f_1, y] = [e_2, [f_1, x_2]] = [e_2, -2(-3 + 1)\, x_1] = 4\,[e_2, [e_1, e_2]]. $$
Now $[e_2, [e_1, e_2]] = -(\operatorname{ad} e_2)^2 e_1$, which is not zero by the remark after @thm:kmal-serre, since $2 \le -a_{21} = 3$. So $y \neq 0$ and $\operatorname{mult}(2, 2) = 1$.
:::

::: figure fig:kmal-grid-hyperbolic {fig=a20-kmal-grid-hyperbolic width=0.85}
The positive degrees $(p, q)$ of height at most $8$ for $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$, with the multiplicity written at each root. In this range, apart from the simple roots, the roots lie in the sector $p/3 \le q \le 3p$, and the multiplicities grow along the diagonal. Small open dots are degrees of dimension $0$ in which the free Lie algebra is not zero.
:::

These tables cannot tell whether two algebras are isomorphic. For that, Peterson and Kac proved conjugacy theorems for Cartan and Borel subalgebras of $\mathfrak{g}(A)$, "so that the Cartan matrix $A$ is an invariant of $\mathfrak{g}(A)$" [@petersonkac1983]. We state this only and do not use it; their paper works with a group attached to $\mathfrak{g}(A)$. Since the indices of a matrix carry no order, $\mathfrak{g}(A)$ determines $A$ only up to a relabelling (@sec:gcmx-matrices).

::: check chk:kmal-examples
Use the table to find $\dim \mathfrak{r} \cap \tilde{\mathfrak{g}}_{\alpha}$ for $\alpha = (2, 4)$, $(3, 4)$ and $(4, 4)$ for the hyperbolic matrix.
:::
