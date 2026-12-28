---
title: The theorem
---

We now have five types: affine, almost simple, diagonal, product and twisted wreath. Each was defined for a primitive group, by its socle and its action. In this section we prove that every finite primitive group has exactly one of them.

## Coordinates from a stabilizer that is a product

One step is still missing. If $N_x$ is a product of subgroups of parts of $N$, we want to find coordinates on $X$. The board of Section 10.1 shows how. There $N_x = A_4 \times A_4$, and the first coordinate of a cell is a coset of $A_4$ in the first factor $A_5$. The group that acts on this coordinate is larger than $A_5$. It consists of everything that $G$ does to the first factor.

::: lemma lem:onan-coordinates (Coordinates) {lean="none: not in Mathlib"}
Let $G \le \operatorname{Sym}(X)$ be primitive with nonabelian socle $N$, and let $x \in X$. Suppose that $N = M_1 \times \dots \times M_l$ with $l \ge 2$, that conjugation by $G$ permutes $M_1, \dots, M_l$ transitively, and that
$$
N_x = S_1 \times \dots \times S_l , \qquad S_i \le M_i , \qquad 1 \ne S_1 \ne M_1 .
$$ {#eq:onan-stabilizer-product}
Let $H$ and $Q$ be the images of $N_G(M_1)$ and $N_{G_x}(M_1)$ in $\operatorname{Aut}(M_1)$ under conjugation, and let $Y = H/Q$. Then $H$ acts faithfully and primitively on $Y$. Its socle is $\operatorname{Inn}(M_1) \cong M_1$, and the stabilizer of the point $Q$ in this socle is the image of $S_1$. The group $G$ is permutation isomorphic to a group $G'$ with $\operatorname{Soc}(H)^l \le G' \le H \wr S_l$ in product action on $Y^l$, and $\operatorname{Soc}(G') = \operatorname{Soc}(H)^l$.
:::

The proof has two parts. The first one studies $H$, with @lem:onan-maximal-invariant for $G$ and again for $H$. The second one writes down the embedding. For this we choose elements of $G_x$ that carry $M_1$ to the other $M_i$.

::: proof
Since $N$ is transitive, $G = NG_x$, and $N$ normalizes each $M_i$. So $G_x$ permutes $M_1, \dots, M_l$ transitively. Choose $g_i \in G_x$ with $g_iM_1g_i^{-1} = M_i$ and $g_1 = 1$. As $S_i = N_x \cap M_i$, also $g_iS_1g_i^{-1} = S_i$.

Let $\pi \colon N_G(M_1) \to H$ be the action on $M_1$. The center of $M_1$ is $1$, so $\pi$ is injective on $M_1$, and we identify $M_1$ with $\pi(M_1) = \operatorname{Inn}(M_1)$. The groups $M_2, \dots, M_l$ lie in $\ker \pi$, so $\pi(N) = M_1$. From $N_G(M_1) = N \cdot N_{G_x}(M_1)$ we get $H = M_1Q$.

*Step 1: spreading out.* Let $R \le M_1$ be $Q$-invariant, and let $J = \prod_i g_iRg_i^{-1}$. We claim that $J$ is $G_x$-invariant. Let $g \in G_x$ and $gM_ig^{-1} = M_j$. Then $g_j^{-1}gg_i$ lies in $N_{G_x}(M_1)$, so it normalizes $R$. Hence $g$ maps $g_iRg_i^{-1}$ to $g_jRg_j^{-1}$.

*Step 2: $S_1$ is maximal among the $Q$-invariant subgroups of $M_1$ other than $M_1$.* It is $Q$-invariant, since $G_x$ normalizes $N_x$. Let $S_1 \le R \le M_1$ with a $Q$-invariant $R$. The group $J$ of Step 1 contains $N_x$. By @lem:onan-maximal-invariant $J = N_x$ or $J = N$, so $R = S_1$ or $R = M_1$.

*Step 3: a normal subgroup $R$ of $H$ with $R \le S_1$ is $1$.* The group $J$ of Step 1 is $G_x$-invariant. It is normal in $N$, because $R$ is normal in $M_1$. So $J$ is normal in $G = NG_x$. It lies in $N_x$, so it fixes $x$, and then it fixes every point. Hence $J = 1$.

*Step 4: $Q \cap M_1 = S_1$.* The group $Q \cap M_1$ is $Q$-invariant and contains $S_1$. If it is not $S_1$, then it is $M_1$ by Step 2. Then $M_1 \le Q$ normalizes $S_1$, and $S_1$ is normal in $M_1Q = H$. By Step 3 this gives $S_1 = 1$, against the hypothesis.

*Step 5: $H$ is primitive and faithful on $Y$.* As $H = M_1Q$, the normal subgroup $M_1$ is transitive on $Y$. The stabilizer of the point $Q$ in $M_1$ is $S_1$ by Step 4. By Step 2 and @lem:onan-maximal-invariant $H$ is primitive. Let $R$ be the kernel of the action. Then $R \cap M_1$ is normal in $H$ and lies in $S_1$, so it is $1$ by Step 3. Hence $R$ commutes with $M_1$ (@lem:sdp-commute). An automorphism $\alpha$ of $M_1$ that commutes with all $c_t$ satisfies $c_{\alpha(t)} = c_t$ by @eq:gfit-inner-conjugate, so $\alpha = 1$. So $C_H(M_1) = 1$ and $R = 1$.

*Step 6: $\operatorname{Soc}(H) = M_1$.* A minimal normal subgroup of $H$ that is not inside $M_1$ would commute with $M_1$, and $C_H(M_1) = 1$. So $\operatorname{Soc}(H) \le M_1$. As a normal subgroup of $M_1$ it is a product of some simple factors of $M_1$. The product of the other factors is normal in $H$ too. If it were not $1$, it would contain a minimal normal subgroup of $H$ outside the socle. So $\operatorname{Soc}(H) = M_1$.

*Step 7: the embedding.* For $g \in G$ let $\sigma \in S_l$ be the permutation with $gM_ig^{-1} = M_{\sigma(i)}$. The element
$$
u_i(g) = g_i^{-1} \, g \, g_{\sigma^{-1}(i)}
$$ {#eq:onan-embedding-entry}
maps $M_1$ to $M_{\sigma^{-1}(i)}$, then to $M_i$, and then back to $M_1$. So it lies in $N_G(M_1)$. Define
$$
\Phi(g) = \big(\pi(u_1(g)), \dots, \pi(u_l(g))\big) \, \sigma \ \in \ H \wr S_l .
$$ {#eq:onan-embedding-map}
Let $h \in G$ have the permutation $\rho$. The entry of $\Phi(g)\Phi(h)$ in place $i$ is $\pi(u_i(g)) \, \pi(u_{\sigma^{-1}(i)}(h))$. The product of the two arguments is
$$
g_i^{-1} \, g \, g_{\sigma^{-1}(i)} \cdot g_{\sigma^{-1}(i)}^{-1} \, h \, g_{\rho^{-1}\sigma^{-1}(i)} = g_i^{-1} \, gh \, g_{(\sigma\rho)^{-1}(i)} = u_i(gh) .
$$
So $\Phi$ is a homomorphism. If $\Phi(g) = 1$, then $\sigma = 1$ and each $g_i^{-1}gg_i$ centralizes $M_1$. So $g$ centralizes all $M_i$, and $g \in C_G(N) = 1$ by @prop:onan-embedding. Hence $\Phi$ is injective. For $n = m_1 \cdots m_l$ with $m_i \in M_i$ the entry in place $i$ is $g_i^{-1}m_ig_i \in M_1$. So $\Phi(N) = M_1^l = \operatorname{Soc}(H)^l$.

*Step 8: the action.* Let $G' = \Phi(G)$ and $y = (Q, \dots, Q) \in Y^l$. For $g \in G_x$ all $u_i(g)$ lie in $N_{G_x}(M_1)$, so $\Phi(g)$ fixes $y$. The group $\Phi(N) = M_1^l$ is transitive on $Y^l$, and $|Y| \ge 2$. So the stabilizer of $y$ in $G'$ is not $G'$, and it contains $\Phi(G_x)$. As $G_x$ is maximal in $G$, the stabilizer is $\Phi(G_x)$. By @prop:prim-cosets the action of $G$ on $X$ and the action of $G'$ on $Y^l$ are both the action on the cosets of $G_x$. So they are equivalent, and the socle of $G'$ is $\Phi(N)$.
:::

Step 4 uses $S_1 \ne 1$. For a regular $N$ the construction still gives a group $H$, but $Q \cap M_1$ can be all of $M_1$. This happens in @ex:onan-twisted-a6, where $H = Q$ and $Y$ is a single point.

## Statement and proof

::: theorem thm:onan-scott (O'Nan-Scott) {lean="none: not in Mathlib"}
Let $X$ be a finite set, $G \le \operatorname{Sym}(X)$ a primitive group, $N = \operatorname{Soc}(G)$ and $x \in X$. Then $G$ is of exactly one of the five types in the table.

| Type | Socle $N$ | Stabilizer $N_x$ | Degree $\lvert X \rvert$ |
| --- | --- | --- | --- |
| 1. Affine | $(\mathbb{Z}/p)^d$ | $1$ | $p^d$ |
| 2. Almost simple | $T$ | $T_x \ne T$ | $\lvert T : T_x \rvert$ |
| 3. Diagonal | $T^k$, $k \ge 2$ | full diagonal subgroup, $\cong T$ | $\lvert T \rvert^{k-1}$ |
| 4. Product | $T^k$, $k = lm$, $l \ge 2$ | $S^l$, where $1 \ne S < T^m$ | $\lvert T^m : S \rvert^l$ |
| 5. Twisted wreath | $T^k$, $k \ge 2$ | $1$ | $\lvert T \rvert^k$ |

Here $T$ is a nonabelian simple group. In type 4 the group $S$ is the stabilizer of a point in the socle $T^m$ of a primitive group $H$. This group $H$ is of almost simple type if $m = 1$, and of diagonal type if $m \ge 2$.

Assume Schreier's conjecture. Then also $T_x \ne 1$ in type 2, and $k \ge 6$ in type 5.
:::

This is the **O'Nan-Scott theorem**. The proof follows the three shapes of $N_x$ from Section 10.2. If $N_x = 1$, the type is twisted wreath. If $N_x \ne 1$ and it does not map onto the factors, it is a product, and we use @lem:onan-coordinates. If it does, Scott's lemma gives blocks. One block leads to the diagonal type, and several blocks lead to the lemma again. @fig:onan-types shows the order of the questions.

::: proof
If $N$ is abelian, then $G$ is of affine type by definition, and $N$ is regular. From now on let $N = T_1 \times \dots \times T_k$ with $T_i \cong T$ nonabelian simple. If $k = 1$, then $G$ is of almost simple type by definition. Let $k \ge 2$. Let $R_i$ be the image of the projection of $N_x$ to $T_i$.

*Case A: $N_x = 1$.* Then $G$ is of twisted wreath type by definition.

*Case B: $N_x \ne 1$ and $R_i \ne T_i$ for some $i$.* If $G$ had two minimal normal subgroups, then all $R_i$ would be equal to $T_i$ by @prop:onan-two-minimal. So $N$ is a minimal normal subgroup, and $G$ permutes the factors transitively. By Section 10.2 we have $N_x = R_1 \times \dots \times R_k$ with $1 \ne R_i \ne T_i$ for all $i$. We apply @lem:onan-coordinates with $l = k$, $M_i = T_i$ and $S_i = R_i$. The group $H$ has the socle $T_1$, so it is of almost simple type. The stabilizer $R_1$ in the socle is not $1$, so the socle is not regular. Hence $G$ is of product type with $m = 1$.

*Case C: $R_i = T_i$ for all $i$.* Then $N_x$ is a subdirect product. By @lem:onan-scott there is one partition of the factors into blocks $\Delta_1, \dots, \Delta_r$ such that $N_x = D_1 \times \dots \times D_r$ with full diagonal subgroups $D_j$. The partition is unique, so $G_x$ permutes the blocks. This action is transitive: if $N$ is a minimal normal subgroup, then $G_x$ is transitive even on the factors, and otherwise @prop:onan-two-minimal says it. So all blocks have the same size $m$, and $k = rm$. We have $m \ge 2$, because $N_x \ne N$.

*Case C1: $r = 1$.* Then $N_x$ consists of the elements $(\alpha_1(t), \dots, \alpha_k(t))$ with isomorphisms $\alpha_i \colon T \to T_i$. We use the $\alpha_i$ to identify $N$ with $T^k$, and $N_x$ becomes the standard diagonal $D$. As $N$ is transitive, we can identify $X$ with $T^k/D$. The group $G$ normalizes $N$, so $G \le W(T, k)$ by @prop:onan-normalizer. Hence $G$ is of diagonal type.

*Case C2: $r \ge 2$.* Let $M_j$ be the product of the $T_i$ with $i \in \Delta_j$. We apply @lem:onan-coordinates with $l = r$ and $S_j = D_j$. Here $D_1 \ne 1$, and $D_1 \ne M_1$ since $m \ge 2$. The lemma gives a primitive group $H$ with the socle $M_1 \cong T^m$, and the stabilizer in the socle is the full diagonal subgroup $D_1$. By Case C1 the group $H$ is of diagonal type. So $G$ is of product type.

*At most one type.* Type 1 is the only one with an abelian socle, and type 2 is the only one with $N$ nonabelian and $k = 1$. For the others we look at $N_x$. In type 5 it is $1$. In type 3 it is isomorphic to $T$. In type 4 it is the stabilizer of a point in $\operatorname{Soc}(H)^l$, and this is $S^l$ for the stabilizer $S$ in $\operatorname{Soc}(H)$. Here $S \ne 1$, because $\operatorname{Soc}(H)$ is not regular. So $N_x$ is a direct product of $l \ge 2$ nontrivial groups, and it is not simple.

The degrees are $|N : N_x|$. The last sentence of the theorem is @prop:onan-inner.
:::

::: figure fig:onan-types {fig=a15-onan-types width=0.95}
The questions of the proof as a decision tree. Each question is about the socle $N \cong T^k$ and the stabilizer $N_x$. The left branch is always the answer yes. The five leaves are the five types.
:::

Where does the classification of finite simple groups enter? It enters only through Schreier's conjecture, in the last sentence of the statement. The list of the five types does not need it.

A group with two minimal normal subgroups $M$ and $C$ has $N_x$ with blocks of size 2 (@prop:onan-two-minimal). If $M$ is simple, there is one block, and $G$ is of diagonal type with $k = 2$ and top group $1$. Otherwise there are several blocks, and $G$ is of product type. In that case $H$ is of diagonal type with the socle $T^2$.

## Which types occur in which degrees

At which degrees does each type occur? Up to degree 1000 the theorem and a short calculation answer this, see @fig:onan-degrees.

- *Affine*: for each prime power $n = p^d$ there is the group $\mathrm{AGL}_d(p)$. There are 193 prime powers up to 1000.
- *Almost simple*: for each $n \ge 5$ there is $S_n$. For $n \le 4$ there is no such group, because $S_4$ is solvable.
- *Diagonal*: the degree is $|T|^{k-1}$, and $|T|^2 \ge 3600$. So $k = 2$, and the degree is the order of a nonabelian simple group. Up to 1000 these orders are 60, 168, 360, 504 and 660. Section 4.7 states this classical result, and we do not prove it in this book [@burnside1895].
- *Product*: the degree is $|Y|^l$ with $l \ge 2$. If $H$ is of diagonal type, then $|Y| \ge 60$ and $|Y|^2 \ge 3600$. So $H$ is almost simple and $|Y| \ge 5$. Conversely, $S_m \wr S_l$ has the degree $m^l$ for each $m \ge 5$. This gives 32 numbers: the powers $m^l$ with $m \ge 5$ and $l \ge 2$.
- *Twisted wreath*: the degree is $|T|^k \ge 60^2$. There is none up to 1000, and this needs no conjecture.

::: figure fig:onan-degrees {fig=a15-onan-degrees width=0.95}
The degrees up to 1000 at which each type has a primitive group. Each mark is one degree. For the almost simple type the marks fill the whole line from 5 on. The line of the twisted wreath type is empty.
:::

If $n$ is neither a prime, nor a power $m^l$ with $l \ge 2$, nor the order of a simple group, then only the almost simple type is possible. So the hard part of a list of primitive groups is the list of maximal subgroups of almost simple groups.

::: check chk:onan-theorem
1. Which types are possible for a primitive group of degree 60? Of degree 49?
2. A primitive group of degree $3600$ has the socle $A_5^4$. Find its type and the numbers $k$, $l$ and $m$.
3. Which types can a solvable primitive group have?
:::
