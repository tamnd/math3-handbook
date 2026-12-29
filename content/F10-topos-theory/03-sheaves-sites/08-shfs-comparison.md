---
title: One topos, many sites
---

Different sites can have the same sheaves. A sheaf on a space is determined by its values on a base, and a sheaf on the poset of @ex:shfs-five by its values on three of the five elements. This section proves the **comparison lemma**, which covers both cases, and it defines a Grothendieck topos.

## Dense subsites

Let $\mathcal{D}$ be a full subcategory of $\mathcal{C}$. For an object $c$ of $\mathcal{C}$, let $\mathcal{D}_c$ be the sieve of the arrows into $c$ that factor through an object of $\mathcal{D}$. For a set $S$ of arrows into an object of $\mathcal{C}$, such as a sieve of $\mathcal{D}$, let $\langle S \rangle = \{ gh : g \in S \}$ be the sieve that it generates in $\mathcal{C}$.

::: definition def:shfs-dense-subsite (Dense subsite) {lean="none: Mathlib has a general form as CategoryTheory.Functor.IsDenseSubsite, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site. A full subcategory $\mathcal{D}$ is *dense* for $J$ if $\mathcal{D}_c$ covers $c$ for each object $c$ of $\mathcal{C}$. The *induced topology* $J_{\mathcal{D}}$ on $\mathcal{D}$ has the covering sieves
$$ J_{\mathcal{D}}(d) = \{ S \text{ a sieve on } d \text{ in } \mathcal{D} \ : \ \langle S \rangle \in J(d) \} . $$
With $J_{\mathcal{D}}$, the category $\mathcal{D}$ is a **dense subsite** of $(\mathcal{C}, J)$.
:::

For a sieve $R$ on $c$ in $\mathcal{C}$, let $R_{\mathcal{D}}$ be the set of the arrows in $R$ with a domain in $\mathcal{D}$. Two facts link the sieves of $\mathcal{C}$ and of $\mathcal{D}$.

1. If $R$ covers $c$, then $\langle R_{\mathcal{D}} \rangle$ covers $c$. Let $f \colon e \to c$ be in $R$. Each arrow in $\mathcal{D}_e$ is $km$ with $k \colon d' \to e$ and $d'$ in $\mathcal{D}$. Then $fk \in R_{\mathcal{D}}$ and $fkm \in \langle R_{\mathcal{D}} \rangle$, so $f^* \langle R_{\mathcal{D}} \rangle$ contains $\mathcal{D}_e$, and it covers. By transitivity, $\langle R_{\mathcal{D}} \rangle$ covers $c$.
2. If $S$ is a sieve on $d$ in $\mathcal{D}$, then $\langle S \rangle_{\mathcal{D}} = S$. Let $gh$ have its domain $e$ in $\mathcal{D}$, with $g \in S$. Since $\mathcal{D}$ is full, $h$ is an arrow of $\mathcal{D}$, so $gh \in S$.

The second fact needs a full subcategory, and @exr:shfs-not-full shows that the comparison lemma fails without it.

::: theorem thm:shfs-comparison (Comparison lemma) {lean="none: Mathlib has the equivalence as CategoryTheory.Functor.IsDenseSubsite.sheafEquiv, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a small site, and let $\mathcal{D}$ be a full subcategory that is dense for $J$.

1. $J_{\mathcal{D}}$ is a topology on $\mathcal{D}$.
2. Restriction $F \mapsto F|_{\mathcal{D}}$ is an equivalence $\mathsf{Sh}(\mathcal{C}, J) \to \mathsf{Sh}(\mathcal{D}, J_{\mathcal{D}})$.
:::

::: proof
The plan for part 2 is to use the criterion of @thm:eqv-criterion. Each step tests an element on the covering sieve $\mathcal{D}_c$, where the values of a sheaf are fixed by its values on $\mathcal{D}$.

1. $\langle \top_d \rangle$ is maximal, so it covers. For stability, let $S \in J_{\mathcal{D}}(d)$ and $g \colon d' \to d$ in $\mathcal{D}$. The sieve $g^* \langle S \rangle$ covers $d'$, so $\langle (g^* \langle S \rangle)_{\mathcal{D}} \rangle$ covers by fact 1. An arrow $h$ of $(g^* \langle S \rangle)_{\mathcal{D}}$ has $gh \in \langle S \rangle_{\mathcal{D}} = S$ by fact 2, so $h \in g^* S$. So $\langle g^* S \rangle$ contains a covering sieve. For transitivity, let $S \in J_{\mathcal{D}}(d)$, and let $R$ be a sieve on $d$ in $\mathcal{D}$ with $g^* R \in J_{\mathcal{D}}$ for each $g \in S$. Each arrow of $\langle S \rangle$ is $gh$ with $g \in S$. Then $(gh)^* \langle R \rangle = h^* g^* \langle R \rangle \supseteq h^* \langle g^* R \rangle$, which covers. By transitivity in $\mathcal{C}$, $\langle R \rangle$ covers $d$.

2. *Restriction gives sheaves.* Let $F$ be a sheaf on $\mathcal{C}$, let $S \in J_{\mathcal{D}}(d)$, and let $(x_g)_{g \in S}$ be a matching family for $F|_{\mathcal{D}}$. For $gh \in \langle S \rangle$ let $y_{gh} = x_g \cdot h$. This is well defined: let $gh = g'h'$ with domain $e$. For $k \colon d'' \to e$ with $d''$ in $\mathcal{D}$, the arrows $hk$ and $h'k$ lie in $\mathcal{D}$, since $\mathcal{D}$ is full. So $x_g \cdot hk = x_{ghk} = x_{g'h'k} = x_{g'} \cdot h'k$. Thus $x_g \cdot h$ and $x_{g'} \cdot h'$ agree on $\mathcal{D}_e$, and they are equal since $F$ is separated. The matching family $y$ has exactly one amalgamation $x$. Then $x \cdot g = x_g$ for $g \in S$, and each $x'$ with this property amalgamates $y$, so $x' = x$.

   *Faithful.* Let $\alpha, \beta \colon F \to G$ agree on $\mathcal{D}$, and let $x \in F(c)$. For $f \colon d \to c$ with $d$ in $\mathcal{D}$, $\alpha(x) \cdot f = \alpha(x \cdot f) = \beta(x \cdot f) = \beta(x) \cdot f$. So $\alpha(x)$ and $\beta(x)$ agree on the covering sieve $\mathcal{D}_c$, and they are equal.

   *Full.* Let $\theta \colon F|_{\mathcal{D}} \to G|_{\mathcal{D}}$, and let $x \in F(c)$. For $fm \in \mathcal{D}_c$, with $f \colon d \to c$ and $d$ in $\mathcal{D}$, let $z_{fm} = \theta(x \cdot f) \cdot m$. As in the first step, $z$ is well defined, since $\theta(x \cdot f) \cdot mk = \theta(x \cdot fmk) = \theta(x \cdot f') \cdot m'k$ when $fm = f'm'$ and $k$ has its domain in $\mathcal{D}$. Let $\alpha(x) \in G(c)$ be the amalgamation of the matching family $z$. For $h \colon c' \to c$ and $k \colon d \to c'$ with $d$ in $\mathcal{D}$, both $\alpha(x) \cdot hk$ and $\alpha(x \cdot h) \cdot k$ equal $\theta(x \cdot hk)$. So $\alpha(x) \cdot h = \alpha(x \cdot h)$, and $\alpha$ is a map. For $c = d$ in $\mathcal{D}$, the arrow $1_d$ gives $\alpha(x) = \theta(x)$. So $\alpha|_{\mathcal{D}} = \theta$.

   *Essentially surjective.* Let $G$ be a sheaf on $(\mathcal{D}, J_{\mathcal{D}})$. Let $F(c)$ be the set of the families $(y_f)$, indexed by the arrows $f \colon d \to c$ with $d$ in $\mathcal{D}$, with $y_f \in G(d)$ and $y_f \cdot g = y_{fg}$ for each $g$ in $\mathcal{D}$. With $(y \cdot h)_k = y_{hk}$, $F$ is a presheaf. For $d$ in $\mathcal{D}$, the natural map $y \mapsto y_{1_d}$ is a bijection $F(d) \to G(d)$, with inverse $x \mapsto (x \cdot f)_f$, since $y_f = y_{1_d} \cdot f$. So $F|_{\mathcal{D}} \cong G$.

   It remains to show that $F$ is a sheaf. Let $(w_f)_{f \in R}$ be a matching family for $F$ on a covering sieve $R$ of $c$. For $g \colon d \to c$ with $d$ in $\mathcal{D}$, let $S_g = (g^* R)_{\mathcal{D}}$. Then $\langle S_g \rangle$ covers by fact 1, so $S_g \in J_{\mathcal{D}}(d)$. For $k \in S_g$ let $v_k = (w_{gk})_{1}$, the component of $w_{gk}$ at the identity. For $m$ in $\mathcal{D}$, the matching condition gives $v_k \cdot m = (w_{gk})_m = (w_{gk} \cdot m)_1 = (w_{gkm})_1 = v_{km}$. So $v$ is a matching family for $G$ on $S_g$. Let $y_g$ be its amalgamation.

   The family $y = (y_g)_g$ lies in $F(c)$: for $m \colon d' \to d$ in $\mathcal{D}$, we have $S_{gm} = m^* S_g$, and both $y_g \cdot m$ and $y_{gm}$ restrict to $(w_{gmk})_1$ along $k \in S_{gm}$, so they are equal. It is an amalgamation. For $f \in R$ and $k \colon d \to \operatorname{dom} f$ with $d$ in $\mathcal{D}$, the sieve $S_{fk}$ is maximal, so $(y \cdot f)_k = y_{fk} = (w_{fk})_1 = (w_f)_k$. It is the only one. If $y'$ is a second amalgamation, then for each $g$ and each $k \in S_g$ we have $y'_g \cdot k = (y' \cdot gk)_1 = (w_{gk})_1 = y_g \cdot k$, so $y'_g = y_g$.

   So @thm:eqv-criterion ends the proof.
:::

By the pointwise formula of @thm:kan-pointwise, the presheaf $F$ in the last step is the right Kan extension of $G$ along $\mathcal{D}^{\mathrm{op}} \to \mathcal{C}^{\mathrm{op}}$. So the inverse of restriction is right Kan extension.

::: definition def:shfs-grothendieck-topos (Grothendieck topos) {lean="none: Mathlib has no class for a category that is equivalent to a category of sheaves on a small site, and this chapter has no Lean ties"}
A **Grothendieck topos** is a category that is equivalent to $\mathsf{Sh}(\mathcal{C}, J)$ for some small site $(\mathcal{C}, J)$.
:::

The comparison lemma gives one way to change the site of a Grothendieck topos. Chapter 4 describes Grothendieck toposes by properties of the category, with no site given.

## Three examples

::: example ex:shfs-base (A base of a space)
Let $\mathcal{B}$ be a base of the open sets of a space $X$, and let $\mathcal{D}$ be the full subcategory of $\mathsf{Open}(X)$ on $\mathcal{B}$. Each open $U$ is a union of basic open sets, so $\mathcal{D}_U$ covers $U$. A sieve of basic open sets on $V \in \mathcal{B}$ covers in the induced topology if and only if its union is $V$. By @thm:shfs-comparison, the sheaves on $X$ are the presheaves on $\mathcal{B}$ that satisfy the sheaf condition for covers of basic open sets by basic open sets.
:::

::: example ex:shfs-rational (The intervals with rational ends)
Let $\mathcal{D}$ be the poset of the open intervals $(a, b)$ with rational $a < b$. It is dense in $\mathsf{Open}(\mathbb{R})$, since a nonempty open $U$ is the union of the rational intervals inside it. The empty set is not in $\mathcal{D}$, but $\mathcal{D}_\varnothing$ is the empty sieve, which covers it. So $\mathsf{Sh}(\mathbb{R})$ is equivalent to the sheaves on a countable poset, although $\mathbb{R}$ has uncountably many open sets.
:::

::: example ex:shfs-poset-dense (A poset with a dense part)
Let $\mathcal{C}$ be a finite poset with the topology $J_X$ of @thm:gtop-finite-poset, and let $\mathcal{D} = X$ as a full subposet. The sieve $\mathcal{D}_p$ is generated by $X \cap {\downarrow} p$, so it covers $p$, and $X$ is dense. A sieve $S$ on $x \in X$ in $X$ has $\langle S \rangle \supseteq X \cap {\downarrow} x$ only if $S$ contains $x$. So only maximal sieves cover, and
$$ \mathsf{Sh}(\mathcal{C}, J_X) \simeq \mathsf{PSh}(X) . $$
In @ex:shfs-five, $\mathbf{a} P$ restricts to the presheaf on $X = \{y, x_1, x_2\}$ with sizes $1, 2, 2$. The proof above rebuilds $\mathbf{a} P(c)$ as the families on $X \cap {\downarrow} c$, and there are $1 \cdot 2 \cdot 2 = 4$ of them. @fig:shfs-comparison shows the poset with $X$ and the covering sieves $\mathcal{D}_p$.
:::

::: figure fig:shfs-comparison {fig=f10-shfs-comparison width=0.95}
The poset $y < d < x_1, x_2 < c$ of @ex:shfs-five, with the full part $X = \{y, x_1, x_2\}$ filled. For the two stages $d$ and $c$ outside $X$, the arrows from $X$ that generate the covering sieve $\mathcal{D}_p$ are drawn in color: $y \to d$, and $y, x_1, x_2 \to c$. The program checks that each such sieve covers for $J_X$.
:::

::: check chk:shfs-comparison
1. In @ex:shfs-poset-dense, take $X$ to be the whole poset. What does the comparison lemma say?
2. Let $X = \varnothing$ in @ex:shfs-poset-dense. Is $\varnothing$ dense? What is $\mathsf{Sh}(\mathcal{C}, J_\varnothing)$?
3. Is the poset of the open intervals $(a, b)$ with real $a < b$, together with $\varnothing$, dense in $\mathsf{Open}(\mathbb{R})$?
:::
