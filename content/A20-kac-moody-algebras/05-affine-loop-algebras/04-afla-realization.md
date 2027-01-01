---
title: The realization
---

A derivation that counts the degree turns the central extension into a Kac-Moody algebra. We prove this with the recognition of Chapter 2: relations, generation, and ideals.

Keep the notation of @sec:afla-loop. The map $D(t^n x) = n t^n x$, $D(K) = 0$ is a [[lie-derivation|derivation]] of $\hat L$, the operator $t\,\frac{d}{dt}$. Indeed, $D$ of the bracket @eq:afla-hat-bracket is $(m + n)t^{m+n}[x, y]$, and $[Dt^m x, t^n y] + [t^m x, Dt^n y]$ adds the term $(m + n)\,m\,\delta_{m, -n}(x \mid y)K$, which is $0$. For a derivation $D$ of a Lie algebra $L$, the space $\mathbb{C}d \oplus L$ with $[d, a] = D(a)$ is a Lie algebra: the Jacobi identity with $d$ is the rule $D[a, b] = [Da, b] + [a, Db]$.

::: definition def:afla-affine (Affine Lie algebra) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
The **affine Lie algebra** of $\dot{\mathfrak{g}}$ is $\hat{\mathfrak{g}} = L\dot{\mathfrak{g}} \oplus \mathbb{C}K \oplus \mathbb{C}d$ with $K$ central and
$$ \begin{aligned} &[t^m x + aK + bd,\ t^n y + a'K + b'd] \\ &\quad = t^{m+n}[x, y] + m\,\delta_{m, -n}(x \mid y)\,K + b\,n\,t^n y - b'\,m\,t^m x . \end{aligned} $$ {#eq:afla-full-bracket}
Its *Cartan subalgebra* is $\mathfrak{h} = \dot{\mathfrak{h}} \oplus \mathbb{C}K \oplus \mathbb{C}d$, where $\dot{\mathfrak{h}} = t^0\dot{\mathfrak{h}}$.
:::

The subalgebra $\mathfrak{h}$ is abelian. We view $\lambda \in \dot{\mathfrak{h}}^*$ as an element of $\mathfrak{h}^*$ with $\lambda(K) = \lambda(d) = 0$, and we let $\delta \in \mathfrak{h}^*$ be the form with $\delta(d) = 1$ and $\delta(\dot{\mathfrak{h}} \oplus \mathbb{C}K) = 0$. For $x \in \dot{\mathfrak{g}}_\alpha$ and $h \in \dot{\mathfrak{h}}$, @eq:afla-full-bracket gives
$$ [h + aK + bd,\ t^n x] = (\alpha(h) + nb)\, t^n x, \qquad [h + aK + bd,\ t^n h'] = nb\, t^n h' . $$
So $t^n x$ has the weight $\alpha + n\delta$, and $t^n h'$ has the weight $n\delta$.

## The generators

Let $e_i \in \dot{\mathfrak{g}}_{\alpha_i}$ and $f_i \in \dot{\mathfrak{g}}_{-\alpha_i}$ with $[e_i, f_i] = \alpha_i^\vee$ for $i = 1, \dots, \ell$ (@thm:rtsp-sl2-of-root). The form pairs $\dot{\mathfrak{g}}_{-\theta}$ and $\dot{\mathfrak{g}}_\theta$ (@prop:rtsp-orthogonality), so we can choose $E_0 \in \dot{\mathfrak{g}}_{-\theta}$ and $F_0 \in \dot{\mathfrak{g}}_\theta$ with $(E_0 \mid F_0) = 1$. Put
$$ e_0 = tE_0, \qquad f_0 = t^{-1}F_0, \qquad \alpha_0 = \delta - \theta, \qquad \alpha_0^\vee = K - \theta^\vee , $$
and $\Pi = \{\alpha_0, \dots, \alpha_\ell\}$, $\Pi^\vee = \{\alpha_0^\vee, \dots, \alpha_\ell^\vee\}$. By the weights above, $e_0$ has the weight $-\theta + \delta = \alpha_0$. @fig:afla-realization shows where $e_0$ and $f_0$ sit for $\mathfrak{sl}_3$.

::: figure fig:afla-realization {fig=a20-afla-realization width=0.95}
The layers $t^{-1}\mathfrak{sl}_3$, $\mathfrak{sl}_3$, $t\,\mathfrak{sl}_3$ of $L\mathfrak{sl}_3$, placed by the degree $j = 3n + \operatorname{ht}\alpha$ of $t^n x$ with $x \in \dot{\mathfrak{g}}_\alpha$; the stacked dots count the dimension. The shaded column $j = 1$ holds $e_1, e_2$ and $e_0 = tE_{31}$, and the column $j = -1$ holds the $f_i$. The row "dim" gives the dimension of degree $j$ over all layers.
:::

::: theorem thm:afla-realization (The realization of $X^{(1)}$) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Let $\dot{\mathfrak{g}}$ have type $X$, and let $\hat A = (a_{ij})_{0 \le i, j \le \ell}$ be the matrix of type $X^{(1)}$ that @prop:gcmx-highest-root builds from the matrix $C^T$ of $\dot{\mathfrak{g}}$ (@thm:kmal-finite). Then $(\mathfrak{h}, \Pi, \Pi^\vee)$ is a realization of $\hat A$, and the map that is the identity on $\mathfrak{h}$ and sends $e_i, f_i$ to $e_i, f_i$ is an isomorphism $\mathfrak{g}(\hat A) \to \hat{\mathfrak{g}}$.
:::

::: proof
Plan: compute the pairings of $\Pi$ with $\Pi^\vee$ and compare with @eq:gcmx-extend. Then check the relations, show that the $e_i$, $f_i$ and $\mathfrak{h}$ generate each layer $t^n\dot{\mathfrak{g}}$, and show that each nonzero ideal meets $\mathfrak{h}$. Then @prop:kmal-recognition applies.

*The matrix.* For $i, j \ge 1$, $\langle \alpha_j, \alpha_i^\vee \rangle$ is the entry of $C^T$. Since $\delta$ vanishes on $\dot{\mathfrak{h}}$ and on $K$, and $\theta$, $\alpha_j$ vanish on $K$,
$$ \langle \alpha_0, \alpha_j^\vee \rangle = -\langle \theta, \alpha_j^\vee \rangle, \qquad \langle \alpha_j, \alpha_0^\vee \rangle = -\langle \alpha_j, \theta^\vee \rangle = -\frac{2(\theta \mid \alpha_j)}{(\theta \mid \theta)}, \qquad \langle \alpha_0, \alpha_0^\vee \rangle = \langle \theta, \theta^\vee \rangle = 2 . $$
The first two are $a_{j0}$ and $a_{0j}$ of @eq:gcmx-extend, with $a_{ij} = \langle \alpha_j, \alpha_i^\vee \rangle$. The value $\alpha_j(h_\theta) = 2(\theta \mid \alpha_j)/(\theta \mid \theta)$ holds for every invariant form.

*A realization.* If $\sum_i c_i \alpha_i = 0$, the value at $d$ gives $c_0 = 0$, and then all $c_i = 0$, since $\alpha_1, \dots, \alpha_\ell$ is a basis of $\dot{\mathfrak{h}}^*$. If $\sum_i c_i \alpha_i^\vee = 0$, its component on $K$ gives $c_0 = 0$, and then all $c_i = 0$. The matrix $\hat A$ is affine, so its rank is $\ell$ (@thm:gcmx-trichotomy), and $\dim \mathfrak{h} = \ell + 2 = 2(\ell + 1) - \ell$.

*Relations.* For $i, j \ge 1$ the relations hold in $\dot{\mathfrak{g}}$ (@prop:dynk-serre-hold), and @eq:afla-full-bracket adds no $K$ in degree $0$. The weights give $[h, e_i] = \langle \alpha_i, h \rangle e_i$ and $[h, f_i] = -\langle \alpha_i, h \rangle f_i$ for all $i$ and $h \in \mathfrak{h}$. By @eq:afla-finite-form with $\alpha = -\theta$, and $\nu^{-1}(-\theta) = -\theta^\vee$,
$$ [e_0, f_0] = [tE_0, t^{-1}F_0] = [E_0, F_0] + (E_0 \mid F_0)K = K - \theta^\vee = \alpha_0^\vee . $$
For $j \ge 1$, $[e_0, f_j] = t[E_0, f_j]$ lies in $t\,\dot{\mathfrak{g}}_{-\theta - \alpha_j}$, and $[e_j, f_0] = t^{-1}[e_j, F_0]$ lies in $t^{-1}\dot{\mathfrak{g}}_{\theta + \alpha_j}$. By @prop:dynk-highest, $\theta + \alpha_j$ is not a root, so both brackets are $0$.

*Generation.* Let $\mathfrak{g}'$ be the subalgebra generated by $\mathfrak{h}$ and all $e_i, f_i$. By @prop:dynk-serre-hold, $e_i$, $f_i$ ($i \ge 1$) and $\dot{\mathfrak{h}}$ generate $t^0\dot{\mathfrak{g}}$. For $n \in \mathbb{Z}$ let $V_n = \{x \in \dot{\mathfrak{g}} : t^n x \in \mathfrak{g}'\}$. Since $[y, t^n x] = t^n[y, x]$ for $y \in \dot{\mathfrak{g}}$, each $V_n$ is an ideal of $\dot{\mathfrak{g}}$. Now $E_0 \in V_1$, so $V_1 = \dot{\mathfrak{g}}$, as $\dot{\mathfrak{g}}$ is simple. For $n \ge 1$ the bracket $[tx, t^n y] = t^{n+1}[x, y]$ has no $K$, so $V_n = \dot{\mathfrak{g}}$ gives $[\dot{\mathfrak{g}}, \dot{\mathfrak{g}}] \subseteq V_{n+1}$; and $\dot{\mathfrak{g}}$ is perfect. By induction $V_n = \dot{\mathfrak{g}}$ for all $n \ge 1$. In the same way $F_0 \in V_{-1}$ gives $V_{-1} = \dot{\mathfrak{g}}$, and $[t^{-1}x, t^n y] = t^{n-1}[x, y]$ for $n \le -1$ gives $V_n = \dot{\mathfrak{g}}$ for all $n \le -1$. Since $K, d \in \mathfrak{h}$, we get $\mathfrak{g}' = \hat{\mathfrak{g}}$.

*Ideals.* Let $I$ be an ideal with $I \cap \mathfrak{h} = 0$. The algebra $\hat{\mathfrak{g}}$ is spanned by weight vectors, and $\delta$ is independent of $\dot{\mathfrak{h}}^*$. So its weight spaces are $\mathfrak{h}$ for the weight $0$, the lines $t^n \dot{\mathfrak{g}}_\alpha$ for $\alpha + n\delta$ with $\alpha \in \dot\Delta$ (@thm:rtsp-dim-one), and $t^n\dot{\mathfrak{h}}$ for $n\delta$ with $n \ne 0$. By @lem:kmal-weight-parts, $I$ is the sum of its parts in these spaces, and its part in $\mathfrak{h}$ is $0$.

Suppose that $t^n X \in I$ with $0 \ne X \in \dot{\mathfrak{g}}_\alpha$. Choose $Y \in \dot{\mathfrak{g}}_{-\alpha}$ with $(X \mid Y) = 1$. By @eq:afla-finite-form, $[t^n X, t^{-n} Y] = \nu^{-1}(\alpha) + nK$. It lies in $I \cap \mathfrak{h}$, and it is not $0$, since $\nu^{-1}(\alpha) \ne 0$ lies in $\dot{\mathfrak{h}}$. Suppose instead that $t^n h \in I$ with $n \ne 0$ and $0 \ne h \in \dot{\mathfrak{h}}$. The form is nondegenerate on $\dot{\mathfrak{h}}$ (@cor:rtsp-form-on-h), so there is $h' \in \dot{\mathfrak{h}}$ with $(h \mid h') = 1$. Then $[t^n h, t^{-n}h'] = nK$ is a nonzero element of $I \cap \mathfrak{h}$. Both cases are impossible, so $I = 0$.

Now @prop:kmal-recognition gives the isomorphism $\mathfrak{g}(\hat A) \to \hat{\mathfrak{g}}$.
:::

Only the weights $n\delta$ with $n \ne 0$ need the central term here: without $K$, the bracket $[t^n X, t^{-n} Y]$ would still be $\nu^{-1}(\alpha) \ne 0$, but $[t^n h, t^{-n} h']$ would be $[h, h'] = 0$.

## First consequences

By construction $\theta = \delta - \alpha_0$, so $\delta - \alpha_0$ is the highest root of $\dot{\mathfrak{g}}$, the remark of @sec:ivbf-affine. By @prop:gcmx-highest-root the marks of $\hat A$ are $a_0 = 1$ and the coefficients $a_j$ of $\theta = \sum_{j \ge 1} a_j \alpha_j$. So the null root of @def:ivbf-normalized is $\sum_i a_i \alpha_i = \alpha_0 + \theta = \delta$, the $\delta$ of this section. Also $\langle \alpha_i, d \rangle = \delta_{i0}$, as for the element $d$ of @sec:ivbf-affine.

The derived algebra is $[\hat{\mathfrak{g}}, \hat{\mathfrak{g}}] = \hat L = L\dot{\mathfrak{g}} \oplus \mathbb{C}K$, since $\hat L$ is perfect and $[d, t^n x] = n t^n x$, $[d, t^0 x] = 0$. So $\hat L$ is the algebra $\mathfrak{g}'(\hat A)$ of @prop:kmal-derived, and the loop algebra is $\mathfrak{g}'(\hat A)/\mathbb{C}K$. The algebra of @sec:afla-opening is the case $\dot{\mathfrak{g}} = \mathfrak{sl}_2$, with $E_0 = f$ and $F_0 = e$.

::: example ex:afla-g2 (The matrix of $G_2^{(1)}$ and of $C_2^{(1)}$)
For $G_2$ with $\alpha_1$ short, $C^T = \left(\begin{smallmatrix} 2 & -3 \\ -1 & 2 \end{smallmatrix}\right)$ and $\theta = 3\alpha_1 + 2\alpha_2$, a long root. Then $\langle \theta, \alpha_1^\vee \rangle = 3 \cdot 2 + 2 \cdot (-3) = 0$ and $\langle \theta, \alpha_2^\vee \rangle = 3 \cdot (-1) + 2 \cdot 2 = 1$. With $(\alpha_2 \mid \alpha_2) = 2$ and $(\alpha_1 \mid \alpha_1) = \tfrac23$, we get $\theta^\vee = \alpha_1^\vee + 2\alpha_2^\vee$, so $\langle \alpha_1, \theta^\vee \rangle = 2 - 2 = 0$ and $\langle \alpha_2, \theta^\vee \rangle = -3 + 4 = 1$. So the row and column of $0$ are $(2, 0, -1)$:
$$ \hat A = \begin{pmatrix} 2 & 0 & -1 \\ 0 & 2 & -3 \\ -1 & -1 & 2 \end{pmatrix} . $$
For $C_2$ with $\alpha_1$ short, $C^T = \left(\begin{smallmatrix} 2 & -2 \\ -1 & 2 \end{smallmatrix}\right)$, $\theta = 2\alpha_1 + \alpha_2$ and $\theta^\vee = \alpha_1^\vee + \alpha_2^\vee$. Here $\langle \theta, \alpha_1^\vee \rangle = 2$, $\langle \theta, \alpha_2^\vee \rangle = 0$, $\langle \alpha_1, \theta^\vee \rangle = 1$ and $\langle \alpha_2, \theta^\vee \rangle = 0$, so the row and column of $0$ are $(2, -1, 0)$ and $(2, -2, 0)$. The test `TestUntwisted` builds $\hat{\mathfrak{g}}$ from matrices and checks all relations for $A_1^{(1)}$, $A_2^{(1)}$, $C_2^{(1)}$ and $G_2^{(1)}$.
:::

::: check chk:afla-realization

1. For $\dot{\mathfrak{g}} = \mathfrak{sl}_3$, take $E_0 = E_{31}$. Find $F_0$ with $(E_0 \mid F_0) = 1$ for the form $\operatorname{tr}(xy)$, and compute $[e_0, f_0]$.
2. Explain why $V_1$ is an ideal of $\dot{\mathfrak{g}}$, but $\{x : tx \in I\}$ need not be one when $I$ is only a subspace.
:::
