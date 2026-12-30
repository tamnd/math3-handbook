---
title: The Kac-Moody algebra
---

We divide the big algebra by its largest ideal that avoids $\mathfrak{h}$. What is left keeps the three parts, a finite dimension in each degree, and a small centre.

::: definition def:kmal-kac-moody (Kac-Moody algebra) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Let $A$ be a complex $n \times n$ matrix with a realization $(\mathfrak{h}, \Pi, \Pi^\vee)$, and let $\mathfrak{r}$ be the ideal of @thm:kmal-big-algebra. The Lie algebra of $A$ is
$$ \mathfrak{g}(A) = \tilde{\mathfrak{g}}(A) / \mathfrak{r}. $$
When $A$ is a generalized Cartan matrix (@def:gcmx-generalized-cartan), $\mathfrak{g}(A)$ is the **Kac-Moody algebra** of $A$. The images of $e_i$ and $f_i$ in $\mathfrak{g}(A)$ are the **Chevalley generators**, and we denote them again by $e_i$ and $f_i$.
:::

By @prop:kmal-realization, a second realization gives an isomorphic big algebra, with $\mathfrak{r}$ mapped to $\mathfrak{r}$, so $\mathfrak{g}(A)$ depends only on $A$ up to isomorphism. Since $\mathfrak{r} \cap \mathfrak{h} = 0$, the space $\mathfrak{h}$ maps injectively into $\mathfrak{g}(A)$. Let $\mathfrak{n}_\pm$ be the images of $\tilde{\mathfrak{n}}_\pm$. Part 5 of @thm:kmal-big-algebra gives the **triangular decomposition**
$$ \mathfrak{g}(A) = \mathfrak{n}_- \oplus \mathfrak{h} \oplus \mathfrak{n}_+, $$ {#eq:kmal-triangular}
and $\mathfrak{g}(A) = \bigoplus_\alpha \mathfrak{g}_\alpha$ with $\mathfrak{g}_0 = \mathfrak{h}$ and $\mathfrak{g}_\alpha$ the image of $\tilde{\mathfrak{g}}_\alpha$. We call $\alpha \neq 0$ a root when $\mathfrak{g}_\alpha \neq 0$. The **multiplicity of a root** $\alpha$ is $\operatorname{mult}\alpha = \dim \mathfrak{g}_\alpha$, which is finite by part 3 of @thm:kmal-big-algebra. Let $\Delta$ be the set of roots and $\Delta_\pm = \Delta \cap (\pm Q_+)$. Every root lies in $Q_+$ or in $-Q_+$, so $\Delta = \Delta_+ \cup \Delta_-$. In the free Lie algebra $\tilde{\mathfrak{n}}_+$ the degree $\alpha_i$ is $\mathbb{C}e_i$ and the degree $k\alpha_i$ is $0$ for $k \ge 2$, since $[e_i, e_i] = 0$. In $\mathfrak{g}(A)$ we have $e_i \neq 0$, since $[e_i, f_i] = \alpha_i^\vee \neq 0$. So $\operatorname{mult}\alpha_i = 1$, and $k\alpha_i$ is not a root for $k \ge 2$. @fig:kmal-triangular shows the degrees for $\mathfrak{sl}_3$.

::: figure fig:kmal-triangular {fig=a20-kmal-triangular width=0.8}
The degrees of $\tilde{\mathfrak{g}}(A)$ for $\mathfrak{sl}_3$, at the points $(k_1, k_2)$ with $|k_1|, |k_2| \le 3$. The upper right quadrant holds $\tilde{\mathfrak{n}}_+$, the lower left $\tilde{\mathfrak{n}}_-$, and the square at the origin is $\mathfrak{h}$. Filled dots are the roots of $\mathfrak{sl}_3$. Hollow dots are degrees where the free algebra is not zero but $\mathfrak{r}$ is the whole degree.
:::

Two facts about $\mathfrak{g}(A)$ come straight from the definition. First, no nonzero ideal $I$ of $\mathfrak{g}(A)$ meets $\mathfrak{h}$ in $0$. Indeed, the preimage $J$ of such an $I$ is an ideal of $\tilde{\mathfrak{g}}(A)$; an element of $J \cap \mathfrak{h}$ maps into $I \cap \mathfrak{h} = 0$, so it is $0$; hence $J \subseteq \mathfrak{r}$ and $I = 0$. Second, $\tilde{\omega}(\mathfrak{r})$ is an ideal that meets $\tilde{\omega}(\mathfrak{h}) = \mathfrak{h}$ in $0$, so $\tilde{\omega}(\mathfrak{r}) \subseteq \mathfrak{r}$, and $\tilde{\omega}$ induces an automorphism $\omega$ of $\mathfrak{g}(A)$ with
$$ \omega(e_i) = -f_i, \qquad \omega(f_i) = -e_i, \qquad \omega(h) = -h. $$
This $\omega$ is the **Chevalley involution**. It maps $\mathfrak{g}_\alpha$ onto $\mathfrak{g}_{-\alpha}$, so $\operatorname{mult}(-\alpha) = \operatorname{mult}\alpha$ and $\Delta_- = -\Delta_+$.

The next lemma is the tool that decides whether an element of $\mathfrak{n}_+$ is zero. It is also how the program of @sec:kmal-examples works.

::: lemma lem:kmal-vacuum (No vacuum vectors in $\mathfrak{n}_+$) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
If $a \in \mathfrak{n}_+$ and $[f_i, a] = 0$ for all $i$, then $a = 0$. If $b \in \mathfrak{n}_-$ and $[e_i, b] = 0$ for all $i$, then $b = 0$.
:::

::: proof
The bracket $[f_i, \cdot\,]$ maps $\mathfrak{g}_\alpha$ to $\mathfrak{g}_{\alpha - \alpha_i}$, so each weight part of $a$ satisfies the hypothesis, and we may take $a \in \mathfrak{g}_\alpha$. Let $I$ be the span of the elements $(\operatorname{ad} e_{i_1}) \cdots (\operatorname{ad} e_{i_k})\, a$ with $k \ge 0$. These are weight vectors in $\mathfrak{n}_+$, so $I \subseteq \mathfrak{n}_+$ and $I$ is stable under $\operatorname{ad}\mathfrak{h}$ and under each $\operatorname{ad} e_i$. We show $[f_j, I] \subseteq I$ by induction on $k$. For $k = 0$, $[f_j, a] = 0$. For $y$ in $I$ of length $k$,
$$ [f_j, [e_i, y]] = -\delta_{ij}[\alpha_i^\vee, y] + [e_i, [f_j, y]] \in I. $$
So $I$ is stable under $\operatorname{ad}$ of all generators, and it is an ideal. It meets $\mathfrak{h}$ in $0$, so $I = 0$ and $a = 0$. Apply $\omega$ for the second claim.
:::

::: proposition prop:kmal-centre (The centre) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
The centre of $\mathfrak{g}(A)$ is
$$ \mathfrak{c} = \{h \in \mathfrak{h} : \langle \alpha_i, h \rangle = 0 \text{ for } i = 1, \dots, n\}, $$
and $\dim \mathfrak{c} = n - \operatorname{rank} A$.
:::

::: proof
Let $c$ be central. Then $[h, c] = 0$ for all $h \in \mathfrak{h}$, so $c \in \mathfrak{g}_0 = \mathfrak{h}$. Then $0 = [c, e_i] = \langle \alpha_i, c \rangle e_i$ and $e_i \neq 0$, so $c \in \mathfrak{c}$. Conversely, an element of $\mathfrak{c}$ commutes with $\mathfrak{h}$ and with all $e_i$ and $f_i$, so it commutes with the algebra they generate, which is $\mathfrak{g}(A)$. The map $h \mapsto (\langle \alpha_i, h \rangle)_i$ from $\mathfrak{h}$ to $\mathbb{C}^n$ is onto, since the $\alpha_i$ are independent. Its kernel $\mathfrak{c}$ has dimension $(2n - \operatorname{rank} A) - n$.
:::

::: example ex:kmal-centre-affine (The centre $\mathbb{C}K$ for $(2, -2; -2, 2)$)
Take the realization of @ex:kmal-realization-affine. The element $K = \alpha_1^\vee + \alpha_2^\vee$ has $\langle \alpha_1, K \rangle = \langle \alpha_2, K \rangle = 0$, and $n - \operatorname{rank} A = 1$. So the centre of $\mathfrak{g}(A)$ is $\mathbb{C}K$. The element $d$ is not central: $[d, e_2] = e_2$.
:::

Let $\mathfrak{h}' = \sum_i \mathbb{C}\alpha_i^\vee$. The derived algebra $\mathfrak{g}'(A) = [\mathfrak{g}(A), \mathfrak{g}(A)]$ (@def:lalg-derived-algebra) has a simple description.

::: proposition prop:kmal-derived (The derived algebra) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
$\mathfrak{g}'(A) = \mathfrak{n}_- \oplus \mathfrak{h}' \oplus \mathfrak{n}_+$, and this is the subalgebra generated by the $e_i$ and $f_i$.
:::

::: proof
Let $S' = \mathfrak{n}_- \oplus \mathfrak{h}' \oplus \mathfrak{n}_+$ and let $\mathfrak{g}_1$ be the subalgebra generated by the $e_i$ and $f_i$. Then $S'$ is stable under $\operatorname{ad}\mathfrak{h}$. It is stable under $\operatorname{ad} e_i$: the space $[e_i, \mathfrak{g}_{-\alpha}]$ lies in $\mathfrak{g}_{\alpha_i - \alpha}$, which lies in $\mathfrak{h}$ only for $\alpha = \alpha_i$, and $[e_i, f_i] = \alpha_i^\vee$. In the same way it is stable under $\operatorname{ad} f_i$, so $S'$ is an ideal. Choose $h$ with $\langle \alpha_i, h \rangle = 1$; then $e_i = [h, e_i]$ and $f_i = -[h, f_i]$ lie in $[\mathfrak{g}, \mathfrak{g}]$, so $\mathfrak{g}_1 \subseteq \mathfrak{g}'(A)$. Also $S' \subseteq \mathfrak{g}_1$, since $\alpha_i^\vee = [e_i, f_i]$. Finally $\mathfrak{g}(A) = S' + \mathfrak{h}$ and $[\mathfrak{h}, \mathfrak{h}] = 0$, so $\mathfrak{g}'(A) \subseteq S'$.
:::

::: pitfall pit:kmal-derived-grading
In $\mathfrak{g}(A)$ the weight of an element tells its degree. In $\mathfrak{g}'(A)$, which contains only $\mathfrak{h}'$, this fails when $\det A = 0$. For $(2, -2; -2, 2)$ the root $\delta = \alpha_1 + \alpha_2$ vanishes on $\mathfrak{h}'$, so $\mathfrak{h}'$ cannot tell the degree $\delta$ from the degree $0$, or $\alpha_1$ from $\alpha_1 + \delta$. Arguments with weight parts need the whole $\mathfrak{h}$.
:::

::: check chk:kmal-algebra

1. Give the dimension of the centre of $\mathfrak{g}(A)$ for $A = 2I_2$, for $(2, -2; -2, 2)$, and for $(2, -3; -3, 2)$.
2. For $(2, -2; -2, 2)$, show that $\mathfrak{g}(A) = \mathfrak{g}'(A) \oplus \mathbb{C}d$ as a vector space.
:::
