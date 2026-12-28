---
title: The Hodge-to-de Rham spectral sequence
---

## Hodge cohomology

The sheaves $\Omega^p_X$ are coherent, and we can compute their cohomology by the methods of Chapters 3 to 5. How much of $H^n_{\mathrm{dR}}(X/k)$ do these groups know?

::: definition def:adrc-hodge (Hodge cohomology) {lean="none: the definition uses the cohomology of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $X$ be smooth over $k$. The **Hodge cohomology** of $X$ is the family of the groups $H^q(X, \Omega^p_X)$. If they have finite dimension, their dimensions
$$ h^{p,q} = h^{p,q}(X) = \dim_k H^q(X, \Omega^p_X) $$ {#eq:adrc-hodge-numbers}
are the **Hodge numbers** of $X$. For $X$ of relative dimension $n$ we write them in a square on its corner, with $h^{0,0}$ at the bottom and $h^{n,n}$ at the top. The numbers with the same $p + q$ stand in one row. This is the **Hodge diamond** of $X$ (@fig:adrc-diamond).
:::

For proper $X$ the numbers are finite (@thm:sfin-proper). A field extension does not change them (@thm:cech-flat-base-change). If $X$ is smooth and projective of pure dimension $n$, then $h^{p,q} = h^{n-p,n-q}$ by @cor:sdua-hodge-symmetry. So the diamond is symmetric about its center.

## The theorem

::: theorem thm:adrc-spectral (The Hodge-to-de Rham spectral sequence) {lean="none: Mathlib has spectral sequences in part, but not the complex of the sheaves of forms on a scheme"}
Let $X$ be smooth over a field $k$.

1. There is a convergent spectral sequence
   $$ E_1^{p,q} = H^q(X, \Omega^p_X) \Longrightarrow H^{p+q}_{\mathrm{dR}}(X/k) , $$ {#eq:adrc-spectral}
   the **Hodge-to-de Rham spectral sequence**. It is natural in $X$, and $d_1 : H^q(X, \Omega^p_X) \to H^q(X, \Omega^{p+1}_X)$ is the map that $d$ induces.
2. Let $X$ be proper. Then all $H^n_{\mathrm{dR}}(X/k)$ have finite dimension, and
   $$ \dim_k H^n_{\mathrm{dR}}(X/k) \leq \sum_{p+q=n} h^{p,q} . $$ {#eq:adrc-inequality}
   Equality holds for all $n$ if and only if all differentials $d_r$ with $r \geq 1$ are $0$.
3. For proper $X$ we have $\sum_n (-1)^n\dim_k H^n_{\mathrm{dR}}(X/k) = \sum_p (-1)^p\chi(X, \Omega^p_X)$.
:::

::: proof
*Part 1.* Take the double complex $C^{p,q}$ of @eq:adrc-double for a finite affine cover, and its filtration by $p$. By @thm:dbcx-double the first page is the cohomology of the columns. This is $H^q(X, \Omega^p_X)$ by @thm:cech-compare, and $d_1$ is the map that $d$ induces. The double complex lies in the first quadrant, so the sequence converges to the cohomology of the total complex, which is $H^{p+q}_{\mathrm{dR}}(X/k)$ by @prop:adrc-cech. A refinement of the cover gives a map of double complexes that is an isomorphism on $E_1$. Hence it is one on all later pages and on the limit with its filtration (@thm:dbcx-convergence). So the choice of the cover has no influence. For a morphism $f$ the map $f^\ast$ of @prop:adrc-rules is a map of double complexes. A second choice of $\lambda$ gives the same map on $E_1$, hence on all later pages.

*Part 2.* The first page has finite dimension, because all $h^{p,q}$ are finite and only finitely many are nonzero (@cor:cech-bound). Let $e_r^n$ be the sum of the dimensions of the $E_r^{p,q}$ with $p + q = n$. The page $E_{r+1}$ is the cohomology of $E_r$, and $d_r$ raises $p + q$ by $1$. So
$$ e_{r+1}^n = e_r^n - \operatorname{rk}(d_r^n) - \operatorname{rk}(d_r^{n-1}) , $$ {#eq:adrc-page-ranks}
where $d_r^n$ is the part of $d_r$ that starts in the total degree $n$. After finitely many pages all $d_r$ are $0$, and $e_\infty^n = \dim_k H^n_{\mathrm{dR}}(X/k)$. This gives @eq:adrc-inequality, with equality for all $n$ exactly if all ranks are $0$.

*Part 3.* By @eq:adrc-page-ranks the sum $\sum_n (-1)^ne_r^n$ is the same for all $r$, since each rank occurs twice with opposite signs. For $r = 1$ it is $\sum_{p,q}(-1)^{p+q}h^{p,q}$.
:::

If all $d_r$ are $0$, we say that the sequence *degenerates at $E_1$*. By @fig:adrc-page a surface has six arrows $d_1$ and two arrows $d_2$ that we must understand. On $\mathbb{P}^n$ all nonzero terms have $p = q$, so all arrows are $0$, and the theorem gives @thm:adrc-projective-space again.

::: figure fig:adrc-page {fig=g14-adrc-page width=0.95}
The first page for a proper surface. All arrows $d_1$ go one step to the right. The only later differentials that can be nonzero are the two arrows $d_2$, two steps to the right and one step down. The terms on a diagonal contribute to one group $H^n_{\mathrm{dR}}$.
:::

The limit carries the filtration
$$ F^pH^n_{\mathrm{dR}}(X/k) = \operatorname{im}\bigl(H^n(X, \Omega^{\geq p}_X) \to H^n_{\mathrm{dR}}(X/k)\bigr) , $$ {#eq:adrc-filtration}
the *Hodge filtration*. Its quotients are the $E_\infty^{p,n-p}$. In @prop:adrc-elliptic the step $F^1$ of $H^1_{\mathrm{dR}}(E/k)$ is the line of $[\omega]$. The class $[\eta]$ gives a basis of the quotient, but we could take $[\eta] + c[\omega]$ as well.

## Curves

::: proposition prop:adrc-curves (Curves) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $k$ be any field, and let $X$ be a smooth projective curve over $k$ that is geometrically connected, with $g = h^1(X, \mathcal{O}_X)$. Then the sequence @eq:adrc-spectral degenerates at $E_1$. The groups $H^0_{\mathrm{dR}}(X/k)$, $H^1_{\mathrm{dR}}(X/k)$, $H^2_{\mathrm{dR}}(X/k)$ have the dimensions $1$, $2g$, $1$.
:::

::: proof
A field extension changes neither the Hodge numbers nor the dimensions of the groups $H^n_{\mathrm{dR}}$ (@prop:adrc-rules). By part 2 of @thm:adrc-spectral we may therefore assume that $k$ is algebraically closed. Then $h^{0,0} = 1$ (@cor:sfin-functions), and $h^{1,1} = 1$, $h^{1,0} = h^{0,1} = g$ by @cor:sdua-hodge-symmetry. Only $p = 0$ and $p = 1$ occur, so we need $d_1 = 0$ in two places.

*Degree $q = 0$.* The map $H^0(X, \mathcal{O}_X) \to H^0(X, \Omega^1_X)$ is $0$, because $H^0(X, \mathcal{O}_X) = k$.

*Degree $q = 1$.* Let $K$ be the function field of $X$. By @prop:sdua-repartitions a class in $H^1(X, \mathcal{O}_X)$ is given by a family $(f_P)$ of principal parts $f_P \in K/\mathcal{O}_{X,P}$, for finitely many closed points $P$, and a class in $H^1(X, \Omega^1_X)$ by a family of principal parts of forms. The map $d$ acts on the two flasque resolutions there. So $d_1$ sends the class of $(f_P)$ to the class of $(df_P)$. By @thm:sdua-residues the sum of the residues is an isomorphism $H^1(X, \Omega^1_X) \cong k$; this is the place where we need an algebraically closed field. Let $t$ be a parameter at $P$. The derivative of $\sum c_mt^m$ is $\sum mc_mt^{m-1}$, and its coefficient at $t^{-1}$ is $0 \cdot c_0 = 0$. So all residues of $(df_P)$ are $0$, and $d_1 = 0$.
:::

The proof has no condition on the characteristic. The missing integral of $dz/z$, which was a defect in Section 10.1, is the reason why $H^2_{\mathrm{dR}}$ is not $0$.

## Surfaces in space

::: example ex:adrc-surfaces (Smooth surfaces in $\mathbb{P}^3$)
Let $X \subset \mathbb{P}^3_k$ be a smooth surface of degree $s$ over any field. We compute its Hodge numbers. From $0 \to \mathcal{O}(m-s) \to \mathcal{O}(m) \to \mathcal{O}_X(m) \to 0$ and @thm:cpsp-cohomology we get $H^1(X, \mathcal{O}_X(m)) = 0$ for all $m$, and $H^0(X, \mathcal{O}_X(-1)) = 0$. Moreover $h^{0,0} = 1$, $h^{0,1} = 0$ and $h^{0,2} = \binom{s-1}{3}$ (@prop:cpsp-hypersurface). We need two more sequences, from @cor:sdua-smooth and @thm:smo-euler:
$$ 0 \to \mathcal{O}_X(-s) \to \Omega^1_{\mathbb{P}^3}|_X \to \Omega^1_X \to 0 , \qquad 0 \to \Omega^1_{\mathbb{P}^3}|_X \to \mathcal{O}_X(-1)^4 \to \mathcal{O}_X \to 0 . $$ {#eq:adrc-surface-sequences}
The second one gives $H^0(X, \Omega^1_{\mathbb{P}^3}|_X) = 0$. Since $H^1(X, \mathcal{O}_X(-s)) = 0$, the first one gives $h^{1,0} = 0$. By duality $h^{1,2} = h^{1,0} = 0$ and $h^{2,1} = h^{0,1} = 0$. So only $h^{1,1}$ is left, and it is $-\chi(X, \Omega^1_X)$:
$$ h^{1,1} = \chi(\mathcal{O}_X) + \chi(\mathcal{O}_X(-s)) - 4\chi(\mathcal{O}_X(-1)) = \frac{s(2s^2 - 6s + 7)}{3} . $$ {#eq:adrc-surface-h11}
Here $\chi(\mathcal{O}_X(m)) = \binom{m+3}{3} - \binom{m-s+3}{3}$, where the binomials are polynomials in $m$.

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| $h^{0,2} = h^{2,0}$ | 0 | 0 | 0 | 1 | 4 | 10 | 20 |
| $h^{1,1}$ | 1 | 2 | 7 | 20 | 45 | 86 | 147 |
| $\dim_k H^2_{\mathrm{dR}}$ | 1 | 2 | 7 | 22 | 53 | 106 | 187 |

All terms $E_1^{p,q}$ with odd $p + q$ are $0$. Every $d_r$ changes the parity of $p + q$. So the sequence degenerates at $E_1$, in every characteristic, and the last line of the table follows.
:::

::: figure fig:adrc-diamond {fig=g14-adrc-diamond width=0.95}
Three Hodge diamonds: the projective plane, a smooth surface of degree $4$ in $\mathbb{P}^3$, and the product of $\mathbb{P}^1$ with a curve of genus $g$ (@ex:adrc-ruled). The sums of the rows, at the right of each diamond, are the dimensions of the groups $H^n_{\mathrm{dR}}$.
:::

Does the sequence always degenerate for proper $X$? In characteristic $0$ it does, and Chapter 11 proves this. In characteristic $\ell$ it can fail for surfaces, and Chapter 11 says when it holds.

::: check chk:adrc-spectral-sequence

1. Let $X$ be affine and smooth. What does the first page look like, and what does the sequence say?
2. Let $X$ be a smooth projective surface with $h^{0,1} = 0$. For which of the eight arrows are the source and the target not known to be $0$? Use the symmetry of the diamond.
3. Compute the Euler characteristic $\sum (-1)^n\dim_k H^n_{\mathrm{dR}}$ of a smooth quartic surface in two ways.
4. Let $X$ be a smooth projective curve over $\mathbb{R}$ with $H^0(X, \mathcal{O}_X) = \mathbb{C}$. Which numbers replace $1$, $2g$, $1$?
:::
