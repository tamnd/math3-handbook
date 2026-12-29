---
title: How to recognize the algebra
---

To identify $\mathfrak{g}(A)$ you need not compute $\mathfrak{r}$. Generators, the relations, and one property of ideals are enough. The finite-dimensional semisimple algebras of A9 are examples.

Take $\mathfrak{sl}_2$ with $h = \operatorname{diag}(1, -1)$, $e = E_{12}$ and $f = E_{21}$. These satisfy the relations of $A = (2)$ with $\mathfrak{h} = \mathbb{C}h$, they generate $\mathfrak{sl}_2$, and $\mathfrak{sl}_2$ is simple, so no nonzero ideal misses $\mathfrak{h}$. On the other side, $\mathfrak{r} = 0$ in $\tilde{\mathfrak{g}}((2)) = \mathfrak{sl}_2$. The next statement turns this into a test.

::: proposition prop:kmal-recognition (Recognition) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Let $A$ be a complex $n \times n$ matrix with a realization $(\mathfrak{h}, \Pi, \Pi^\vee)$. Let $\mathfrak{g}$ be a Lie algebra that contains $\mathfrak{h}$ as an abelian subalgebra and contains elements $e_i, f_i$ with the relations @eq:kmal-relations. Suppose that $\mathfrak{h}$ and the $e_i, f_i$ generate $\mathfrak{g}$, and that no nonzero ideal of $\mathfrak{g}$ meets $\mathfrak{h}$ in $0$. Then the homomorphism $\phi\colon \tilde{\mathfrak{g}}(A) \to \mathfrak{g}$ that is the identity on the generators has the kernel $\mathfrak{r}$, so it induces an isomorphism $\mathfrak{g}(A) \to \mathfrak{g}$.
:::

::: proof
The relations hold in $\mathfrak{g}$, so $\phi$ exists by @def:pbw-relations, and it is onto since its image contains the generators. Its kernel meets $\mathfrak{h}$ in $0$, because $\mathfrak{h} \subseteq \mathfrak{g}$. So $\ker\phi \subseteq \mathfrak{r}$. Since $\phi$ is onto, $\phi(\mathfrak{r})$ is an ideal of $\mathfrak{g}$. Let $x \in \mathfrak{r}$ with $\phi(x) = h \in \mathfrak{h}$. Then $x - h \in \ker\phi \subseteq \mathfrak{r}$, so $h \in \mathfrak{r} \cap \mathfrak{h} = 0$. Thus $\phi(\mathfrak{r})$ meets $\mathfrak{h}$ in $0$, so $\phi(\mathfrak{r}) = 0$ and $\mathfrak{r} \subseteq \ker\phi$.
:::

Now let $L$ be a finite-dimensional semisimple Lie algebra over $\mathbb{C}$ with a maximal toral subalgebra $H$, root system $\Phi$, and base $\alpha_1, \dots, \alpha_n$, as in A9. Let $C = (c_{ij})$ be its Cartan matrix (@def:dynk-cartan-matrix). Choose $e_i \in L_{\alpha_i}$ and $f_i \in L_{-\alpha_i}$ as in @prop:dynk-serre-hold, and let $h_i = [e_i, f_i]$. Then $\alpha_j(h_i) = c_{ji}$. In the convention @eq:gcmx-entry the entry $a_{ij}$ is the value of $\alpha_j$ on the coroot $h_i$, so the matrix of $L$ in this chapter is $A = C^T$.

::: theorem thm:kmal-finite (Semisimple algebras are Kac-Moody algebras) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Let $L$ be a finite-dimensional semisimple Lie algebra over $\mathbb{C}$ with Cartan matrix $C$. Then $L \cong \mathfrak{g}(C^T)$.
:::

::: proof
Plan: build a realization inside $L$, take the relations from A9, and show that each nonzero ideal meets $H$.

*A realization.* Let $\mathfrak{h} = H$, $\Pi = \{\alpha_1, \dots, \alpha_n\}$ and $\Pi^\vee = \{h_1, \dots, h_n\}$. The roots span $H^*$ (@lem:rtsp-root-facts), and each root is a combination of the base (@def:rsys-base), so $\Pi$ spans $H^*$. The base is a basis of the real span $E$ of the roots, and $\dim_{\mathbb{R}} E = \dim_{\mathbb{C}} H$ (@thm:rtsp-euclidean). So $\dim H = n$ and $\Pi$ is a basis of $H^*$. If $\sum_i x_i h_i = 0$, then $\sum_i c_{ji} x_i = 0$ for all $j$, and $\det C > 0$ by @prop:dynk-det, so all $x_i = 0$. Thus $\Pi^\vee$ is independent. Also $\langle h_i, \alpha_j \rangle = c_{ji}$, which is the entry $(i, j)$ of $C^T$, and $\dim H = n = 2n - \operatorname{rank} C^T$.

*The relations and generation.* By @prop:dynk-serre-hold, $[e_i, f_j] = \delta_{ij} h_i$, the space $H$ is abelian, and the $e_i, f_i, h_i$ generate $L$. Since $e_i \in L_{\alpha_i}$ and $f_i \in L_{-\alpha_i}$, we have $[h, e_i] = \alpha_i(h) e_i$ and $[h, f_i] = -\alpha_i(h) f_i$ for all $h \in H$. The proof of @prop:dynk-serre-hold in A9 does not use Serre's theorem.

*Ideals.* Let $I \neq 0$ be an ideal of $L$. The algebra $L$ is $H \oplus \bigoplus_{\alpha \in \Phi} L_\alpha$ (@prop:rtsp-decomposition), so @lem:kmal-weight-parts shows that $I$ is the sum of its parts in $H$ and in the $L_\alpha$. If $I \cap H = 0$, some part $I \cap L_\alpha$ is not zero. Then $L_\alpha \subseteq I$, since $\dim L_\alpha = 1$ by @thm:rtsp-dim-one. With $e_\alpha \in L_\alpha$ and $f_\alpha \in L_{-\alpha}$ as in @thm:rtsp-sl2-of-root, the element $h_\alpha = [e_\alpha, f_\alpha]$ lies in $I \cap H$, and $h_\alpha \neq 0$ since $\alpha(h_\alpha) = 2$. This is a contradiction, so $I \cap H \neq 0$.

Now @prop:kmal-recognition gives $\mathfrak{g}(C^T) \cong L$.
:::

This proof uses neither Serre's theorem nor the isomorphism theorem of A9 Chapter 9. So we get a complete proof that $L$ is determined by $C$: two semisimple algebras with the same Cartan matrix are both isomorphic to $\mathfrak{g}(C^T)$. The proof in A9 rests on Serre's theorem, which A9 states without proof. The converse, that every matrix of finite type gives a finite-dimensional algebra, needs the Weyl group and is proved in Chapter 4.

::: pitfall pit:kmal-transpose-order
The matrix of $L$ in this chapter is $C^T$, not $C$. For $B_n$, $C_n$, $F_4$ and $G_2$ the two matrices differ, since A9 divides by the squared length of the root of the column (@pit:gcmx-transpose). When you compare a result of this chapter with a table of A9, transpose first.
:::

::: check chk:kmal-recognition

1. Which matrix $A$ does @thm:kmal-finite give for $L = \mathfrak{sl}_2 \times \mathfrak{sl}_2$?
2. In the proof of @thm:kmal-finite, where is $\det C \neq 0$ used?
:::
