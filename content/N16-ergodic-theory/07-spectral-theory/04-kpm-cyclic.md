---
title: The operator as a multiplication
---

In this section $U$ is a unitary operator of a Hilbert space $H$. For a system on a standard space this means that $T$ is invertible (@prop:mps-koopman). We start with one vector and all its images.

::: definition def:kpm-cyclic (Cyclic subspace)
Let $U$ be unitary on $H$ and $f \in H$. The **cyclic subspace of a unitary operator** $U$ that $f$ generates is the closed linear span $Z(f)$ of the vectors $U^n f$ with $n \in \mathbb{Z}$.
:::

::: proposition prop:kpm-cyclic (One cyclic subspace)
Let $U$ be unitary on $H$ and $f \in H$. There is exactly one unitary map $W : Z(f) \to L^2(\mathbb{T}, \sigma_f)$ with $W(U^n f) = e_n$ for all $n \in \mathbb{Z}$. It satisfies $W U W^{-1} \varphi = e_1 \varphi$ for $\varphi \in L^2(\sigma_f)$. If $h \in Z(f)$ and $\varphi = Wh$, then $\sigma_h$ has the density $\lvert \varphi \rvert^2$ with respect to $\sigma_f$.
:::

::: proof
For $j, k \in \mathbb{Z}$ we have $\langle U^j f, U^k f \rangle = \hat\sigma_f(j - k) = \int e_j \overline{e_k} \, d\sigma_f$. So $\sum c_j U^j f \mapsto \sum c_j e_j$ is well defined on finite sums and keeps norms, and it extends to exactly one isometry $W$ on $Z(f)$. Its range is closed and contains all trigonometric polynomials. These are uniformly dense in $C(\mathbb{T})$ (@cor:sw-trigonometric), which is dense in $L^2(\sigma_f)$ (@thm:rmk-cc-dense). So $W$ is onto.

We have $W U (U^n f) = e_{n+1} = e_1 \cdot W(U^n f)$, and by linearity and continuity $WUh = e_1 Wh$ for each $h \in Z(f)$. Then $\langle U^n h, h \rangle = \int e_n \lvert \varphi \rvert^2 \, d\sigma_f$, and this is the last statement.
:::

In @fig:kpm-cyclic inner products are the same on both sides. If $U$ is only an isometry, the proof works for the $U^n f$ with $n \ge 0$. The range is then the closed span of the $e_n$ with $n \ge 0$, which may be smaller than $L^2(\sigma_f)$.

::: figure fig:kpm-cyclic {fig=n16-kpm-cyclic width=0.95}
The map $W$ for the function $f = 1_{[1]} - \frac16$ on the Markov shift of @ex:kpm-markov. Left: the values of $f$, $Uf$ and $U^2f$ along one path. Right: their images $1$, $e_1$ and $e_2$ in $L^2(\sigma_f)$ (real parts), with the density of $\sigma_f$ in gray.
:::

## Several vectors

Recall that $\nu \ll \sigma$ means that each null set of $\sigma$ is a null set of $\nu$, and $\nu \perp \sigma$ means that $\nu(\mathbb{T} \setminus B) = \sigma(B) = 0$ for a Borel set $B$.

::: lemma lem:kpm-sums (Orthogonal cyclic subspaces)
Let $U$ be unitary on $H$ and let $f, g \in H$ with $g \perp Z(f)$.

1. $Z(f) \perp Z(g)$ and $\sigma_{f+g} = \sigma_f + \sigma_g$. In the same way $\sigma_h = \sum_j \sigma_{h_j}$ if $h = \sum_j h_j$ converges and the spaces $Z(h_j)$ are pairwise orthogonal.
2. If $\sigma_f \perp \sigma_g$, then $Z(f + g) = Z(f) \oplus Z(g)$.
:::

::: proof
1. We have $\langle U^j f, U^k g \rangle = \langle U^{j-k}f, g \rangle = 0$. So the mixed terms in $\langle U^n h, h \rangle$ vanish, and $\langle U^n h, h \rangle = \sum_j \langle U^n h_j, h_j \rangle$. The masses $\lVert h_j \rVert^2$ have the sum $\lVert h \rVert^2$, so $\sum_j \sigma_{h_j}$ is a finite measure with the coefficients of $\sigma_h$.
2. Let $W_f$ and $W_g$ be the maps of @prop:kpm-cyclic. For $\varphi \in L^2(\sigma_f + \sigma_g)$ let $V\varphi = W_f^{-1}\varphi + W_g^{-1}\varphi$. Then $\lVert V\varphi \rVert^2 = \int \lvert \varphi \rvert^2 \, d\sigma_f + \int \lvert \varphi \rvert^2 \, d\sigma_g$, so $V$ is an isometry. It maps $e_n$ to $U^n(f + g)$, so its range is $Z(f + g)$. Choose $B$ with $\sigma_f(\mathbb{T} \setminus B) = \sigma_g(B) = 0$. Then $V1_B = f$. So $Z(f + g)$ contains $f$ and $g$, and with them $Z(f) \oplus Z(g)$. The other inclusion holds because $f + g \in Z(f) \oplus Z(g)$.
:::

::: definition def:kpm-maximal (Maximal spectral type)
Let $U$ be unitary on $H$. A vector $f \in H$ has maximal type if $\sigma_h \ll \sigma_f$ for all $h \in H$. The **maximal spectral type** of $U$ is then the class of the measures on $\mathbb{T}$ with the same null sets as $\sigma_f$.
:::

This class is the same for all vectors of maximal type.

::: lemma lem:kpm-maximal (Vectors of maximal type)
Let $U$ be unitary on a separable Hilbert space $H$. For each $h \in H$ there is a vector $f$ of maximal type with $h \in Z(f)$.
:::

::: proof
*One vector.* Let $d_1, d_2, \dots$ be dense in $H$. Let $h_1 = d_1$, and for $j \ge 2$ let $h_j$ be $d_j$ minus its projection onto $K_j = Z(h_1) \oplus \dots \oplus Z(h_{j-1})$. The spaces $Z(h_j)$ are pairwise orthogonal by @lem:kpm-sums. The sum of them all contains each $d_j$, so its closure is $H$. Choose numbers $c_j > 0$ such that $f_0 = \sum c_j h_j$ converges. Let $h = \sum k_j$ with $k_j \in Z(h_j)$. By @lem:kpm-sums and @prop:kpm-cyclic $\sigma_h = \sum \sigma_{k_j}$ with $\sigma_{k_j} \ll \sigma_{h_j}$, and $\sigma_{f_0} = \sum c_j^2 \sigma_{h_j}$. So $\sigma_h \ll \sigma_{f_0}$.

*With a given $h$.* Write $f_0 = p + g$ with $p \in Z(h)$ and $g \perp Z(h)$. By @thm:radn-lebesgue-decomposition there is a Borel set $B$ with $\sigma_h(B) = 0$ such that $1_{\mathbb{T} \setminus B} \, \sigma_g \ll \sigma_h$. Let $g' \in Z(g)$ be the vector whose image in $L^2(\sigma_g)$ is $1_B$, so $\sigma_{g'} = 1_B \, \sigma_g$. Let $f = h + g'$. The measures $\sigma_h$ and $\sigma_{g'}$ are mutually singular, so $h \in Z(f)$ by part 2 of @lem:kpm-sums. By part 1, $\sigma_f = \sigma_h + 1_B \, \sigma_g$. A null set of $\sigma_f$ is a null set of $\sigma_h$, so also of $\sigma_p$ and of $1_{\mathbb{T} \setminus B} \, \sigma_g$, and it is a null set of $1_B \, \sigma_g$. So it is a null set of $\sigma_{f_0} = \sigma_p + \sigma_g$. Hence $f$ has maximal type.
:::

::: theorem thm:kpm-spectral-theorem (Unitary operators as multiplications)
Let $U$ be a unitary operator of a separable Hilbert space $H \ne 0$. There are vectors $f_1, f_2, \dots$ in $H$, some of which may be $0$, with
$$ H = Z(f_1) \oplus Z(f_2) \oplus \cdots , \qquad \sigma_{f_1} \gg \sigma_{f_2} \gg \sigma_{f_3} \gg \cdots . $$ {#eq:kpm-spectral-theorem}
So $U$ is unitarily equivalent to the operator $(\varphi_n) \mapsto (e_1 \varphi_n)$ on $\bigoplus_n L^2(\mathbb{T}, \sigma_{f_n})$.
:::

::: proof
Let $d_1, d_2, \dots$ be dense in $H$ and $H_1 = H$. Suppose that we have $f_1, \dots, f_{n-1}$ with pairwise orthogonal cyclic subspaces. Let $H_n$ be the orthogonal complement of $Z(f_1) \oplus \dots \oplus Z(f_{n-1})$. The operators $U$ and $U^{-1}$ keep it, so $U$ is unitary on $H_n$. Let $P_n$ be the projection onto $H_n$. By @lem:kpm-maximal for $H_n$ and the vector $P_n d_n$ there is an $f_n \in H_n$ of maximal type in $H_n$ with $P_n d_n \in Z(f_n)$.

The vector $d_n - P_n d_n$ lies in $Z(f_1) \oplus \dots \oplus Z(f_{n-1})$ and $P_n d_n$ lies in $Z(f_n)$. So the closed sum of all $Z(f_n)$ contains each $d_n$, and it is $H$. The vector $f_{n+1}$ lies in $H_{n+1} \subseteq H_n$, and $f_n$ has maximal type in $H_n$. So $\sigma_{f_{n+1}} \ll \sigma_{f_n}$. The last statement is @prop:kpm-cyclic for each $f_n$.
:::

The classes of the measures $\sigma_{f_n}$ depend only on $U$. Chapter 2 of Queffélec's book has a proof [@queffelec2010], and no proof of this chapter uses this. So two unitary operators are unitarily equivalent exactly if their lists of classes agree. For the converse let $\sigma$ and $\tau$ have the same null sets. The multiplication by the square root of the density $\frac{d\sigma}{d\tau}$ is a unitary map from $L^2(\sigma)$ to $L^2(\tau)$, and it commutes with the multiplication by $e_1$. The theorem applies to each invertible standard system, because $L^2(\mu)$ is then separable (@thm:rmk-cc-dense, @cor:sw-separable).

::: example ex:kpm-rotation-spectrum (Rotations)
Let $\alpha$ be irrational and $f = \sum_k 2^{-\lvert k \rvert} e_k$. Then $\sigma_f = \sum_k 4^{-\lvert k \rvert} \delta_{k\alpha}$, and the points $k\alpha$ are different. The indicator of the point $k\alpha$ in $L^2(\sigma_f)$ belongs to $2^{-\lvert k \rvert}e_k$, so one cyclic subspace is enough: $Z(f) = L^2(\mathbb{T})$. For $\alpha = \frac14$ the eigenvalues $1, i, -1, -i$ have eigenspaces of infinite dimension. Then all $\sigma_{f_n}$ have the null sets of $\delta_0 + \delta_{1/4} + \delta_{1/2} + \delta_{3/4}$.
:::

::: check chk:kpm-cyclic
1. Let $H = \mathbb{C}^2$ and $U = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$. Find a vector $f$ with $Z(f) = H$ and its measure $\sigma_f$.
2. Is there such a vector for $U = 1$ on $\mathbb{C}^2$? Give the measures of @thm:kpm-spectral-theorem.
3. Where does the proof of @thm:kpm-spectral-theorem use that $H$ is separable?
:::
