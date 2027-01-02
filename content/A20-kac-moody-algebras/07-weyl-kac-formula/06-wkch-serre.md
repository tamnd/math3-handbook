---
title: Serre's relations are enough
---

For symmetrizable $A$, the Serre relations generate the whole ideal $\mathfrak{r}$: this is the **Gabber-Kac theorem**. The proof puts a part of $\mathfrak{r}$ into Verma modules, where the Casimir operator controls the weights.

## The setting

Let $A$ be a symmetrizable generalized Cartan matrix, with a standard invariant form and a Weyl vector $\rho$. Write $\tilde{\mathfrak{g}} = \tilde{\mathfrak{g}}(A)$, let $\mathfrak{r}$ be its ideal of @thm:kmal-big-algebra, and put $\mathfrak{r}_\pm = \mathfrak{r} \cap \tilde{\mathfrak{n}}_\pm$. Each $\mathfrak{g}(A)$-module is a $\tilde{\mathfrak{g}}$-module through the quotient map, and $\mathfrak{r}$ acts on it by $0$.

The Serre elements are the elements $(\operatorname{ad} e_i)^{1 - a_{ij}} e_j$ and $(\operatorname{ad} f_i)^{1 - a_{ij}} f_j$ of $\tilde{\mathfrak{g}}$ with $i \neq j$. Let $\mathfrak{s}$ be the ideal of $\tilde{\mathfrak{g}}$ that they generate. By @thm:kmal-serre, $\mathfrak{s} \subseteq \mathfrak{r}$. Three small facts come first.

1. *$\mathfrak{r}_+$ and $\mathfrak{r}_-$ are ideals of $\tilde{\mathfrak{g}}$.* Let $x \in \mathfrak{r}_+$ have the weight $\alpha$. Then $[e_j, x]$ and $[h, x]$ lie in $\mathfrak{r}_+$. The weight $\alpha - \alpha_j$ of $[f_j, x]$ is in $Q_+ \setminus \{0\}$, or it is $0$, or it is not a weight of $\tilde{\mathfrak{g}}$. So $[f_j, x]$ lies in $\mathfrak{r}_+$, or in $\mathfrak{r} \cap \mathfrak{h} = 0$, or it is $0$. By the Jacobi identity, the $y$ with $[y, \mathfrak{r}_+] \subseteq \mathfrak{r}_+$ form a subalgebra. It contains the generators, so it is $\tilde{\mathfrak{g}}$. The same holds for $\mathfrak{r}_-$.
2. *$\mathfrak{r}$ has no part of weight $\pm\alpha_i$.* By part 4 of @thm:kmal-big-algebra, $\tilde{\mathfrak{g}}_{-\alpha_i} = \mathbb{C}f_i$. If $f_i \in \mathfrak{r}$, then $\alpha_i^\vee = [e_i, f_i] \in \mathfrak{r} \cap \mathfrak{h} = 0$, which is false. Apply $\tilde{\omega}$ for $e_i$.
3. *$\mathfrak{s} = \mathfrak{s}_- \oplus \mathfrak{s}_+$ with $\mathfrak{s}_\pm = \mathfrak{s} \cap \tilde{\mathfrak{n}}_\pm$.* The ideal $\mathfrak{s}$ is stable under $\operatorname{ad}\mathfrak{h}$, so it is the sum of its weight parts (@lem:kmal-weight-parts), and $\mathfrak{s} \cap \mathfrak{h} \subseteq \mathfrak{r} \cap \mathfrak{h} = 0$. Also $\mathfrak{s}_- = \mathfrak{s} \cap \mathfrak{r}_-$ is an ideal.

## The radical inside Verma modules

For $\lambda \in \mathfrak{h}^*$ let $T_\lambda$ be the tensor module of @thm:kmal-big-algebra, with the word $1_\lambda$ of degree $0$. Let $v_\lambda \in M(\lambda)$ be as in @prop:ihwm-verma.

::: lemma lem:wkch-radical-verma (The radical modulo its square) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
The space $N = \mathfrak{r}_- / [\mathfrak{r}_-, \mathfrak{r}_-]$ is a $\tilde{\mathfrak{g}}$-module under the bracket. It is isomorphic to a submodule of $\bigoplus_j M(-\alpha_j)$. So $N$ is a restricted $\mathfrak{g}(A)$-module, and $\Omega$ acts by $0$ on $N$ and on each quotient of $N$.
:::

::: proof
*Plan.* We map $\mathfrak{r}_-$ to $\bigoplus_j M(-\alpha_j)$ through the tensor module $T_0$. The map respects the action, and its kernel contains $[\mathfrak{r}_-, \mathfrak{r}_-]$. The theorem of Poincaré, Birkhoff and Witt shows that the kernel is no larger. Then we compute $\Omega$.

*Maps to Verma modules.* Let $q_\lambda \colon T_\lambda \to M(\lambda)$ map the word $v_{i_1} \otimes \cdots \otimes v_{i_k}$ to $f_{i_1} \cdots f_{i_k} v_\lambda$. It commutes with the $f_i$ and with $\mathfrak{h}$. If it commutes with $e_i$ on $a$, then
$$ q_\lambda\big(e_i(v_k \otimes a)\big) = f_k e_i\, q_\lambda(a) + \delta_{ik}\, \alpha_i^\vee q_\lambda(a) = e_i f_k\, q_\lambda(a) , $$
because $[e_i, f_k] = \delta_{ik}\alpha_i^\vee$. The base is $q_\lambda(e_i 1_\lambda) = 0 = e_i v_\lambda$, so induction on the degree gives $q_\lambda e_i = e_i q_\lambda$. The elements of $\tilde{\mathfrak{g}}$ that commute with $q_\lambda$ form a subalgebra, so $q_\lambda$ is a map of $\tilde{\mathfrak{g}}$-modules. For $u \in U(\tilde{\mathfrak{n}}_-)$ this gives $q_\lambda(u 1_\lambda) = \pi(u) v_\lambda$, where $\pi \colon U(\tilde{\mathfrak{n}}_-) \to U(\mathfrak{n}_-)$ comes from the quotient map.

*Words that end in $v_j$.* In $T_0$ we have $e_i v_j = v_j \otimes e_i 1_0 + \delta_{ij}\, \alpha_i^\vee 1_0 = 0$. Let $T_0^{(j)}$ be the span of the words that end in $v_j$. By induction on the degree, $e_i$ maps $T_0^{(j)}$ into itself, so it is a submodule. The map $\varphi_j \colon w \otimes v_j \mapsto w$ is a bijection from $T_0^{(j)}$ to $T_{-\alpha_j}$. It keeps the weights and commutes with the $f_i$. The rules for $e_i$ agree on both sides, with the bases $e_i v_j = 0$ and $e_i 1_{-\alpha_j} = 0$. So $\varphi_j$ is an isomorphism of $\tilde{\mathfrak{g}}$-modules. Let $p$ be the sum of the maps $q_{-\alpha_j} \circ \varphi_j$, from $\bigoplus_j T_0^{(j)}$ to $\bigoplus_j M(-\alpha_j)$.

*The map $D$.* For $x \in \mathfrak{r}_-$ the element $x 1_0$ has positive degree, so it lies in $\bigoplus_j T_0^{(j)}$. Put $D(x) = p(x 1_0)$. For $y \in \tilde{\mathfrak{g}}$,
$$ D([y, x]) = y\, D(x) - p\big(x\, (y 1_0)\big) . $$
If $y \in \mathfrak{h}$ or $y \in \tilde{\mathfrak{n}}_+$, then $y 1_0 = 0$, because $\tilde{\mathfrak{n}}_+$ is generated by the $e_i$. If $y \in \tilde{\mathfrak{n}}_-$, then $p(x\,(y 1_0)) = x\, p(y 1_0) = 0$, since $x \in \mathfrak{r}$ acts by $0$ on $M(-\alpha_j)$. So $D$ is a map of $\tilde{\mathfrak{g}}$-modules. For $x, x' \in \mathfrak{r}_-$ it gives $D([x, x']) = x\, D(x') = 0$.

*The kernel.* Write $F = \tilde{\mathfrak{n}}_-$ and $\mathfrak{a} = \mathfrak{r}_-$. By part 4 of @thm:kmal-big-algebra and @thm:pbw-free-envelope, $U(F)$ is the free associative algebra on $f_1, \dots, f_n$. The map $u \mapsto u 1_0$ sends a word in the $f_i$ to the same word in the $v_i$. Let $x \in \mathfrak{a}$, and write $x = \sum_j u_j f_j$ with $u_j \in U(F)$. Then
$$ D(x) = \sum_j q_{-\alpha_j}\big(u_j 1_{-\alpha_j}\big) = \sum_j \pi(u_j)\, v_{-\alpha_j} . $$
Let $D(x) = 0$. Since $M(-\alpha_j)$ is free over $U(\mathfrak{n}_-)$ (@prop:ihwm-verma), each $\pi(u_j)$ is $0$. Now $F/\mathfrak{a} \cong \mathfrak{n}_-$, and by the universal property the kernel of $\pi$ is the ideal $U(F)\mathfrak{a}U(F)$. It equals $\mathfrak{a}U(F)$, because $ya = ay + [y, a]$ with $[y, a] \in \mathfrak{a}$ for $y \in F$ and $a \in \mathfrak{a}$. So $x \in \mathfrak{a}U(F)F$.

Take a basis of $\mathfrak{a}$ and extend it by elements $c_t$ to a basis of $F$, with the basis of $\mathfrak{a}$ first in the order. By @thm:pbw-theorem, for $\mathfrak{a}$ and for $F$, the subalgebra generated by $\mathfrak{a}$ is $U(\mathfrak{a})$, with the ordered monomials $a^S$ as a basis. Also $U(F) = \bigoplus_K U(\mathfrak{a})\, c^K$ over the ordered monomials $c^K$ in the $c_t$. Let $U(\mathfrak{a})_+$ be the span of the monomials of positive degree in $U(\mathfrak{a})$. Now $U(F)F$ is the kernel of the map $U(F) \to \mathbb{C}$ that kills $F$, so it is spanned by the monomials $a^S c^K$ of positive degree. Left multiplication by $a \in \mathfrak{a}$ maps $U(\mathfrak{a})c^K$ into itself. So $\mathfrak{a}U(F)F$ lies in $(U(\mathfrak{a})_+)^2 \oplus \bigoplus_{K \neq 0} U(\mathfrak{a})c^K$, and $x \in (U(\mathfrak{a})_+)^2$, the part with $K = 0$.

The map $\mathfrak{a} \to \mathfrak{a}/[\mathfrak{a}, \mathfrak{a}]$ gives an algebra map from $U(\mathfrak{a})$ to $U(\mathfrak{a}/[\mathfrak{a}, \mathfrak{a}])$. That is the polynomial algebra $S(\mathfrak{a}/[\mathfrak{a}, \mathfrak{a}])$ (@sec:pbw-opening). The map sends $(U(\mathfrak{a})_+)^2$ to degree at least $2$, and $x$ to its class in degree $1$. So this class is $0$, and $x \in [\mathfrak{a}, \mathfrak{a}]$.

*The Casimir operator.* So $D$ gives an injective map from $N$ to $\bigoplus_j M(-\alpha_j)$, and $\mathfrak{r}$ acts by $0$ on $N$. The image is restricted, since each $M(\lambda)$ is restricted (@lem:ivbf-generated). By @cor:ivbf-value and @eq:ivbf-coroot, $\Omega$ acts on $M(-\alpha_j)$ by
$$ (\alpha_j \mid \alpha_j) - 2(\rho \mid \alpha_j) = (\alpha_j \mid \alpha_j)\big(1 - \langle \rho, \alpha_j^\vee \rangle\big) = 0 . $$
The formula @eq:ivbf-casimir defines $\Omega$ on every restricted module, so maps of modules commute with it. Hence $\Omega = 0$ on $N$ and on its quotients.
:::

## The lowest weights of the radical

::: lemma lem:wkch-radical-weights (Lowest weights of the radical) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $\mathfrak{i} \subseteq \mathfrak{r}_-$ be an ideal of $\tilde{\mathfrak{g}}$ with $\mathfrak{i} \neq \mathfrak{r}_-$. Let $-\alpha$ be a weight of $\mathfrak{r}_-/\mathfrak{i}$ of least height. Then $\alpha$ is not a simple root, and $|\alpha|^2 = 2(\rho \mid \alpha)$.
:::

::: proof
Ideals of $\tilde{\mathfrak{g}}$ are sums of their weight parts. If $\beta + \gamma = \alpha$ with $\beta, \gamma \in Q_+ \setminus \{0\}$, then $\operatorname{ht}\beta < \operatorname{ht}\alpha$, so $(\mathfrak{r}_-)_{-\beta} \subseteq \mathfrak{i}$. Hence $[\mathfrak{r}_-, \mathfrak{r}_-]_{-\alpha} \subseteq \mathfrak{i}$. Choose $x \in (\mathfrak{r}_-)_{-\alpha}$ with $x \notin \mathfrak{i}$. Its class $u$ in the quotient $\mathfrak{r}_-/(\mathfrak{i} + [\mathfrak{r}_-, \mathfrak{r}_-])$ of $N$ is not $0$.

The element $[e_i, x]$ lies in $\mathfrak{r}_-$, with the weight $-\alpha + \alpha_i$. If $\alpha - \alpha_i \in Q_+ \setminus \{0\}$, its height is smaller, so $[e_i, x] \in \mathfrak{i}$. Otherwise $-\alpha + \alpha_i$ is not a weight of $\tilde{\mathfrak{n}}_-$, and $[e_i, x] = 0$. So $e_i u = 0$ for all $i$, and $u$ generates a module as in @eq:ivbf-top with $\Lambda = -\alpha$. By @cor:ivbf-value and @lem:wkch-radical-verma,
$$ 0 = \Omega u = (-\alpha \mid -\alpha + 2\rho)\, u = \big(|\alpha|^2 - 2(\rho \mid \alpha)\big)\, u . $$
Last, $\alpha$ is not simple by fact 2.
:::

Take $\mathfrak{i}$ to be the ideal generated by the parts $(\mathfrak{r}_-)_{-\alpha}$ with $|\alpha|^2 = 2(\rho \mid \alpha)$. The lemma shows that $\mathfrak{i} = \mathfrak{r}_-$: otherwise its weight $-\alpha$ would have $(\mathfrak{r}_-)_{-\alpha} \subseteq \mathfrak{i}$. In the words of @sec:wkch-linkage, the lowest weights of $\mathfrak{r}_-$ lie in $S(0)$, since $|{-\alpha} + \rho|^2 = |\rho|^2$ means $|\alpha|^2 = 2(\rho \mid \alpha)$.

The Serre elements have such weights. Let $m = 1 - a_{ij}$ and $\alpha = m\alpha_i + \alpha_j$. By @eq:ivbf-coroot, $2(\alpha_i \mid \alpha_j) = a_{ij}(\alpha_i \mid \alpha_i)$, so
$$ |\alpha|^2 = \big(m^2 + m a_{ij}\big)(\alpha_i \mid \alpha_i) + (\alpha_j \mid \alpha_j) = m(\alpha_i \mid \alpha_i) + (\alpha_j \mid \alpha_j) = 2(\rho \mid \alpha) . $$
For $\mathfrak{sl}_3$ and $(\operatorname{ad} f_1)^2 f_2$, both sides are $6$. @fig:wkch-radical shows the radical for $a_{12} = a_{21} = -3$, with the curve $|\beta|^2 = 2(\rho \mid \beta)$.

::: figure fig:wkch-radical {fig=a20-wkch-radical width=0.6}
The degrees $(a, b)$ of $\tilde{\mathfrak{n}}_-$ for $a_{12} = a_{21} = -3$, with $a, b \le 7$. Open dots: $\mathfrak{r}$ is $0$ there. Filled dots: $\mathfrak{r}$ is not $0$; its dimension is that of the free Lie algebra minus $m(a, b)$. The curve is $a^2 + b^2 - 3ab = a + b$. The lowest filled dots are the Serre degrees $(4, 1)$ and $(1, 4)$, on the curve.
:::

## The theorem

::: theorem thm:wkch-gabber-kac (Gabber-Kac theorem) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $A$ be a symmetrizable generalized Cartan matrix. Then the Serre elements generate $\mathfrak{r}$ as an ideal of $\tilde{\mathfrak{g}}(A)$. So $\mathfrak{g}(A)$ is the Lie algebra with the generators $e_i$, $f_i$ and $\mathfrak{h}$, the relations @eq:kmal-relations and the Serre relations @eq:kmal-serre.
:::

::: proof
We show $\mathfrak{s} = \mathfrak{r}$. By fact 3 it is enough to show $\mathfrak{s}_- = \mathfrak{r}_-$ and $\mathfrak{s}_+ = \mathfrak{r}_+$.

Suppose that $\mathfrak{s}_- \neq \mathfrak{r}_-$. Let $-\alpha$ be a weight of $\mathfrak{r}_-/\mathfrak{s}_-$ of least height, so $|\alpha|^2 = 2(\rho \mid \alpha)$ by @lem:wkch-radical-weights. In $\mathfrak{g}^1 = \tilde{\mathfrak{g}}/\mathfrak{s}$ the Serre relations hold. The proof of @prop:kmal-locally-nilpotent uses only these and @eq:kmal-relations, so $\operatorname{ad} e_i$ and $\operatorname{ad} f_i$ are locally nilpotent on $\mathfrak{g}^1$.

Since $\mathfrak{s} \cap \mathfrak{r}_- = \mathfrak{s}_-$, the module $\mathfrak{r}_-/\mathfrak{s}_-$ is a submodule of $\mathfrak{g}^1$. It is the sum of its weight spaces, so @lem:rirt-integrable-invariant applies to it, with $E = \operatorname{ad} e_i$ and $F = \operatorname{ad} f_i$, and its set of weights is $W$-stable. Then $r_i(-\alpha) = -\alpha + \langle \alpha, \alpha_i^\vee \rangle \alpha_i$ is a weight, so it is in $-Q_+$, with the height $\operatorname{ht}\alpha - \langle \alpha, \alpha_i^\vee \rangle$. As the height of $\alpha$ is least, $\langle \alpha, \alpha_i^\vee \rangle \le 0$ for all $i$.

Write $\alpha = \sum_i k_i \alpha_i$ with all $k_i \ge 0$ and some $k_i > 0$. By @eq:ivbf-coroot,
$$ |\alpha|^2 = \sum_i k_i\, \frac{(\alpha_i \mid \alpha_i)}{2}\, \langle \alpha, \alpha_i^\vee \rangle \le 0 , \qquad 2(\rho \mid \alpha) = \sum_i k_i\, (\alpha_i \mid \alpha_i) > 0 . $$
This contradicts $|\alpha|^2 = 2(\rho \mid \alpha)$. So $\mathfrak{s}_- = \mathfrak{r}_-$.

The map $\tilde{\omega}$ of Chapter 2 sends each Serre element to $\pm$ a Serre element, so $\tilde{\omega}(\mathfrak{s}) = \mathfrak{s}$. Also $\tilde{\omega}(\mathfrak{r}) = \mathfrak{r}$, and $\tilde{\omega}$ exchanges $\tilde{\mathfrak{n}}_+$ and $\tilde{\mathfrak{n}}_-$. Hence $\mathfrak{s}_+ = \tilde{\omega}(\mathfrak{s}_-) = \tilde{\omega}(\mathfrak{r}_-) = \mathfrak{r}_+$.
:::

So for symmetrizable $A$ the two ideals of @pit:kmal-serre-not-definition are equal. The proof needs the invariant form, through $\Omega$.

## Serre's theorem

The finite case gives the theorem that A9 stated without proof.

::: corollary cor:wkch-serre (Serre's theorem) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $C$ be the Cartan matrix of a root system $\Phi$ (@def:dynk-cartan-matrix), and let $A = C^T$. Then the algebra $L(C)$ of @def:dynk-serre-relations is isomorphic to $\mathfrak{g}(A)$, with $h_i \mapsto \alpha_i^\vee$. This proves @thm:dynk-serre.
:::

::: proof
The entries are $a_{ij} = c_{ji} = 2(\alpha_i, \alpha_j)/(\alpha_i, \alpha_i)$, so $A$ is a generalized Cartan matrix. So $A = DB$, with $D$ diagonal with the entries $2/(\alpha_i, \alpha_i)$ and $B$ the positive definite matrix of the inner products. Hence $A$ is symmetrizable and of finite type (@thm:gcmx-form), and $\det A = \det D \det B \neq 0$. Hence $\mathfrak{h}$ has the basis $\alpha_1^\vee, \dots, \alpha_n^\vee$. Under $h_i \mapsto \alpha_i^\vee$, the relations (S1) to (S3) are @eq:kmal-relations, since $[\alpha_i^\vee, e_j] = a_{ij} e_j = c_{ji} e_j$. The relations (S4) are the Serre elements. So $L(C) = \tilde{\mathfrak{g}}(A)/\mathfrak{s} = \mathfrak{g}(A)$ by @thm:wkch-gabber-kac.

By @cor:rirt-finite-dimensional, $\mathfrak{g}(A)$ has finite dimension and $\Delta$ is finite. Let $I \neq 0$ be an abelian ideal. By @sec:kmal-algebra, $I$ contains some $h \in \mathfrak{h}$ with $h \neq 0$. Since $\det A \neq 0$, the $\alpha_i$ form a basis of $\mathfrak{h}^*$, so $\langle \alpha_i, h \rangle \neq 0$ for some $i$. Then $e_i = [h, e_i]/\langle \alpha_i, h \rangle$ and $f_i$ lie in $I$, and $[e_i, f_i] = \alpha_i^\vee \neq 0$. So $I$ is not abelian, and $\mathfrak{g}(A)$ is semisimple.

The space $\mathfrak{h}$ is toral, since each $\operatorname{ad} h$ is diagonal in a basis of root vectors. A toral subalgebra that contains $\mathfrak{h}$ is abelian (@prop:rtsp-toral-abelian), so it lies in $\mathfrak{g}_0 = \mathfrak{h}$. So $\mathfrak{h}$ is maximal, and its roots are the set $\Delta$, a root system (@thm:rsys-from-lie). Each root is in $Q_+$ or in $-Q_+$, and the $\alpha_i$ are linearly independent, so $\Pi$ is a base. The coroot of $\alpha_i$ is the element of $[\mathfrak{g}_{\alpha_i}, \mathfrak{g}_{-\alpha_i}]$ where $\alpha_i$ is $2$ (@def:rtsp-coroot), so it is $\alpha_i^\vee$. Hence the Cartan matrix of $\Pi$ has the entries $\langle \alpha_i, \alpha_j^\vee \rangle = a_{ji} = c_{ij}$. By @thm:dynk-cartan-determines, $\Delta$ is isomorphic to $\Phi$.
:::

The corollary closes a gap of A9. There @thm:dynk-serre is stated without proof, and the isomorphism theorem (@thm:dynk-isomorphism) and the existence of the five exceptional algebras rest on it. The argument is not a circle. From A9 the proof takes @prop:rtsp-toral-abelian, @thm:rsys-from-lie and @thm:dynk-cartan-determines, which come before Serre's theorem there. The results of the earlier chapters that lead to @thm:wkch-gabber-kac use neither Serre's theorem nor the isomorphism theorem.

For $\mathfrak{sl}_3$ this says: six generators, the relations (S1) to (S3), and the four relations $(\operatorname{ad} e_1)^2 e_2 = (\operatorname{ad} e_2)^2 e_1 = 0$ and $(\operatorname{ad} f_1)^2 f_2 = (\operatorname{ad} f_2)^2 f_1 = 0$ give an algebra of dimension $8$. Without (S4) the algebra $\tilde{\mathfrak{g}}$ has infinite dimension.

::: check chk:wkch-serre

1. For $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ find the degrees of the Serre elements in $\tilde{\mathfrak{n}}_-$, and check $|\alpha|^2 = 2(\rho \mid \alpha)$ for them.
2. For $\mathfrak{sl}_3$, find the degrees of height $3$ where $\mathfrak{r}_-$ is not $0$, and the dimension of $\mathfrak{r}_-$ there.
:::
