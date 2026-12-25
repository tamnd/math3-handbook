---
title: From modules to sheaves
---

## The sheaf of a module

Let $A$ be a ring, $X = \operatorname{Spec} A$, and $M$ an $A$-module. We want a sheaf whose sections over $D(f)$ are the elements of $M_f$. The hard part was done in Chapter 2, where we proved @thm:aff-exact for every module.

::: theorem thm:qcoh-tilde (The sheaf of a module)
Let $M$ be a module over a ring $A$, and $X = \operatorname{Spec} A$.

1. There is an $\mathcal{O}_X$-module $\widetilde{M}$ with $\widetilde{M}(D(f)) = M_f$ for each $f \in A$. For $D(g) \subseteq D(f)$ the restriction is the canonical map $M_f \to M_g$.
2. It is unique up to a unique isomorphism of $\mathcal{O}_X$-modules that is the identity on the sets $D(f)$.
3. $\Gamma(X, \widetilde{M}) = M$, and the stalk at a point $\mathfrak{p}$ is $M_{\mathfrak{p}}$.
:::

::: proof
*A sheaf on the basis.* The sets $D(f)$ are a basis of $X$ that is closed under finite intersections. If $D(g) \subseteq D(f)$, then $f$ is a unit in $A_g$ (@lem:aff-basic-inclusion), so there is one canonical map $M_f \to M_g$ of $A$-modules. For $D(f) = D(g)$ it is an isomorphism, and we may put $\widetilde{M}(D(f)) = M_f$. (With @eq:aff-values the value is defined without a choice of $f$.) Let $D(f)$ be the union of $D(f_1), \dots, D(f_n)$. The images of the $f_i$ generate the unit ideal of $A_f$. So @thm:aff-exact for the ring $A_f$ and the module $M_f$ is the sheaf condition for this cover. Each $D(f)$ is quasi-compact. By @prop:lrs-finite-covers finite covers are enough, so we have a sheaf on the basis.

*Extension.* By @thm:lrs-basis it extends to a sheaf on $X$, unique up to a unique isomorphism, with the stalk $\varinjlim_{f \notin \mathfrak{p}} M_f = M_{\mathfrak{p}}$. For an open set $U$ a section over $U$ is a family of elements $m_f \in M_f$ for the $D(f) \subseteq U$ that is compatible with restriction. A function $a \in \mathcal{O}_X(U)$ multiplies it by $a|_{D(f)} \in A_f$. This makes $\widetilde{M}$ an $\mathcal{O}_X$-module. The isomorphism of part 2 is linear, because it is linear over the sets $D(f)$. With $f = 1$ we get $\Gamma(X, \widetilde{M}) = M$.
:::

::: lean thm:qcoh-tilde
:::

We call $\widetilde{M}$ the **sheaf associated with a module** $M$. For $M = A$ it is $\mathcal{O}_X$.

@fig:qcoh-tilde shows an example.

::: figure fig:qcoh-tilde {fig=g13-qcoh-tilde width=0.95}
The sheaf of the module $M = k[t] \oplus k[t]/(t^2(t - 1))$ over four basic open sets of the line. The long line is the summand $k[t]$. The marks above it show the second summand, a module of length $2$ at $t = 0$ and of length $1$ at $t = 1$. An open circle is a point that is not in the open set. The value of the sheaf stands at the right.
:::

::: example ex:qcoh-z12 (The sheaf of $\mathbb{Z}/12$)
Let $\mathcal{F}$ be the sheaf on $\operatorname{Spec}\mathbb{Z}$ that is associated with $\mathbb{Z}/12$. Then
$$ \mathcal{F}(D(2)) = (\mathbb{Z}/12)[1/2] = \mathbb{Z}/3, \qquad \mathcal{F}(D(3)) = \mathbb{Z}/4, \qquad \mathcal{F}(D(6)) = 0 . $$
The stalks are $\mathbb{Z}/4$ at $(2)$, $\mathbb{Z}/3$ at $(3)$ and $0$ at all other points. After the tensor product with the residue field we get $\mathbb{F}_2$ and $\mathbb{F}_3$. So the dimension of the fibre is $1$ at $(2)$ and at $(3)$. It does not see that the stalk at $(2)$ has length $2$ (@fig:qcoh-z12).
:::

::: figure fig:qcoh-z12 {fig=g13-qcoh-z12 width=0.9}
The sheaf of $\mathbb{Z}/12$ on $\operatorname{Spec}\mathbb{Z}$. The number of boxes over a prime is the length of the stalk. The dark box is the fibre, a vector space over the residue field. The row below gives its dimension. The open circle is the generic point.
:::

::: example ex:qcoh-skyscraper (Skyscraper sheaves)
Let $x$ be a closed point of $\operatorname{Spec} A$ with the maximal ideal $\mathfrak{m}$. The sheaf of $A/\mathfrak{m}$ has the stalk $(A/\mathfrak{m})_{\mathfrak{m}} = \kappa(x)$ at $x$. At another point $\mathfrak{p}$ some $f \in \mathfrak{m}$ is not in $\mathfrak{p}$, so the stalk is $0$. Over $D(f)$ the sections are $\kappa(x)$ if $x \in D(f)$, and $0$ if not. So $\widetilde{A/\mathfrak{m}}$ is the skyscraper sheaf at $x$ with the value $\kappa(x)$ (@ex:lrs-skyscraper).
:::

## The functor

::: proposition prop:qcoh-tilde-functor (Morphisms from the sheaf of a module)
Let $X = \operatorname{Spec} A$, let $M$ be an $A$-module and $\mathcal{F}$ any $\mathcal{O}_X$-module. The map
$$ \operatorname{Hom}_{\mathcal{O}_X}(\widetilde{M}, \mathcal{F}) \to \operatorname{Hom}_A(M, \Gamma(X, \mathcal{F})), \qquad \varphi \mapsto \varphi_X , $$ {#eq:qcoh-tilde-hom}
is bijective. In particular $\operatorname{Hom}_{\mathcal{O}_X}(\widetilde{M}, \widetilde{N}) = \operatorname{Hom}_A(M, N)$ for $A$-modules $M$ and $N$.
:::

::: proof
Let $u : M \to \Gamma(X, \mathcal{F})$ be linear. On $\mathcal{F}(D(f))$ the function $f$ acts as a bijection. So $u$ gives exactly one $A_f$-linear map $M_f \to \mathcal{F}(D(f))$ with $m/f^n \mapsto f^{-n}\, u(m)|_{D(f)}$. These maps commute with restriction. By part 3 of @thm:lrs-basis they come from exactly one morphism $\widetilde{M} \to \mathcal{F}$, and it is linear because it is linear over the sets $D(f)$.
:::

::: lean prop:qcoh-tilde-functor
:::

::: proposition prop:qcoh-tilde-rules (Rules for the sheaf of a module) {lean="none: the proof is long and is left to a later pass"}
Let $X = \operatorname{Spec} A$.

1. A sequence $M \to N \to P$ of $A$-modules is exact exactly when $\widetilde{M} \to \widetilde{N} \to \widetilde{P}$ is exact.
2. The sheaf of $\bigoplus_i M_i$ is $\bigoplus_i \widetilde{M_i}$, and the sheaf of $M \otimes_A N$ is $\widetilde{M} \otimes_{\mathcal{O}_X} \widetilde{N}$.
3. Let $A \to B$ be a ring homomorphism, and $f : \operatorname{Spec} B \to X$ the morphism that belongs to it. For a $B$-module $N$ the sheaf $f_\ast\widetilde{N}$ is the sheaf of $N$ as an $A$-module. For an $A$-module $M$ the sheaf $f^\ast\widetilde{M}$ is the sheaf of $B \otimes_A M$.
:::

::: proof
1. The sequence of sheaves is exact when all sequences $M_{\mathfrak{p}} \to N_{\mathfrak{p}} \to P_{\mathfrak{p}}$ are exact (@prop:qcoh-abelian). If they are exact for all maximal ideals, then the sequence of modules is exact, and then all of them are exact (@prop:lclz-exact-local, @prop:injf-localization-exact).
2. By @eq:qcoh-tilde-hom a morphism from the sheaf of $\bigoplus_i M_i$ to $\mathcal{F}$ is a family of morphisms $\widetilde{M_i} \to \mathcal{F}$. This is the universal property of the direct sum. For the tensor product, $m \otimes n \mapsto m \otimes n$ is a linear map from $M \otimes_A N$ to $\Gamma(X, \widetilde{M} \otimes \widetilde{N})$, so it gives a morphism of sheaves. On the stalks it is the map $(M \otimes_A N)_{\mathfrak{p}} \to M_{\mathfrak{p}} \otimes_{A_{\mathfrak{p}}} N_{\mathfrak{p}}$. It is bijective: by @thm:injf-localization-tensor both sides are $A_{\mathfrak{p}} \otimes_A M \otimes_A N$.
3. Let $a \in A$ have the image $b \in B$. Then $f^{-1}(D(a)) = D(b)$, and $\Gamma(D(b), \widetilde{N}) = N_b = N_a$. This is the first claim. For each $\mathcal{F}$ on $\operatorname{Spec} B$ we have
   $$ \begin{aligned} \operatorname{Hom}(f^\ast\widetilde{M}, \mathcal{F}) &= \operatorname{Hom}(\widetilde{M}, f_\ast\mathcal{F}) \\ &= \operatorname{Hom}_A(M, \Gamma(\operatorname{Spec} B, \mathcal{F})) = \operatorname{Hom}_B(B \otimes_A M, \Gamma(\operatorname{Spec} B, \mathcal{F})) , \end{aligned} $$
   by @eq:qcoh-adjunction and @eq:qcoh-tilde-hom. The last set is $\operatorname{Hom}(\mathcal{F}', \mathcal{F})$ for the sheaf $\mathcal{F}'$ of $B \otimes_A M$. The bijection is natural in $\mathcal{F}$, so $f^\ast\widetilde{M} \cong \mathcal{F}'$.
:::

Part 3 contains the restriction to a basic open set: $\widetilde{M}|_{D(f)}$ is the sheaf of the $A_f$-module $M_f$.

::: proposition prop:qcoh-free-modules (Locally free modules) {lean="none: the statement uses locally free sheaves, which this library has not stated yet"}
Let $M$ be an $A$-module of finite presentation. The sheaf $\widetilde{M}$ is locally free exactly when $M$ is locally free in the sense of A7, that is, when $M_{\mathfrak{p}}$ is a free $A_{\mathfrak{p}}$-module for each prime $\mathfrak{p}$.
:::

::: proof
If $\widetilde{M}$ is locally free, then its stalks are free. Conversely, let $M_{\mathfrak{p}}$ be free. It is finitely generated, so it has a finite basis, and we may choose it from the image of $M$. This gives $u : A^r \to M$ with $u_{\mathfrak{p}}$ bijective. The module $M$ has finitely many generators and relations. So the inverse of $u_{\mathfrak{p}}$ needs only finitely many denominators, and it comes from a linear map $v : M_f \to A_f^r$ for one $f \notin \mathfrak{p}$. The equations $u_f v = 1$ and $v u_f = 1$ hold over $A_{\mathfrak{p}}$. They are equations between images of finitely many generators, so they hold after we invert one more $g \notin \mathfrak{p}$. So $\widetilde{M}$ is free on $D(fg)$.
:::

::: check chk:qcoh-tilde
1. Let $M = k[t]/(t^3)$ on the line. Find the sections of $\widetilde{M}$ over $D(t)$ and over $D(t - 1)$, and the stalks.
2. Let $K$ be the field of fractions of a domain $A$. Find the sections of $\widetilde{K}$ over each nonempty $D(f)$ and all stalks. Is $\widetilde{K}$ a constant sheaf?
3. Let $U$ be the punctured plane in $X = \mathbb{A}^2_k$, and $M = k[x, y]$. Compute $\Gamma(U, \widetilde{M})$. Why does @thm:qcoh-tilde not say $\Gamma(U, \widetilde{M}) = M_f$ for some $f$?
4. Compute $f_\ast \mathcal{O}$ and $f^\ast$ of the sheaf of $\mathbb{Z}/6$ for $f : \operatorname{Spec}\mathbb{Z}[1/2] \to \operatorname{Spec}\mathbb{Z}$.
:::
