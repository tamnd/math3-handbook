---
title: The affine case
---

For an indecomposable affine matrix the marks and comarks fix one good choice of $D$ and of the complement. The form then has signature $(\ell + 1, 1)$, and $\delta$ lies on its light cone.

Let $A$ be an indecomposable matrix of affine type with the indices $0, 1, \dots, \ell$, the marks $a_i$ and the comarks $a_i^\vee$ (@def:gcmx-marks). In each case $a_0^\vee = 1$ (@sec:gcmx-marks). The matrix $A$ is symmetrizable by @thm:gcmx-form, and by @eq:gcmx-comarks the numbers $a_i / a_i^\vee$ are a positive multiple of any $d_i$ that symmetrize $A$. So $\varepsilon_i = a_i / a_i^\vee$ symmetrizes $A$.

Here $\dim \mathfrak{h} = \ell + 2$. Let $\mathfrak{h}$ have the basis $\alpha_0^\vee, \dots, \alpha_\ell^\vee, d$, and define $\alpha_i$ by its values $a_{ji}$ on $\alpha_j^\vee$ and $\langle \alpha_i, d \rangle = \delta_{i0}$. This is a realization (@def:kmal-realization). Indeed, if $\sum_i c_i \alpha_i = 0$, then $Ac = 0$ on the coroots, so $c$ is a multiple $t(a_0, \dots, a_\ell)$, and the value $t a_0$ at $d$ gives $t = 0$. Let $\Lambda_0 \in \mathfrak{h}^*$ have $\langle \Lambda_0, \alpha_i^\vee \rangle = \delta_{i0}$ and $\langle \Lambda_0, d \rangle = 0$.

::: definition def:ivbf-normalized (Null root, canonical central element, normalized form) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Let $A$ be as above. The **null root** is $\delta = \sum_i a_i \alpha_i \in \mathfrak{h}^*$, and the **canonical central element** is $K = \sum_i a_i^\vee \alpha_i^\vee \in \mathfrak{h}$. The **normalized invariant form** is the standard invariant form (@def:ivbf-standard) with $\varepsilon_i = a_i / a_i^\vee$ and $\mathfrak{h}'' = \mathbb{C}d$.
:::

The element $K$ lies in the centre $\mathfrak{c}$, since $\langle \alpha_j, K \rangle = \sum_i a_i^\vee a_{ij} = 0$: the comarks lie in the kernel of $A^T$. By @prop:kmal-centre, $\mathfrak{c}$ is a line, so $\mathfrak{c} = \mathbb{C}K$. Also $\langle \delta, \alpha_j^\vee \rangle = \sum_i a_{ji} a_i = 0$, so $\delta$ vanishes on $\mathfrak{h}'$, and $\langle \delta, d \rangle = a_0$. For $(2, -2; -2, 2)$ with the indices of @ex:kmal-realization-affine, the index $2$ plays the part of $0$.

::: proposition prop:ivbf-normalized (The normalized form) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
For the normalized invariant form:

1. $(\alpha_i \mid \alpha_j) = a_i^\vee a_i^{-1} a_{ij}$, and $(\alpha_i^\vee \mid d) = a_0 \delta_{i0}$, $(d \mid d) = 0$;
2. $\nu(K) = \delta$, $(\delta \mid \alpha_i) = 0$ for all $i$, and $(\delta \mid \delta) = 0$;
3. $\nu(d) = a_0 \Lambda_0$, $(\Lambda_0 \mid \Lambda_0) = 0$, $(\alpha_i \mid \Lambda_0) = \delta_{i0} / a_0$ and $(\delta \mid \Lambda_0) = 1$;
4. on the real span $\mathfrak{h}_{\mathbb{R}}$ of $\alpha_0^\vee, \dots, \alpha_\ell^\vee, d$, the form has signature $(\ell + 1, 1)$.
:::

::: proof
*Part 1.* By @eq:ivbf-roots, $(\alpha_i \mid \alpha_j) = a_{ij} / \varepsilon_i = a_i^\vee a_{ij} / a_i$. By @eq:ivbf-cartan, $(\alpha_i^\vee \mid d) = \varepsilon_i \delta_{i0} = (a_0 / a_0^\vee) \delta_{i0} = a_0 \delta_{i0}$, and $(d \mid d) = 0$ because $(\mathfrak{h}'' \mid \mathfrak{h}'') = 0$.

*Part 2.* Since $\nu(\alpha_i^\vee) = \varepsilon_i \alpha_i$, we get $\nu(K) = \sum_i a_i^\vee \varepsilon_i \alpha_i = \sum_i a_i \alpha_i = \delta$. Then $(\delta \mid \alpha_i) = \langle \alpha_i, \nu^{-1}(\delta) \rangle = \langle \alpha_i, K \rangle = 0$, and $(\delta \mid \delta) = \sum_i a_i (\delta \mid \alpha_i) = 0$.

*Part 3.* By part 1, $\langle \nu(d), \alpha_i^\vee \rangle = (d \mid \alpha_i^\vee) = a_0 \delta_{i0}$ and $\langle \nu(d), d \rangle = 0$. These are the values of $a_0 \Lambda_0$ on the basis, so $\nu(d) = a_0 \Lambda_0$. Hence $(\Lambda_0 \mid \Lambda_0) = (d \mid d) / a_0^2 = 0$, $(\alpha_i \mid \Lambda_0) = \langle \alpha_i, d \rangle / a_0 = \delta_{i0} / a_0$, and $(\delta \mid \Lambda_0) = \sum_i a_i \delta_{i0} / a_0 = 1$.

*Part 4.* Let $U$ be the real span of $\alpha_1^\vee, \dots, \alpha_\ell^\vee$ and $P$ the real span of $K$ and $d$. Since $a_0^\vee = 1$, the vectors $\alpha_1^\vee, \dots, \alpha_\ell^\vee, K, d$ form a basis, so $\mathfrak{h}_{\mathbb{R}} = U \oplus P$. The two spaces are orthogonal: $(\alpha_i^\vee \mid K) = \varepsilon_i \langle \alpha_i, K \rangle = 0$, and $(\alpha_i^\vee \mid d) = 0$ for $i \ge 1$. On $P$ the Gram matrix is $\left(\begin{smallmatrix} 0 & a_0 \\ a_0 & 0 \end{smallmatrix}\right)$, since $(K \mid d) = \langle \delta, d \rangle = a_0$. It has signature $(1, 1)$. On $U$ the Gram matrix is $(\varepsilon_i \varepsilon_j b_{ij})_{i, j \ge 1}$. By @thm:gcmx-form, $B$ is positive semidefinite and its kernel is the line spanned by $(a_0, \dots, a_\ell)$. A vector $v$ with $v_0 = 0$ and $v^T B v = 0$ lies in this kernel, since $B$ is semidefinite; as $a_0 \ne 0$, $v = 0$. So $B$ is positive definite on these vectors, and so is $D B D$. Together the signature is $(\ell, 0) + (1, 1) = (\ell + 1, 1)$.
:::

For an untwisted matrix $a_0 = a_0^\vee = 1$, so $(\alpha_0 \mid \alpha_0) = 2$. By part 2, the vector $\theta = \delta - \alpha_0$ also has $(\theta \mid \theta) = 2$. Chapter 5 shows that $\theta$ is the highest root of the finite algebra, so the form is normalized by the highest root.

The proposition depends on the choice of $d$. Another choice is $d' = d + cK$. The normalized form for $d'$ has $(d' \mid d') = 0$, and its value on $d$ is $(d' - cK \mid d' - cK) = -2ca_0$. So $(d \mid d)$, and with it $\Lambda_0$ and $(\Lambda_0 \mid \Lambda_0)$, are choices. The values $(\alpha_i \mid \alpha_j)$ and $(\alpha_i^\vee \mid d)$, part 2 and the signature do not depend on this choice.

::: example ex:ivbf-normalized-twisted (The normalized form of $A_2^{(2)}$)
Take $A_2^{(2)}$ with $a_{01} = -4$, as in @sec:gcmx-classification. The marks are $(2, 1)$ and the comarks are $(1, 2)$, so $a_0 = 2$ and $\varepsilon = (2, \tfrac12)$. Then $\delta = 2\alpha_0 + \alpha_1$ and $K = \alpha_0^\vee + 2\alpha_1^\vee$, and $(\delta \mid \alpha_0) = 2 - 2 = 0$, $(\delta \mid \alpha_1) = -4 + 4 = 0$. Parts 3 and 1 give $(\alpha_0 \mid \Lambda_0) = \tfrac12$ and $(\alpha_0^\vee \mid d) = 2$, not $1$. The same happens for each $A_{2\ell}^{(2)}$, where $a_0 = 2$. The test `TestNormalizedTwisted` checks these values.
:::

For $A_1^{(1)}$ we have $a_i = a_i^\vee = 1$, and $\alpha_1$, $\delta$, $\Lambda_0$ form a basis of $\mathfrak{h}^*$. By the proposition, the normalized form on $\mathfrak{h}^*$ is
$$ |x\alpha_1 + y\delta + z\Lambda_0|^2 = 2x^2 + 2yz , $$ {#eq:ivbf-light-cone}
where $|\lambda|^2 = (\lambda \mid \lambda)$. The number $z = \langle \lambda, K \rangle$ is the level of $\lambda$. @fig:ivbf-light-cone shows the levels $0$ and $1$.

::: figure fig:ivbf-light-cone {fig=a20-ivbf-light-cone width=0.95}
The normalized form of $A_1^{(1)}$ on $\lambda = x\alpha_1 + y\delta + z\Lambda_0$, by @eq:ivbf-light-cone. (a) Level $z = 0$: $|\lambda|^2 = 2x^2$, so the form is positive semidefinite there, and its null vectors are the multiples of $\delta$ (hollow dots); the roots $\pm\alpha_1 + n\delta$ lie on the two lines $|\lambda|^2 = 2$. (b) Level $z = 1$: the parabola $y = -x^2$ is the light cone $|\lambda|^2 = 0$, inside it $|\lambda|^2 < 0$, and the points $\Lambda_0 + n\alpha_1 - n^2\delta$ for $|n| \le 2$ lie on it.
:::

::: check chk:ivbf-affine

1. For $A_1^{(1)}$, compute $|\Lambda_0 + \alpha_1 - \delta|^2$ by @eq:ivbf-light-cone.
2. For $A_2^{(2)}$ with the normalized form, compute $(\alpha_1 \mid \Lambda_0)$ and $|\delta + \Lambda_0|^2$.
:::
