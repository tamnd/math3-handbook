---
title: Norm groups
---

The reciprocity map turns questions about the subgroups $N_{L/K}C_L$ of $C_K$ into questions about Galois groups. This section gives two answers. First, the norm group of a normal layer sees only the largest abelian part of the layer. Second, on finite abelian layers the map $L \mapsto N_{L/K}C_L$ is a lattice map that turns inclusions around. Both answers use only @thm:clfm-reciprocity and part 1 of @thm:clfm-functorial. We use no existence theorem.

## Norm groups and abelian layers

Let $(G, C)$ be a class formation, and let $K$ be a field. For a normal layer $L/K$ we call $N_{L/K}C_L$ the *norm group* of $L/K$. It is a subgroup of $C_K$. By @thm:clfm-reciprocity its index is $|\operatorname{Gal}(L/K)^{\mathrm{ab}}|$, which is finite.

For fields $K \subseteq K' \subseteq L$ the norm of Section 2.6 satisfies
$$ N_{L/K} = N_{K'/K} \circ N_{L/K'} \quad \text{on } C_L . $$ {#eq:clfm-norm-tower}
To see this, let $t$ run over representatives of $G_K/G_{K'}$, and let $s$ run over representatives of $G_{K'}/G_L$. Then the products $ts$ run over representatives of $G_K/G_L$, each coset once. So $N_{K'/K}(N_{L/K'}a) = \sum_t \sum_s tsa = N_{L/K}a$. In particular $N_{L/K}C_L \subseteq N_{K'/K}C_{K'}$, since $N_{L/K'}$ maps $C_L$ into $C_{K'}$.

A normal layer $L/K$ is *abelian* when $\operatorname{Gal}(L/K)$ is abelian. Let $L/K$ be a normal layer, and let $\Gamma = \operatorname{Gal}(L/K)$. Its commutator subgroup $[\Gamma, \Gamma]$ is normal in $\Gamma$. By Section 2.4 it equals $\operatorname{Gal}(L/E)$ for one field $E$ with $K \subseteq E \subseteq L$. Then $G_E$ is the inverse image of $[\Gamma, \Gamma]$ in $G_K$, so $G_E$ is normal in $G_K$, and
$$ \operatorname{Gal}(E/K) = \Gamma/[\Gamma, \Gamma] = \Gamma^{\mathrm{ab}} . $$
So $E/K$ is an abelian layer. Let $E'$ be a field with $K \subseteq E' \subseteq L$. Then $E'/K$ is an abelian layer exactly when $\operatorname{Gal}(L/E')$ is normal in $\Gamma$ with an abelian quotient, that is, exactly when $\operatorname{Gal}(L/E') \supseteq [\Gamma, \Gamma]$. This holds exactly when $E' \subseteq E$. We call $E$ the *largest abelian subextension* of $L/K$.

The next theorem is the **norm limitation theorem**. It says that a norm group cannot see more than the largest abelian subextension.

::: theorem thm:clfm-norm-limitation (Norm limitation) {lean="none: Mathlib has no class formation"}
Let $L/K$ be a normal layer of a class formation, and let $E$ be the largest abelian subextension of $L/K$. Then
$$ N_{L/K}C_L = N_{E/K}C_E . $$
:::

::: proof
By @eq:clfm-norm-tower with $K' = E$, $N_{L/K}C_L \subseteq N_{E/K}C_E$. By @thm:clfm-reciprocity for the layer $L/K$,
$$ [C_K : N_{L/K}C_L] = |\operatorname{Gal}(L/K)^{\mathrm{ab}}| = |\Gamma^{\mathrm{ab}}| . $$
By @thm:clfm-reciprocity for the layer $E/K$, and since $\operatorname{Gal}(E/K) = \Gamma^{\mathrm{ab}}$ is abelian,
$$ [C_K : N_{E/K}C_E] = |\operatorname{Gal}(E/K)| = |\Gamma^{\mathrm{ab}}| . $$
So the smaller group $N_{L/K}C_L$ has the same finite index in $C_K$ as the larger group $N_{E/K}C_E$. Hence the two groups are equal.
:::

Part 1 of @thm:clfm-functorial gives a second view of the same fact. The projection $\pi\colon \Gamma^{\mathrm{ab}} \to \operatorname{Gal}(E/K)$ is an isomorphism, and $\operatorname{rec}_{E/K}(a) = \pi\big(\operatorname{rec}_{L/K}(a)\big)$. So the two reciprocity maps have the same kernel, and these kernels are the two norm groups.

::: pitfall pit:clfm-norm-limitation
The theorem does not say that $L/K$ is determined by its norm group. A normal layer that is not abelian has the same norm group as its largest abelian subextension, which is a different field. So the map from layers to norm groups is injective only on abelian layers. This is why @prop:clfm-lattice is a statement about abelian layers.
:::

## The lattice of norm groups

Let $L_1$ and $L_2$ be fields that contain $K$. Their *composite* $L_1L_2$ is the field with $G_{L_1L_2} = G_{L_1} \cap G_{L_2}$. This is an open subgroup, so $L_1L_2$ is a field, and it is the smallest field that contains $L_1$ and $L_2$. If $G_{L_1}$ is normal in $G_K$, then $G_{L_1}G_{L_2}$ is an open subgroup of $G_K$. The field $L_1 \cap L_2$ with $G_{L_1 \cap L_2} = G_{L_1}G_{L_2}$ is the largest field that is contained in $L_1$ and in $L_2$.

Let $L_1/K$ and $L_2/K$ be abelian layers. Then $G_{L_1} \cap G_{L_2}$ and $G_{L_1}G_{L_2}$ are normal in $G_K$. The map $G_K/(G_{L_1} \cap G_{L_2}) \to \operatorname{Gal}(L_1/K) \times \operatorname{Gal}(L_2/K)$ is injective, so $L_1L_2/K$ is abelian. The group $\operatorname{Gal}(L_1 \cap L_2/K)$ is a quotient of $\operatorname{Gal}(L_1/K)$, so $(L_1 \cap L_2)/K$ is abelian.

We write $C$ additively, as in Section 2.6. So the product of two subgroups of $C_K$ is their sum.

::: proposition prop:clfm-lattice (The lattice of norm groups) {lean="none: Mathlib has no class formation"}
Let $K$ be a field of a class formation. For a finite abelian layer $L/K$ write $\mathcal{N}(L) = N_{L/K}C_L$. Let $L_1/K$ and $L_2/K$ be finite abelian layers.

1. $L_1 \subseteq L_2$ exactly when $\mathcal{N}(L_2) \subseteq \mathcal{N}(L_1)$. In particular $\mathcal{N}(L_1) = \mathcal{N}(L_2)$ only if $L_1 = L_2$.
2. $\mathcal{N}(L_1L_2) = \mathcal{N}(L_1) \cap \mathcal{N}(L_2)$.
3. $\mathcal{N}(L_1 \cap L_2) = \mathcal{N}(L_1) + \mathcal{N}(L_2)$.
4. Let $D$ be a subgroup of $C_K$ with $D \supseteq \mathcal{N}(L)$ for a finite abelian layer $L/K$. Then $D = \mathcal{N}(E)$ for exactly one abelian layer $E/K$, and $E \subseteq L$.
5. A subgroup $D$ of $C_K$ is the norm group $N_{L/K}C_L$ of some normal layer $L/K$ exactly when $D$ contains the norm group of some normal layer. The map $E \mapsto \mathcal{N}(E)$ is a bijection from the finite abelian layers over $K$ onto these subgroups.
:::

::: proof
*A lemma.* Let $M/K$ be a finite abelian layer, let $\Gamma = \operatorname{Gal}(M/K)$, and let $r = \operatorname{rec}_{M/K}\colon C_K \to \Gamma$. By @thm:clfm-reciprocity, $r$ is a surjective homomorphism with the kernel $\mathcal{N}(M)$. Let $E$ be a field with $K \subseteq E \subseteq M$. Since $\Gamma$ is abelian, $E/K$ is an abelian layer. We claim that
$$ \mathcal{N}(E) = r^{-1}\big(\operatorname{Gal}(M/E)\big) . $$ {#eq:clfm-norm-preimage}
The projection $\pi\colon \Gamma \to \operatorname{Gal}(E/K)$ has the kernel $\operatorname{Gal}(M/E)$. By part 1 of @thm:clfm-functorial, $\operatorname{rec}_{E/K}(a) = \pi(r(a))$ for $a \in C_K$. By @thm:clfm-reciprocity for $E/K$, $a \in \mathcal{N}(E)$ exactly when $\operatorname{rec}_{E/K}(a) = 1$. This holds exactly when $r(a) \in \operatorname{Gal}(M/E)$.

Two facts turn @eq:clfm-norm-preimage into the proposition. By Section 2.4, $E \mapsto \operatorname{Gal}(M/E)$ is a bijection from the fields between $K$ and $M$ onto the subgroups of $\Gamma$, and $E_1 \subseteq E_2$ exactly when $\operatorname{Gal}(M/E_2) \subseteq \operatorname{Gal}(M/E_1)$. Since $r$ is surjective, $H \mapsto r^{-1}(H)$ is a bijection from the subgroups of $\Gamma$ onto the subgroups of $C_K$ that contain $\ker r$. Its inverse is $D \mapsto r(D)$. It keeps inclusions in both directions, and it maps intersections to intersections. It also maps products to sums. Indeed, $r^{-1}(H_1) + r^{-1}(H_2) \subseteq r^{-1}(H_1H_2)$. Conversely, let $r(a) = h_1h_2$ with $h_i \in H_i$. Choose $a_1$ with $r(a_1) = h_1$. Then $r(a - a_1) = h_2$, so $a = a_1 + (a - a_1)$ lies in $r^{-1}(H_1) + r^{-1}(H_2)$.

In parts 1 to 3 we take $M = L_1L_2$. It is a finite abelian layer over $K$, and it contains $L_1$, $L_2$ and $L_1 \cap L_2$. We write $H_i = \operatorname{Gal}(M/L_i)$.

*Part 1.* By @eq:clfm-norm-preimage, $\mathcal{N}(L_2) \subseteq \mathcal{N}(L_1)$ exactly when $r^{-1}(H_2) \subseteq r^{-1}(H_1)$. This holds exactly when $H_2 \subseteq H_1$, that is, exactly when $L_1 \subseteq L_2$. If the two norm groups are equal, each field contains the other, so $L_1 = L_2$.

*Part 2.* The group $\operatorname{Gal}(M/L_1L_2)$ is trivial, and $H_1 \cap H_2 = (G_{L_1} \cap G_{L_2})/G_M$ is trivial too. So $\mathcal{N}(L_1L_2) = \ker r = r^{-1}(H_1 \cap H_2) = r^{-1}(H_1) \cap r^{-1}(H_2) = \mathcal{N}(L_1) \cap \mathcal{N}(L_2)$.

*Part 3.* We have $\operatorname{Gal}(M/L_1 \cap L_2) = G_{L_1}G_{L_2}/G_M = H_1H_2$. So $\mathcal{N}(L_1 \cap L_2) = r^{-1}(H_1H_2) = r^{-1}(H_1) + r^{-1}(H_2) = \mathcal{N}(L_1) + \mathcal{N}(L_2)$.

*Part 4.* Take $M = L$. Since $D \supseteq \mathcal{N}(L) = \ker r$, we have $D = r^{-1}(r(D))$. By Section 2.4 there is a field $E$ with $K \subseteq E \subseteq L$ and $\operatorname{Gal}(L/E) = r(D)$. By @eq:clfm-norm-preimage, $\mathcal{N}(E) = r^{-1}(r(D)) = D$. If also $\mathcal{N}(E') = D$ for an abelian layer $E'/K$, then $E' = E$ by part 1.

*Part 5.* If $D = N_{L/K}C_L$, then $D$ contains the norm group of the normal layer $L/K$. Conversely, let $D \supseteq N_{L/K}C_L$ for a normal layer $L/K$. Let $E_0$ be the largest abelian subextension of $L/K$. By @thm:clfm-norm-limitation, $D \supseteq \mathcal{N}(E_0)$. By part 4, $D = \mathcal{N}(E)$ for an abelian layer $E/K$, so $D$ is a norm group. The map $E \mapsto \mathcal{N}(E)$ is therefore onto the set of these subgroups, and it is injective by part 1.
:::

Part 5 says exactly which subgroups of $C_K$ are norm groups: those that contain some norm group. It does not say which subgroups of finite index contain a norm group. The axioms of @def:clfm-formation do not decide this. For $G = \mathbb{Z}_p$ and $C = \mathbb{Z}$ with the trivial action, the proof of @ex:clfm-zhat with $\mathbb{Z}_p$ in place of $\widehat{\mathbb{Z}}$ shows that we have a class formation. There the fields over $K_1$ are the $K_{p^k}$, every layer is normal, and the norm $N_{K_{p^k}/K_1}$ is multiplication by $p^k$. So the norm groups in $C_{K_1} = \mathbb{Z}$ are the groups $p^k\mathbb{Z}$, and for a prime $\ell \neq p$ the subgroup $\ell\mathbb{Z}$ of finite index is not a norm group. For local and global fields, $C_K$ has a topology, and the existence theorem says that each open subgroup of finite index is a norm group. It is proved in the chapters on Lubin-Tate theory and on the existence theorem, with more input than the axioms.

::: example ex:clfm-zhat-lattice (The norm groups of the finite fields)
Take the class formation $(\widehat{\mathbb{Z}}, \mathbb{Z})$ of @ex:clfm-zhat and $K = K_1$. Every layer $K_n/K_1$ is abelian, and $\mathcal{N}(K_n) = n\mathbb{Z}$, since the norm is multiplication by $n$. Part 1 of @prop:clfm-lattice says that $K_m \subseteq K_n$ exactly when $n\mathbb{Z} \subseteq m\mathbb{Z}$, that is, exactly when $m \mid n$. This agrees with @ex:clfm-zhat.

Take $L_1 = K_4$ and $L_2 = K_6$. Then $G_{K_4} \cap G_{K_6} = 4\widehat{\mathbb{Z}} \cap 6\widehat{\mathbb{Z}} = 12\widehat{\mathbb{Z}}$ and $4\widehat{\mathbb{Z}} + 6\widehat{\mathbb{Z}} = 2\widehat{\mathbb{Z}}$. So $K_4K_6 = K_{12}$ and $K_4 \cap K_6 = K_2$. Parts 2 and 3 give
$$ \mathcal{N}(K_{12}) = 12\mathbb{Z} = 4\mathbb{Z} \cap 6\mathbb{Z} , \qquad \mathcal{N}(K_2) = 2\mathbb{Z} = 4\mathbb{Z} + 6\mathbb{Z} . $$
For part 4, let $D = 2\mathbb{Z} \supseteq 12\mathbb{Z} = \mathcal{N}(K_{12})$. By @ex:clfm-zhat-rec, $\operatorname{rec}_{K_{12}/K_1}(a) = aF_{K_1} = a + 12\widehat{\mathbb{Z}}$. So $\operatorname{rec}_{K_{12}/K_1}(D) = 2\widehat{\mathbb{Z}}/12\widehat{\mathbb{Z}} = \operatorname{Gal}(K_{12}/K_2)$, and the field of part 4 is $E = K_2$. Indeed $\mathcal{N}(K_2) = 2\mathbb{Z} = D$.
:::

::: check chk:clfm-norm-groups
1. In @thm:clfm-norm-limitation, where does the proof use that $\operatorname{Gal}(E/K)$ is abelian?
2. Let $L/K$ be a normal layer with $\operatorname{Gal}(L/K) \cong S_3$. What is the index of $N_{L/K}C_L$ in $C_K$?
3. In @ex:clfm-zhat-lattice, which field $E$ has $\mathcal{N}(E) = 3\mathbb{Z}$, and does it lie in $K_{12}$?

*Answers.* 1. In the index: $|\operatorname{Gal}(E/K)^{\mathrm{ab}}| = |\operatorname{Gal}(E/K)|$. 2. The index is $|S_3^{\mathrm{ab}}| = 2$, since $[S_3, S_3]$ is the alternating group of order $3$. 3. $E = K_3$, and $K_3 \subseteq K_{12}$ since $3 \mid 12$.
:::
