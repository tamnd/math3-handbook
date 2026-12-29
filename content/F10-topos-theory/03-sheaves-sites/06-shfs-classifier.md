---
title: Closed sieves
---

The presheaf $\Omega$ of all sieves classifies subpresheaves (@thm:pshf-classifier), but it is not a sheaf in general. Its closed sieves form a sheaf $\Omega_J$, which classifies subsheaves.

## Closure of a sieve

::: definition def:shfs-closed-sieve (Closed sieve) {lean="none: Mathlib has the closure as CategoryTheory.GrothendieckTopology.close and closed sieves as CategoryTheory.GrothendieckTopology.IsClosed, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site and $S$ a sieve on $c$. The *closure* of $S$ is the set
$$ \overline{S} = \{ f \colon d \to c \ : \ f^* S \in J(d) \} . $$
The sieve $S$ is a **closed sieve** if $\overline{S} = S$. We write $\Omega_J(c)$ for the set of the closed sieves on $c$.
:::

So $f$ is in $\overline{S}$ if $S$ covers the domain of $f$ locally. For the open sets of a space, an open $V \subseteq U$ is in $\overline{S}$ if the members of $S$ that lie in $V$ cover $V$.

::: lemma lem:shfs-closure (Rules for the closure) {lean="none: Mathlib has these as le_close, close_isClosed, pullback_close and close_eq_top_iff_mem, and this chapter has no Lean ties"}
Let $S$ be a sieve on $c$.

1. $\overline{S}$ is a closed sieve that contains $S$, and it is the smallest closed sieve that contains $S$.
2. For $g \colon d \to c$, $g^* \overline{S} = \overline{g^* S}$. So a pullback of a closed sieve is closed.
3. $S$ covers $c$ if and only if $\overline{S} = \top_c$. In particular, $\top_c$ is closed.
4. An intersection of closed sieves on $c$ is closed.
:::

::: proof
1. If $f \in \overline{S}$, then $(fh)^* S = h^* f^* S$ covers by stability, so $\overline{S}$ is a sieve. It contains $S$, since $f^* S$ is maximal for $f \in S$. Let $f \colon d \to c$ with $f^* \overline{S} \in J(d)$. For each $h \in f^* \overline{S}$ we have $fh \in \overline{S}$, so $h^* (f^* S) = (fh)^* S$ covers. By transitivity, $f^* S$ covers $d$, so $f \in \overline{S}$. Thus $\overline{S}$ is closed. If $S \subseteq T$ with $T$ closed, then $f \in \overline{S}$ gives that $f^* T \supseteq f^* S$ covers, so $f \in T$.
2. For $h \colon e \to d$: $h \in g^* \overline{S}$ if and only if $(gh)^* S = h^* (g^* S)$ covers, that is, if and only if $h \in \overline{g^* S}$.
3. $S$ covers if and only if $1_c \in \overline{S}$, and a sieve that contains $1_c$ is maximal.
4. Let $S_i$ be closed, and let $f^* \bigcap_i S_i$ cover. Then each larger sieve $f^* S_i$ covers, so $f \in S_i$ for each $i$.
:::

The package has the closure as the function `Closure`. It keeps the arrows along which the pullback covers.

## Closed subpresheaves

Recall that $\chi_A(x) = \{ f \colon x \cdot f \in A \}$ for a subpresheaf $A \subseteq P$ and $x \in P(c)$, and that $f^* \chi_A(x) = \chi_A(x \cdot f)$ (@thm:pshf-classifier).

::: lemma lem:shfs-closed-sub (Subsheaves are the closed subpresheaves) {lean="none: Mathlib has a form of this as GrothendieckTopology.isClosed_χ_app_apply_of_isSheaf_of_isSeparated, and this chapter has no Lean ties"}
Let $F$ be a sheaf and $A \subseteq F$ a subpresheaf. The following are equivalent.

1. $A$ is a sheaf.
2. $A$ is *closed* in $F$: if $x \in F(c)$ and $\chi_A(x)$ covers $c$, then $x \in A(c)$.
3. $\chi_A(x)$ is a closed sieve for each $c$ and each $x \in F(c)$.
:::

::: proof
$1 \Rightarrow 2$. Let $S = \chi_A(x)$ cover $c$. The matching family $(x \cdot f)_{f \in S}$ for $A$ has an amalgamation $a \in A(c)$. In $F$ both $a$ and $x$ amalgamate it, so $x = a \in A(c)$.

$2 \Rightarrow 3$. Let $f^* \chi_A(x) = \chi_A(x \cdot f)$ cover. By 2, $x \cdot f \in A$, so $f \in \chi_A(x)$.

$3 \Rightarrow 1$. Let $S$ cover $c$, and let $(a_f)_{f \in S}$ be a matching family for $A$. In $F$ it has an amalgamation $x$, and $x \cdot f = a_f \in A$ for $f \in S$. So $S \subseteq \chi_A(x)$, and $\chi_A(x)$ covers. It is closed, so it is $\top_c$ by @lem:shfs-closure, and $x \in A(c)$. It is unique, since $F$ is separated.
:::

## The classifier

::: theorem thm:shfs-classifier (The sheaf of closed sieves) {lean="none: Mathlib has this as CategoryTheory.Sheaf.classifier with the sheaf CategoryTheory.Sheaf.Ω, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site.

1. $\Omega_J$ is a subpresheaf of $\Omega$, and it is a sheaf.
2. Let $\top \colon 1 \to \Omega_J$ pick the maximal sieves. For each sheaf $F$ and each subsheaf $A \subseteq F$, the map $\chi_A$ takes values in $\Omega_J$, and it is the only map $\chi \colon F \to \Omega_J$ with $\chi^{-1}(\top) = A$. So $\top$ is a subobject classifier of $\mathsf{Sh}(\mathcal{C}, J)$.
:::

::: proof
1. By part 2 of @lem:shfs-closure, $\Omega_J$ is closed under pullback, so it is a subpresheaf of $\Omega$.

*Separated.* Let $S$ and $S'$ be closed sieves on $c$, and let $R$ cover $c$ with $f^* S = f^* S'$ for each $f \in R$. Let $h \colon e \to c$ be in $S$. For $g \in h^* R$ we have $hg \in R$, so $(hg)^* S' = (hg)^* S = g^* h^* S = \top$, and $hg \in S'$. So $h^* S' \supseteq h^* R$ covers $e$, and $h \in S'$ since $S'$ is closed. Thus $S \subseteq S'$, and by symmetry $S = S'$.

*Gluing.* Let $R$ cover $c$, and let $(S_f)_{f \in R}$ be a matching family for $\Omega_J$, so $S_f$ is a closed sieve on the domain of $f$ and $g^* S_f = S_{fg}$. The plan is to join the sieves $S_f$ into one sieve on $c$ and to close it. Let
$$ T = \{ fg : f \in R, \ g \in S_f \} , \qquad S = \overline{T} . $$
$T$ is a sieve, since $gk \in S_f$ for $g \in S_f$. We show that $f^* S = S_f$ for $f \in R$. By @lem:shfs-closure, $f^* S = \overline{f^* T}$. If $g \in S_f$, then $fg \in T$, so $S_f \subseteq f^* T$ and $S_f = \overline{S_f} \subseteq \overline{f^* T}$. Conversely, let $h \in f^* T$, so $fh = f' g'$ with $f' \in R$ and $g' \in S_{f'}$. By the matching condition,
$$ h^* S_f = S_{fh} = S_{f' g'} = g'^* S_{f'} = \top , $$
since $g' \in S_{f'}$. So $h \in S_f$. Thus $f^* T \subseteq S_f$, and $\overline{f^* T} \subseteq S_f$ since $S_f$ is closed. So $S$ is an amalgamation.

2. By @lem:shfs-closed-sub, each $\chi_A(x)$ is closed, so $\chi_A$ is a map $F \to \Omega_J$, and $\chi_A^{-1}(\top) = A$. Let $\chi \colon F \to \Omega_J$ be a map with $\chi^{-1}(\top) = A$. As a map into $\Omega$, it is $\chi_A$ by @thm:pshf-classifier. Pullbacks of sheaves are formed at each stage (@prop:shfs-limits-colimits), so the pullback of $\top$ along $\chi$ is the subsheaf $\chi^{-1}(\top)$. By @thm:shfs-epi each mono into $F$ is isomorphic to the inclusion of a subsheaf. So $\top$ is a subobject classifier.
:::

## Three examples

::: example ex:shfs-closed-spaces (Closed sieves of a space)
Let $X$ be a space with the open cover topology, and let $U$ be open. For an open $W \subseteq U$, let $S_W$ be the sieve of the open $V \subseteq W$. The closed sieves on $U$ are exactly the $S_W$. So $\Omega_J(U)$ is the set of the open subsets of $U$, with restriction $W \mapsto W \cap V$.

Let $S$ be closed, with $W$ the union of its members. If $V \subseteq W$, the sets $V \cap V'$ with $V' \in S$ lie in $S$ and cover $V$, so $V \in S$. Thus $S = S_W$. Conversely, if the members of $S_W$ inside $V$ cover $V$, then $V \subseteq W$, so $S_W$ is closed. For each sieve $S$, $\overline{S} = S_W$ with $W$ the union of the members of $S$. @fig:shfs-closed-sieve shows a sieve and its closure on an interval.
:::

::: figure fig:shfs-closed-sieve {fig=f10-shfs-closed-sieve width=0.95}
A sieve on $U = (0, 3)$ and its closure. The sieve $S$ holds the open sets inside $(0, 1.5)$ or inside $(1, 2.5)$. Its closure holds all open sets inside the union $W = (0, 2.5)$. The interval $(0.5, 2)$ lies in neither generator, but its parts in them cover it, so it is in the closure and not in $S$. The program checks the union and the two inclusions.
:::

::: example ex:shfs-closed-atomic (Two closed sieves)
Let $J$ be the atomic topology on a category with the condition on squares (@def:gtop-atomic), so the covering sieves are the nonempty sieves. The empty sieve is closed, since $f^* \varnothing = \varnothing$ does not cover. A nonempty sieve covers, so its closure is $\top$. Thus $\Omega_J(c) = \{ \varnothing, \top_c \}$, and $\Omega_J \cong 1 \sqcup 1$ is the constant presheaf with two elements. So the subsheaves of a sheaf $F$ are the subpresheaves $A \subseteq F$ for which $x \cdot f \in A$ implies $x \in A$.
:::

::: example ex:shfs-closed-chain (Finite covers on a chain)
On the set $[0, 1)$ take the open sets $U_t = [0, t)$ for $0 \le t \le 1$. They form a chain, and $U_s \subseteq U_t$ if and only if $s \le t$. A sieve on $U_t$ is a down-set of $[0, t]$, so it is $\varnothing$, a set $\{ s < r \}$ with $0 < r \le t$, or a set $\{ s \le r \}$ with $0 \le r \le t$.

For the open cover topology, $\{ s < r \}$ covers $U_r$, since the union of the $U_s$ with $s < r$ is $U_r$. So the closed sieves on $U_t$ are the sets $\{ s \le r \}$, one for each open $U_r \subseteq U_t$, as in @ex:shfs-closed-spaces.

Now let a sieve cover if finitely many of its members cover. A finite union of members of a chain is its largest member. So on $U_t$ with $t > 0$ only the maximal sieve covers, while on $U_0 = \varnothing$ all sieves cover. Transitivity holds, since a covering sieve on $U_t$ with $t > 0$ is maximal, so this is a topology. A sieve $S$ on $U_t$ is closed if and only if it contains each $s$ for which $s^* S$ covers. For $s > 0$ this says $s \in S$, and for $s = 0$ it says $0 \in S$. So the closed sieves are the nonempty sieves: all the sets $\{ s < r \}$ and $\{ s \le r \}$.
:::

::: check chk:shfs-classifier
1. Let only the maximal sieves cover. Which sieves are closed, and what is $\Omega_J$?
2. On the discrete space $\{p, q\}$, list the closed sieves on $X$ and on $\varnothing$.
3. In @ex:shfs-closed-atomic, what is $\chi_A$ for the subsheaf $A = \varnothing$ of $1$?
:::
