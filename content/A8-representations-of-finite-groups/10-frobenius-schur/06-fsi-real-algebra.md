---
title: The real group algebra and the Schur index
---

## Real modules and their complexifications

By @thm:msk-maschke, $\mathbb{R}[G]$ is semisimple. A6 found $\mathbb{R}[S_3] \cong \mathbb{R} \times \mathbb{R} \times M_2(\mathbb{R})$ (A6, @prop:artw-cs3) and $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$ (A6, @prop:artw-rq8). The three types explain the factors.

For a real representation $W$ put $W_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} W$. A real basis of $W$ is a complex basis of $W_{\mathbb{C}}$ with the same matrices, so the characters agree. The intertwining maps $U \to W$ solve the linear equations $f\rho_U(g) = \rho_W(g)f$, which have real coefficients. The complex solutions of a real linear system are the complex combinations of the real ones. So
$$ \operatorname{Hom}_{\mathbb{C}G}(U_{\mathbb{C}}, W_{\mathbb{C}}) \cong \mathbb{C} \otimes_{\mathbb{R}} \operatorname{Hom}_{\mathbb{R}G}(U, W) , $$ {#eq:fsi-hom-complex}
and for $U = W$ this is an isomorphism of algebras.

::: theorem thm:fsi-real-wedderburn (The real group algebra) {lean="none: Mathlib has the Wedderburn-Artin theorem but not the decomposition of the real group algebra of a finite group, and the proof is left to a later pass"}
Let $\chi_1, \dots, \chi_a$ be the irreducible characters of $G$ of real type and $\psi_1, \dots, \psi_b$ those of quaternionic type, and let $\{\theta_1, \overline{\theta_1}\}, \dots, \{\theta_c, \overline{\theta_c}\}$ be the pairs of complex type. Then
$$ \mathbb{R}[G] \cong \prod_{s = 1}^{a} M_{\chi_s(1)}(\mathbb{R}) \times \prod_{t = 1}^{b} M_{\psi_t(1)/2}(\mathbb{H}) \times \prod_{u = 1}^{c} M_{\theta_u(1)}(\mathbb{C}) . $$
:::

::: proof
By A6, @thm:artw-artin-wedderburn, $\mathbb{R}[G] \cong \prod_i M_{n_i}(D_i)$, where $W_i$ runs over the simple modules, $n_i$ is the number of copies of $W_i$ in $\mathbb{R}[G]$, and $D_i$ is the opposite ring of the division algebra $E_i = \operatorname{End}_{\mathbb{R}G}(W_i)$. By A6, @thm:csa-frobenius, $E_i$ is $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{H}$, and each of these is isomorphic to its opposite ring, by conjugation for $\mathbb{H}$. For a simple $W$ with $E = \operatorname{End}(W)$, @eq:fsi-hom-complex gives $\operatorname{End}(W_{\mathbb{C}}) \cong \mathbb{C} \otimes E$. If $W_{\mathbb{C}} \cong \bigoplus_k V_k^{m_k}$ with distinct irreducible $V_k$, this has the dimension $\sum_k m_k^2$.

If $E = \mathbb{R}$, then $\sum m_k^2 = 1$, so $W_{\mathbb{C}}$ is irreducible. It has real matrices, so it has real type.

If $E = \mathbb{C}$, then $\sum m_k^2 = 2$, so $W_{\mathbb{C}} = V_1 \oplus V_2$ with $V_1 \not\cong V_2$. The map $c(z \otimes w) = \overline{z} \otimes w$ is antilinear, commutes with $G$, and fixes exactly $W$. So $c(V_1)$ is a subrepresentation with the character $\overline{\chi_{V_1}}$. If $\chi_{V_1}$ were real, then $c(V_1) = V_1$, and $W \cap V_1$ would be a real subrepresentation of $W$. It contains $v + c(v)$ and $i(v - c(v))$ for $v \in V_1$, so it is not $0$, and it is not $W$, since $W$ spans $W_{\mathbb{C}}$. This is not possible, as $W$ is simple. So $V_1$ has complex type, and $\chi_{V_2} = \overline{\chi_{V_1}}$.

If $E = \mathbb{H}$, then $\operatorname{End}(W_{\mathbb{C}}) \cong \mathbb{C} \otimes \mathbb{H} \cong M_2(\mathbb{C})$ by A6, @prop:csa-h-tensor-c. This algebra is not commutative, so $W_{\mathbb{C}} \cong V \oplus V$, and $V$ has the real character $\frac{1}{2}\chi_W$.

Each irreducible $V$ occurs in $\mathbb{C}[G] = \bigoplus_i (W_i)_{\mathbb{C}}^{n_i}$, and by @eq:fsi-hom-complex it occurs in only one $(W_i)_{\mathbb{C}}$. If $V$ has real type, then $V = U_{\mathbb{C}}$ with $U$ simple and $\operatorname{End}(U) = \mathbb{R}$. So the $V$ of the case $E = \mathbb{H}$ has quaternionic type, and the three cases match the three types. By @thm:msk-regular, $V$ occurs $\chi_V(1)$ times in $\mathbb{C}[G]$. So $n_i = \chi_V(1)$ in the first two cases and $2n_i = \chi_V(1)$ in the third.
:::

For $Q_8$ this gives $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$, as in A6, and $\mathbb{C}[Q_8] \cong \mathbb{C}^4 \times M_2(\mathbb{C})$ (@fig:fsi-real-algebra). Also $\mathbb{R}[C_3] \cong \mathbb{R} \times \mathbb{C}$, with $\mathbb{C}$ acting on the plane of @fig:fsi-rotation. For $A_4$ we get $\mathbb{R}[A_4] \cong \mathbb{R} \times \mathbb{C} \times M_3(\mathbb{R})$, and $12 = 1 + 2 + 9$.

::: figure fig:fsi-real-algebra {fig=a8-fsi-real-algebra width=0.95}
The blocks of $\mathbb{R}[Q_8] \cong \mathbb{R}^4 \times \mathbb{H}$ (top) and $\mathbb{C}[Q_8] \cong \mathbb{C}^4 \times M_2(\mathbb{C})$ (bottom). Over $\mathbb{C}$ the block $\mathbb{H}$ of $\psi$ becomes $M_2(\mathbb{C})$.
:::

## Real forms are unique

A *real form* of $V$ is a real representation $U$ with $U_{\mathbb{C}} \cong V$. Let $V$ be irreducible of real type, with two real forms $\rho, \rho' : G \to \mathrm{GL}_n(\mathbb{R})$, and extend them to algebra maps $f, f' : \mathbb{R}[G] \to M_n(\mathbb{R})$. The idempotent $e_\chi$ of @thm:chor-central-idempotents is real, and $f$ and $f'$ send it to $1$. So $f(x) = f(e_\chi x)$, and the same for $f'$. The ideal $A = e_\chi\mathbb{R}[G]$ is the factor $M_n(\mathbb{R})$ of @thm:fsi-real-wedderburn for $\chi$, since $e_\chi$ and the identity of that factor act in the same way on each irreducible representation. By the Skolem-Noether theorem (A6, @thm:csa-skolem-noether) for $f$ and $f'$ on $A$, there is $u \in \mathrm{GL}_n(\mathbb{R})$ with $f'(x) = uf(x)u^{-1}$ on $A$. With $x = e_\chi g$ this gives $\rho'(g) = u\rho(g)u^{-1}$.

## The Schur index

Over a subfield $F$ of $\mathbb{C}$, a representation can fail to be written by matrices over $F$, even when $F$ contains the values of its character. Schur measured this failure with an integer [@schur1906].

::: definition def:fsi-schur-index (Schur index)
Let $\chi$ be an irreducible character of $G$, and let $F \subseteq \mathbb{C}$ be a field that contains all the values of $\chi$. The **Schur index** $m_F(\chi)$ is the least $m \ge 1$ such that $m\chi$ is the character of a representation over $F$.
:::

::: lean def:fsi-schur-index
:::

Such an $m$ exists, and $m_F(\chi) \le \chi(1)$. Indeed $\chi(g^{-1}) = \overline{\chi(g)} \in F$, so $e_\chi \in F[G]$. The left ideal $F[G]e_\chi$ is a representation over $F$. Over $\mathbb{C}$ it becomes $\mathbb{C}[G]e_\chi$, which holds $\chi(1)$ copies of $V$ by @thm:chor-central-idempotents and @thm:msk-regular. Schur proved that $m_F(\chi)$ divides $\chi(1)$ [@schur1906].

For a real valued $\chi$, $m_{\mathbb{R}}(\chi)$ is $1$ for real type and $2$ for quaternionic type, where $W_{\mathbb{C}} \cong V \oplus V$. For $F \subseteq \mathbb{R}$, $m_F(\chi) \ge m_{\mathbb{R}}(\chi)$.

Take $\psi$ of $Q_8$ and $F = \mathbb{Q}$. Since $\nu(\psi) = -1$, we have $m_{\mathbb{Q}}(\psi) \ge 2$. The rational quaternions $a + bi + cj + dk$ with $a, b, c, d \in \mathbb{Q}$ form a representation of $Q_8$ over $\mathbb{Q}$ of dimension $4$, with $Q_8$ acting by left multiplication. Left multiplication by $-1$ has trace $-4$, and by $\pm i$, $\pm j$, $\pm k$ it has trace $0$. So its character is $2\psi$, and $m_{\mathbb{Q}}(\psi) = 2$. Over $\mathbb{Q}(i)$ the matrices $\sigma$ of @sec:fsi-opening give $m_{\mathbb{Q}(i)}(\psi) = 1$.

## Finite fields

Let $k$ be a finite field whose characteristic does not divide $|G|$. By @thm:msk-maschke and A6, @thm:artw-artin-wedderburn, $k[G] \cong \prod_i M_{n_i}(D_i)$ with finite division rings $D_i$. By Wedderburn's little theorem (A6, @thm:csa-little-wedderburn), every $D_i$ is a field. So nothing like $\mathbb{H}$ appears, and in this sense every Schur index over a finite field is $1$. For example, take $Q_8$ inside $\mathrm{SL}_2(\mathbb{F}_3)$, as in the front matter. Its matrices $1$, $i$, $j$, $k$ span $M_2(\mathbb{F}_3)$, and $\mathbb{F}_3[Q_8] \cong \mathbb{F}_3^4 \times M_2(\mathbb{F}_3)$.

::: check chk:fsi-real-algebra
1. Write $\mathbb{R}[C_4]$ as a product of fields.
2. Check that the dimensions add up to $|G|$ in @thm:fsi-real-wedderburn.
3. Find $m_{\mathbb{R}}(\chi)$ for each irreducible character $\chi$ of $Q_8$.
:::
