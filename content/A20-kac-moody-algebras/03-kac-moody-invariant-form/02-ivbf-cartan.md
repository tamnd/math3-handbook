---
title: The form on the Cartan subalgebra
---

For a symmetrizable matrix we put a symmetric form on $\mathfrak{h}$. It is nondegenerate also when $\det A = 0$, and it carries the roots into $\mathfrak{h}$.

From now on $A$ is a symmetrizable generalized Cartan matrix of size $n$ and rank $r$ (@def:gcmx-symmetrizable). So $A = DB$ with $B$ symmetric and
$$ D = \operatorname{diag}(\varepsilon_1, \dots, \varepsilon_n), \qquad \varepsilon_i > 0 . $$
The numbers $\varepsilon_i$ are the $d_i$ of @def:gcmx-symmetrizable; we change the letter because $d$ is an element of $\mathfrak{h}$. By @eq:gcmx-sym, $\varepsilon_j a_{ij} = \varepsilon_i a_{ji}$. Let $(\mathfrak{h}, \Pi, \Pi^\vee)$ be a realization of $A$ (@def:kmal-realization), so $\dim \mathfrak{h} = 2n - r$. Let $\mathfrak{h}' = \sum_i \mathbb{C}\alpha_i^\vee$, of dimension $n$, and choose a complement $\mathfrak{h}''$ with $\mathfrak{h} = \mathfrak{h}' \oplus \mathfrak{h}''$.

::: proposition prop:ivbf-cartan (The form on $\mathfrak{h}$) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
There is a unique symmetric bilinear form $(\cdot \mid \cdot)$ on $\mathfrak{h}$ with
$$ (\alpha_i^\vee \mid h) = \varepsilon_i \langle \alpha_i, h \rangle \quad (h \in \mathfrak{h},\ i = 1, \dots, n), \qquad (\mathfrak{h}'' \mid \mathfrak{h}'') = 0 . $$ {#eq:ivbf-cartan}
It is nondegenerate, and $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_i \varepsilon_j b_{ij}$.
:::

::: proof
The coroots are independent, so $\alpha_1^\vee, \dots, \alpha_n^\vee$ with a basis of $\mathfrak{h}''$ form a basis of $\mathfrak{h}$. @eq:ivbf-cartan and symmetry fix the form on all pairs of basis vectors, so it is unique. For existence, define it on the basis by these values. The value on the pair $\alpha_i^\vee, \alpha_j^\vee$ is $\varepsilon_i a_{ji}$ in one order and $\varepsilon_j a_{ij}$ in the other. These agree by @eq:gcmx-sym, so the form is symmetric. It satisfies @eq:ivbf-cartan on basis vectors $h$, so on all $h$. Also $\varepsilon_i a_{ji} = \varepsilon_i \varepsilon_j b_{ji}$.

Let $h$ be in the radical. Then $\varepsilon_i \langle \alpha_i, h \rangle = (\alpha_i^\vee \mid h) = 0$, so $h$ lies in the centre $\mathfrak{c}$ (@prop:kmal-centre). On $\mathfrak{h}'$ the map $h \mapsto (\langle \alpha_i, h \rangle)_i$ has rank $r$, so its kernel $\mathfrak{c} \cap \mathfrak{h}'$ has dimension $n - r = \dim \mathfrak{c}$. Hence $\mathfrak{c} \subseteq \mathfrak{h}'$, and $h = \sum_j c_j \alpha_j^\vee$ with $\sum_j c_j a_{ji} = 0$ for all $i$, that is $A^T c = 0$. Put $\lambda = \sum_j c_j \varepsilon_j \alpha_j$. For $h'' \in \mathfrak{h}''$ we get $\langle \lambda, h'' \rangle = (h \mid h'') = 0$. Also $\langle \lambda, \alpha_i^\vee \rangle = (ADc)_i$, and $AD = DBD = D A^T$, so $ADc = DA^Tc = 0$. So $\lambda$ vanishes on $\mathfrak{h}$. The $\alpha_j$ are independent, so all $c_j \varepsilon_j = 0$, and $h = 0$.
:::

The form depends on two choices: the matrix $D$, which is unique up to a positive factor on each indecomposable block (@prop:gcmx-cycles), and the complement $\mathfrak{h}''$. When $\det A \neq 0$ we have $\mathfrak{h}'' = 0$, and only $D$ is chosen.

Since the form is nondegenerate, the map $\nu \colon \mathfrak{h} \to \mathfrak{h}^*$ with $\langle \nu(h), h_1 \rangle = (h \mid h_1)$ is an isomorphism. We carry the form to $\mathfrak{h}^*$ by $(\lambda \mid \mu) = (\nu^{-1}\lambda \mid \nu^{-1}\mu)$. Then $(\lambda \mid \mu) = \langle \lambda, \nu^{-1}\mu \rangle$, and @eq:ivbf-cartan says $\nu(\alpha_i^\vee) = \varepsilon_i \alpha_i$. So
$$ (\alpha_i \mid \alpha_j) = \frac{(\alpha_i^\vee \mid \alpha_j^\vee)}{\varepsilon_i \varepsilon_j} = b_{ij} = \frac{a_{ij}}{\varepsilon_i}, \qquad (\alpha_i \mid \alpha_i) = \frac{2}{\varepsilon_i} > 0 . $$ {#eq:ivbf-roots}
On the roots this is the form $(\alpha_i, \alpha_j) = b_{ij}$ of Chapter 1. For $\lambda \in \mathfrak{h}^*$ we get $\langle \lambda, \alpha_i^\vee \rangle = \langle \nu(\alpha_i^\vee), \nu^{-1}\lambda \rangle = \varepsilon_i (\alpha_i \mid \lambda)$, which is
$$ \langle \lambda, \alpha_i^\vee \rangle = \frac{2(\lambda \mid \alpha_i)}{(\alpha_i \mid \alpha_i)}, \qquad \alpha_i^\vee = \frac{2\, \nu^{-1}(\alpha_i)}{(\alpha_i \mid \alpha_i)} . $$ {#eq:ivbf-coroot}

::: example ex:ivbf-cartan-twisted (The matrix $(2, -4; -1, 2)$)
Here @eq:gcmx-sym reads $-4\varepsilon_2 = -\varepsilon_1$, so we take $\varepsilon = (1, \tfrac14)$ as in Chapter 1, and $B = \begin{pmatrix} 2 & -4 \\ -4 & 8 \end{pmatrix}$. Then $\nu(\alpha_1^\vee) = \alpha_1$, $\nu(\alpha_2^\vee) = \tfrac14 \alpha_2$, and $(\alpha_1 \mid \alpha_1) = 2$, $(\alpha_1 \mid \alpha_2) = -4$, $(\alpha_2 \mid \alpha_2) = 8$. @eq:ivbf-coroot gives back the matrix: $\langle \alpha_2, \alpha_1^\vee \rangle = 2 \cdot (-4)/2 = -4 = a_{12}$ and $\langle \alpha_1, \alpha_2^\vee \rangle = 2 \cdot (-4)/8 = -1 = a_{21}$. The test `TestCartanForm` checks these numbers.
:::

::: example ex:ivbf-cartan-affine (The matrix $(2, -2; -2, 2)$)
Take the realization of @ex:kmal-realization-affine, with $\varepsilon_1 = \varepsilon_2 = 1$, the basis $\alpha_1^\vee$, $K = \alpha_1^\vee + \alpha_2^\vee$, $d$ of $\mathfrak{h}$, and $\mathfrak{h}'' = \mathbb{C}d$. Since $\langle \alpha_i, K \rangle = 0$, $\langle \alpha_1, d \rangle = 0$ and $\langle \alpha_2, d \rangle = 1$, the Gram matrix in this basis is
$$ \begin{pmatrix} 2 & 0 & 0 \\ 0 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}, $$
with determinant $-2$. On $\mathfrak{h}'$ the form is degenerate, with $K$ in its radical; the element $d$ makes it nondegenerate. Now take the complement $\mathbb{C}d'$ with $d' = d + tK$. The new form has $(d' \mid d') = 0$ and $(K \mid d') = \langle \alpha_1 + \alpha_2, d' \rangle = 1$, so its value on $d = d' - tK$ is $(d \mid d) = -2t$. So the complement changes the form. @fig:ivbf-cartan shows the form on the plane of $K$ and $d$.
:::

::: figure fig:ivbf-cartan {fig=a20-ivbf-cartan width=0.6}
The form on the real plane spanned by $K$ and $d$, for $(2, -2; -2, 2)$. At $sK + td$ its value is $2st$. The curves are the levels $2st = \pm 1, \pm 2$. The axes are the null lines.
:::

::: check chk:ivbf-cartan

1. Write the Gram matrix of the form on $\mathfrak{h}$ for $A = (2, -1; -1, 2)$ and $\varepsilon = (1, 1)$, in the basis $\alpha_1^\vee, \alpha_2^\vee$.
2. In @ex:ivbf-cartan-affine, compute $(\alpha_2^\vee \mid \alpha_2^\vee)$ and $(\alpha_2^\vee \mid d)$ from the Gram matrix.
:::
