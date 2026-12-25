---
title: From root systems to Lie algebras
---

Every semisimple Lie algebra gives a root system. Can we go back? We first look for relations in the algebra that use only the Cartan matrix.

## Generators of a semisimple algebra

Let $L$ be a semisimple Lie algebra over $\mathbb{C}$ with a maximal toral subalgebra $H$, the root system $\Phi$ and a base $\alpha_1, \dots, \alpha_n$ of $\Phi$. For each $i$ we take the copy of $\mathfrak{sl}_2$ of the root $\alpha_i$ (@thm:rtsp-sl2-of-root):
$$ e_i \in L_{\alpha_i}, \qquad f_i \in L_{-\alpha_i}, \qquad h_i = h_{\alpha_i} = [e_i, f_i] . $$
By Chapter 6, $\beta(h_i) = \langle\beta, \alpha_i\rangle$ for every root $\beta$. So $h_i$ acts on $L_{\alpha_j}$ by the number $\langle\alpha_j, \alpha_i\rangle = c_{ji}$. Look at the order of the indices: the index of $h$ is the second one.

::: definition def:dynk-serre-relations (Serre relations)
Let $C = (c_{ij})$ be the Cartan matrix of a base with $n$ elements. The **Serre relations** of $C$ are the following relations for $3n$ elements $e_i, f_i, h_i$, for all $i$ and $j$ from $1$ to $n$.

- (S1) $[h_i, h_j] = 0$.
- (S2) $[e_i, f_i] = h_i$, and $[e_i, f_j] = 0$ for $i \neq j$.
- (S3) $[h_i, e_j] = c_{ji}e_j$ and $[h_i, f_j] = -c_{ji}f_j$.
- (S4) $(\operatorname{ad} e_i)^{1 - c_{ji}}(e_j) = 0$ and $(\operatorname{ad} f_i)^{1 - c_{ji}}(f_j) = 0$ for $i \neq j$.

We write $L(C)$ for the Lie algebra over $\mathbb{C}$ with the generators $e_i, f_i, h_i$ and these relations (@def:pbw-relations).
:::

::: lean def:dynk-serre-relations
:::

Here $c_{ji} = \langle\alpha_j, \alpha_i\rangle \leq 0$ for $i \neq j$, so the exponent $1 - c_{ji}$ is $1$, $2$, $3$ or $4$. For $c_{ji} = 0$ the relation (S4) says $[e_i, e_j] = 0$. In general it says that the string of $\alpha_j$ along $\alpha_i$ ends at $\alpha_j - c_{ji}\alpha_i$.

::: proposition prop:dynk-serre-hold (The relations hold in $L$) {lean="none: needs the standard generators of a semisimple Lie algebra; Mathlib has the relations only in its own construction"}
The elements $e_i, f_i, h_i$ of $L$ satisfy the Serre relations of the Cartan matrix of $\Phi$, and they generate the Lie algebra $L$.
:::

::: proof
(S1) holds because $H$ is abelian, and (S3) because $e_j \in L_{\alpha_j}$, $f_j \in L_{-\alpha_j}$ and $\alpha_j(h_i) = c_{ji}$. The first part of (S2) is the choice of $f_i$. For $i \neq j$ we have $[e_i, f_j] \in L_{\alpha_i - \alpha_j}$. By (B2), $\alpha_i - \alpha_j$ is not a root, and it is not $0$. So the bracket is $0$.

For (S4) consider the string of $\alpha_j$ along $\alpha_i$. Since $\alpha_j - \alpha_i$ is not a root, $r = 0$, and $q = -\langle\alpha_j, \alpha_i\rangle = -c_{ji}$ by @prop:rsys-strings. So $\alpha_j + (1 - c_{ji})\alpha_i$ is not a root. It is not $0$ either, so its root space is $0$, and this space contains $(\operatorname{ad} e_i)^{1 - c_{ji}}(e_j)$. For the $f_i$ replace each root by its negative.

*They generate $L$.* Let $K$ be the subalgebra that they generate. The element $h_\alpha$ is a multiple of $t_\alpha$, and the $\alpha_i$ form a basis of $H^*$. So the $h_i$ form a basis of $H$, and $H \subseteq K$. We show $L_\beta \subseteq K$ for every positive root $\beta$ by induction on the height. For a simple root $L_{\alpha_i} = \mathbb{C}e_i$. If $\beta$ is not simple, then $\beta = \beta' + \alpha_i$ with a positive root $\beta'$ by @prop:rsys-add-simple. By part 3 of @prop:rtsp-string, $L_\beta = [L_{\alpha_i}, L_{\beta'}] \subseteq K$. The same argument with the $f_i$ gives $L_{-\beta} \subseteq K$. So $K = L$.
:::

::: example ex:dynk-serre-sp4 (The order of the indices in $\mathfrak{sp}_4$)
In $\mathfrak{sp}_4$ take the base $\alpha_1 = \varepsilon_1 - \varepsilon_2$ and $\alpha_2 = 2\varepsilon_2$ of $C_2$. With $1' = 3$ and $2' = 4$ as in Chapter 6, we choose
$$ e_1 = E_{12} - E_{43}, \quad e_2 = E_{24}, \quad f_1 = E_{21} - E_{34}, \quad f_2 = E_{42} . $$
Then $h_1 = E_{11} - E_{22} - E_{33} + E_{44}$ and $h_2 = E_{22} - E_{44}$. We compute $[h_1, e_2] = -2e_2$ and $[h_2, e_1] = -e_1$. The Cartan matrix has $c_{12} = \langle\alpha_1, \alpha_2\rangle = -1$ and $c_{21} = \langle\alpha_2, \alpha_1\rangle = -2$. So $h_1$ acts on $e_2$ by $c_{21}$, and not by $c_{12}$.

The same order appears in (S4). We have $[e_1, e_2] = E_{14} + E_{23}$ and $[e_1, [e_1, e_2]] = 2E_{13}$, which is not $0$. The third bracket with $e_1$ is $0$. So the exponent for $i = 1$, $j = 2$ is $3 = 1 - c_{21}$. For $\mathfrak{sl}_3$ both entries are $-1$, and a wrong order would not be visible.
:::

## Serre's theorem

By @prop:pbw-free-universal there is a homomorphism from the free Lie algebra on $3n$ generators to $L$ that sends the generators to the elements $e_i, f_i, h_i$ of $L$. These satisfy the relations and generate $L$, so we get a surjective homomorphism $L(C) \to L$. Is it an isomorphism? The algebra $L(C)$ is a quotient of a free Lie algebra, and it could be larger than $L$. It could even have infinite dimension. The following theorem says that this does not happen, and it does not need the algebra $L$ at all. It is **Serre's theorem on generators and relations**, and we state it without proof.

::: theorem thm:dynk-serre (Serre's theorem, without proof) {lean="none: Mathlib does not prove Serre's theorem, and the book gives no proof"}
Let $\Phi$ be a root system with a base $\alpha_1, \dots, \alpha_n$ and the Cartan matrix $C$. Then $L(C)$ is a semisimple Lie algebra of finite dimension. The elements $h_1, \dots, h_n$ form a basis of a maximal toral subalgebra $H$ of $L(C)$. Let $\alpha'_j \in H^*$ be the linear function with $\alpha'_j(h_i) = c_{ji}$. Then $\alpha'_1, \dots, \alpha'_n$ is a base of the root system of $L(C)$ with respect to $H$, with the Cartan matrix $C$. So this root system is isomorphic to $\Phi$.
:::

Proofs are in [@serre1966, Chapter VI, Appendix] and in [@humphreys1972, Section 18]. The last sentence follows from @thm:dynk-cartan-determines. The main point is that $L(C)$ is neither too large nor too small.

For $C = (2)$ the relations are those of $\mathfrak{sl}_2$, and the theorem is @prop:pbw-sl2-presentation. For the other classical types we know an algebra $L$ with the root system $\Phi$, and the news is that the relations are enough to define it. For $E_6$, $E_7$, $E_8$, $F_4$ and $G_2$ the news is that there is an algebra. For $E_8$ it has $24$ generators, and nobody has to write down its $248 \times 248$ matrices.

The theorem fails for matrices that are not of finite type. For the matrix with the rows $(2, -2)$ and $(-2, 2)$ the relations make sense, but the algebra has infinite dimension.

## Isomorphic root systems give isomorphic algebras

::: theorem thm:dynk-isomorphism (The isomorphism theorem) {lean="none: Mathlib has no isomorphism theorem for semisimple Lie algebras"}
Let $L$ and $L'$ be semisimple Lie algebras over $\mathbb{C}$ with maximal toral subalgebras $H$ and $H'$ and root systems $\Phi$ and $\Phi'$. Let $\varphi$ be an isomorphism from $\Phi$ to $\Phi'$. Then there is an isomorphism $g \colon L \to L'$ of Lie algebras with $g(H) = H'$ and $g(L_\beta) = L'_{\varphi(\beta)}$ for every $\beta \in \Phi$.
:::

We prove it from Serre's theorem.

::: proof
Let $\alpha_1, \dots, \alpha_n$ be a base of $\Phi$. Then $\varphi(\alpha_1), \dots, \varphi(\alpha_n)$ is a base of $\Phi'$, and both have the same Cartan matrix $C$, because $\varphi$ keeps the pairings. We choose generators $e_i, f_i, h_i$ of $L$ and $e'_i, f'_i, h'_i$ of $L'$ as above. By @prop:dynk-serre-hold and @prop:pbw-free-universal there are surjective homomorphisms $\pi \colon L(C) \to L$ and $\pi' \colon L(C) \to L'$ that send the generators to these elements.

By the root space decomposition and @thm:rtsp-dim-one, a semisimple algebra has the dimension of a maximal toral subalgebra plus the number of its roots. For $L$ and $L'$ this is $n + |\Phi|$. By @thm:dynk-serre it is also $n + |\Phi|$ for $L(C)$. So $\pi$ and $\pi'$ are isomorphisms, and $g = \pi' \circ \pi^{-1}$ is an isomorphism from $L$ to $L'$.

We have $g(h_i) = h'_i$, and these elements span $H$ and $H'$. So $g(H) = H'$. For $x \in L_\beta$ we have $[h_i, x] = \langle\beta, \alpha_i\rangle x$. So $[h'_i, g(x)] = \langle\beta, \alpha_i\rangle g(x) = \langle\varphi(\beta), \varphi(\alpha_i)\rangle g(x)$ for all $i$. So $g(x)$ is in the root space of $\varphi(\beta)$. Both spaces have dimension $1$, so $g(L_\beta) = L'_{\varphi(\beta)}$.
:::

The proof uses only the dimension in Serre's theorem. Other proofs of the isomorphism theorem do not need the relations [@humphreys1972, Section 14]. There are also constructions of the algebra from the root system that avoid the free Lie algebra. Geck writes down matrices for $e_i$ and $f_i$ on a space with a basis of $n + |\Phi|$ elements, and all their entries are integers $\geq 0$ [@geck2017].

::: check chk:dynk-isomorphism
1. Write down the relations (S4) for $G_2$ with $\alpha_1$ short.
2. Let $\Phi$ be a root system. Show that a semisimple Lie algebra $L$ with the root system $\Phi$ has an automorphism that maps $L_\beta$ to $L_{-\beta}$ for every root $\beta$.
3. Which relation of $\mathfrak{sp}_4$ fails if we put $1 - c_{ij}$ in place of $1 - c_{ji}$ in (S4)?
:::
