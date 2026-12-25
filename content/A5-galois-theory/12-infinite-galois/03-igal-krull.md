---
title: Infinite Galois groups and the Krull topology
---

For $\overline{\mathbb{F}}_p$ the automorphisms were read off from the finite subfields. This section does the same for any algebraic extension that is normal and separable. It also gives the Galois group the topology that the fundamental theorem needs.

## Galois groups as inverse limits

An algebraic extension $L/K$, finite or not, is called Galois when it is normal (@def:sepn-normal) and separable. This is @def:ftgt-galois-extension without the condition that $L/K$ is finite. We write $\operatorname{Gal}(L/K)$ for $\operatorname{Aut}(L/K)$. The extensions $\overline{\mathbb{F}}_p/\mathbb{F}_p$, $\mathbb{Q}(\zeta_{p^k} : k \geq 1)/\mathbb{Q}$ and $\overline{\mathbb{Q}}/\mathbb{Q}$ (@ex:fext-algebraic-numbers) are Galois, where $\zeta_{p^k} = e^{2\pi i/p^k}$.

::: proposition prop:igal-finite-pieces (Finite Galois pieces)
Let $L/K$ be Galois, and let $\mathcal{E}$ be the set of intermediate fields $E$ with $E/K$ finite Galois.

1. Each $\alpha \in L$ lies in some $E \in \mathcal{E}$.
2. If $E, E' \in \mathcal{E}$, then the compositum $EE'$ is in $\mathcal{E}$.
3. Each $\sigma \in \operatorname{Gal}(L/K)$ maps each $E \in \mathcal{E}$ onto itself.
:::

::: proof
1. The minimal polynomial $m_\alpha$ is separable and splits over $L$, since $L/K$ is separable and normal. Let $E$ be the field generated over $K$ by its roots. It is a splitting field of a separable polynomial, so $E \in \mathcal{E}$ by @thm:ftgt-galois-equiv.

2. This is part 2 of @prop:ftgt-compositum.

3. Write $E$ as a splitting field of $f \in K[x]$. Then $\sigma$ permutes the roots of $f$ in $L$, so $\sigma(E) \subseteq E$. A one to one $K$-linear map of the finite dimensional space $E$ to itself is onto.
:::

::: lean prop:igal-finite-pieces
:::

By part 3, restriction gives a homomorphism $\operatorname{Gal}(L/K) \to \operatorname{Gal}(E/K)$ for each $E \in \mathcal{E}$. Order $\mathcal{E}$ by inclusion. By part 2 it is a directed set, and for $E \subseteq E'$ restriction gives maps $\operatorname{Gal}(E'/K) \to \operatorname{Gal}(E/K)$.

::: theorem thm:igal-galois-limit (The Galois group as an inverse limit)
Let $L/K$ be Galois. Restriction gives an isomorphism
$$ \operatorname{Gal}(L/K) \to \varprojlim_{E \in \mathcal{E}} \operatorname{Gal}(E/K) . $$
So $\operatorname{Gal}(L/K)$ is a profinite group.
:::

::: proof
The restrictions $\sigma|_E$ are compatible, and restriction respects products. If every $\sigma|_E$ is the identity, then $\sigma$ fixes $L$ by part 1 of @prop:igal-finite-pieces.

Let $(\sigma_E)$ be a compatible family. For $\alpha \in L$ choose $E \ni \alpha$ and put $\sigma(\alpha) = \sigma_E(\alpha)$. If also $\alpha \in E'$, then $\sigma_{EE'}$ restricts to $\sigma_E$ and to $\sigma_{E'}$, so the two choices agree. Any two elements lie in a common $E$, where $\sigma_E$ is a field automorphism. So $\sigma$ is a homomorphism that fixes $K$, and the family $(\sigma_E^{-1})$ gives its inverse.
:::

::: lean thm:igal-galois-limit
:::

For $\overline{\mathbb{F}}_p$ the fields in $\mathcal{E}$ are the $\mathbb{F}_{p^n}$, and the theorem is @thm:igal-galois-fp.

## Extending automorphisms

The fundamental theorem needs more: each automorphism of a finite piece must extend to $L$. We prove this when $L$ is countable. That covers every extension in this chapter except the general $K^{\mathrm{sep}}$ of @sec:igal-absolute. An algebraic extension of a countable field is countable, since there are countably many polynomials and each has finitely many roots (@prop:card-countable-union).

::: proposition prop:igal-extend (Extending embeddings)
Let $L/K$ be Galois with $L$ countable, and let $F$ be an intermediate field. Each homomorphism $\rho \colon F \to L$ that fixes $K$ extends to an automorphism of $L$.
:::

::: proof
List the elements of $L$ as $\alpha_1, \alpha_2, \dots$. Let $M_n$ be the field generated over $K$ by the roots of $m_{\alpha_1}\cdots m_{\alpha_n}$. Then $M_1 \subseteq M_2 \subseteq \cdots$ are finite Galois over $K$, and their union is $L$.

We extend $\rho$ to $FM_1$, then to $FM_2$, and so on, each step extending the last. Suppose $\tau$ is defined on a field $A$ with $F \subseteq A$, and $\beta \in L$. The minimal polynomial $g$ of $\beta$ over $A$ divides $m_\beta$. So $g^\tau$ divides $m_\beta^\tau = m_\beta$, whose roots lie in $L$. Pick a root $\beta'$ of $g^\tau$ in $L$. By @thm:splf-extension, $\tau$ extends to $A(\beta)$ with $\beta \mapsto \beta'$. Adjoining the finitely many generators of $M_n$ in turn takes $\tau$ from $FM_{n-1}$ to $FM_n$.

The union of these maps is a homomorphism $\sigma \colon L \to L$ that fixes $K$. It maps each $M_n$ into $M_n$, as in part 3 of @prop:igal-finite-pieces, and so onto $M_n$. So $\sigma$ is onto $L$.
:::

::: lean prop:igal-extend
:::

For an uncountable $L$ the same proof runs with Zorn's lemma (@thm:fld-zorn) in place of the induction. Part 1 of @thm:aclo-uniqueness gives that argument. With $F = E \in \mathcal{E}$, the proposition says that restriction $\operatorname{Gal}(L/K) \to \operatorname{Gal}(E/K)$ is onto.

## The Krull topology

Let $G = \operatorname{Gal}(L/K)$. For $E \in \mathcal{E}$ write $N_E = \operatorname{Gal}(L/E)$, the kernel of restriction to $E$. It is a normal subgroup, and $G/N_E \cong \operatorname{Gal}(E/K)$ has order $[E : K]$ when restriction is onto.

::: definition def:igal-krull (Krull topology)
Let $L/K$ be Galois with group $G$. A subset $U \subseteq G$ is open in the **Krull topology** when for each $\sigma \in U$ there is $E \in \mathcal{E}$ with $\sigma N_E \subseteq U$. A subset is closed when its complement is open. The closure $\overline{A}$ of $A \subseteq G$ is the set of $\sigma$ such that every $\sigma N_E$ meets $A$.
:::

::: lean def:igal-krull
:::

The sets $\sigma N_E$ are the elements that agree with $\sigma$ on $E$. So $\sigma$ is in the closure of $A$ when, on each finite piece $E$, some element of $A$ agrees with $\sigma$. For a subgroup $H$ this reads
$$ \overline{H} = \{\sigma \in G : \sigma|_E \in H|_E \text{ for every } E \in \mathcal{E}\} , $$
where $H|_E$ is the image of $H$ in $\operatorname{Gal}(E/K)$. A subgroup is closed when $\overline{H} = H$. By part 2 of @prop:igal-finite-pieces, $N_E \cap N_{E'} = N_{EE'}$, and this makes the open sets a topology.

::: proposition prop:igal-closed-open (Open and closed subgroups)
Let $L/K$ be Galois with group $G$, and let $H$ be a subgroup.

1. $\overline{H}$ is a subgroup that contains $H$, and $\overline{\overline{H}} = \overline{H}$. If $H \subseteq H'$, then $\overline{H} \subseteq \overline{H'}$.
2. For every intermediate field $F$, finite over $K$ or not, $\operatorname{Gal}(L/F)$ is closed.
3. $H$ is open exactly when it contains some $N_E$. An open subgroup is closed and has finite index.
4. A closed subgroup of finite index is open.
:::

::: proof
1. If $\sigma|_E, \tau|_E \in H|_E$, then $(\sigma\tau^{-1})|_E \in H|_E$. If $\sigma \in \overline{\overline{H}}$ and $E \in \mathcal{E}$, some $\tau \in \overline{H}$ agrees with $\sigma$ on $E$, and some $h \in H$ agrees with $\tau$ on $E$. The last claim follows from the formula.

2. Let $\sigma \in \overline{\operatorname{Gal}(L/F)}$ and $\alpha \in F$. Take $E \in \mathcal{E}$ with $\alpha \in E$, and $\tau \in \operatorname{Gal}(L/F)$ with $\tau|_E = \sigma|_E$. Then $\sigma(\alpha) = \tau(\alpha) = \alpha$.

3. An open $H$ contains $1$, so it contains some $N_E$. Conversely, if $N_E \subseteq H$ then $\sigma N_E \subseteq H$ for each $\sigma \in H$. The index of $H$ is at most that of $N_E$, which is at most $\lvert\operatorname{Gal}(E/K)\rvert$. If $\sigma \in \overline{H}$, then some $h \in H$ agrees with $\sigma$ on $E$, so $\sigma \in hN_E \subseteq H$.

4. Let $\sigma_1 H, \dots, \sigma_r H$ be the cosets other than $H$, and let $\tau \in H$. Then $\sigma_i^{-1}\tau \notin H = \overline{H}$. So some $\sigma_i^{-1}\tau N_{E_i}$ misses $H$, that is, $\tau N_{E_i}$ misses $\sigma_i H$. With $E = E_1\cdots E_r$, the set $\tau N_E$ misses every $\sigma_i H$, so $\tau N_E \subseteq H$.
:::

::: lean prop:igal-closed-open
:::

## The open subgroups of the profinite integers

Take $L = \overline{\mathbb{F}}_p$, with $G \cong \widehat{\mathbb{Z}}$. The kernel $N_{\mathbb{F}_{p^n}}$ is the set of families with $a_n = 0$. This is $n\widehat{\mathbb{Z}}$, the multiples of $n$ (@exr:igal-finite-index). So the open subgroups are the subgroups that contain some $n\widehat{\mathbb{Z}}$, and the basic open sets are the cosets $a + n\widehat{\mathbb{Z}}$.

The cosets nest as $n$ grows by divisibility. For the 2-adic part they nest as in @fig:igal-cosets. Each coset of $2^k\mathbb{Z}_2$ splits into two cosets of $2^{k+1}\mathbb{Z}_2$, and an element is the one point in a shrinking chain of them.

::: figure fig:igal-cosets {fig=a5-igal-cosets width=0.95}
The cosets of $2^k\mathbb{Z}_2$ in $\mathbb{Z}_2$ for $k = 0, \dots, 4$, drawn as nested bars. Each bar is labelled by its residue modulo $2^k$ and splits into two bars, for the two lifts. The highlighted bars $0, 1, 3, 3, 11$ shrink to the element $1/3$.
:::

The subgroup $\langle\operatorname{Fr}\rangle = \{\operatorname{Fr}^k : k \in \mathbb{Z}\}$ is not closed. For every family $(a_n)$ and every level $n$, the power $\operatorname{Fr}^{a_n}$ agrees with it on $\mathbb{F}_{p^n}$. So $\overline{\langle\operatorname{Fr}\rangle} = G$, but $\langle\operatorname{Fr}\rangle \neq G$ by @ex:igal-not-power. A subgroup whose closure is $G$ is called dense. So $\operatorname{Fr}$ is a topological generator of $G$: the closure of the group it generates is $G$.

::: check chk:igal-krull
1. Let $L = \overline{\mathbb{F}}_p$. Which elements of $G$ lie in the open set $\operatorname{Fr}\,N_{\mathbb{F}_{p^6}}$? Give their families at the levels 2, 3 and 6.
2. Is the subgroup $\{0\}$ of $\widehat{\mathbb{Z}}$ open? Is it closed?
3. Why does restriction $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p) \to \operatorname{Gal}(\mathbb{F}_{p^n}/\mathbb{F}_p)$ have kernel of index exactly $n$?
:::
