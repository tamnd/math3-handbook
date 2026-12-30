---
title: Theories with one topos
---

Two theories can have the same classifying topos, even when their models in $\mathsf{Set}$ look different. Then each property of the topos says something about both theories. This section defines the relation, and works out one case: the Schanuel topos.

## Morita equivalence

::: definition def:clto-morita (Morita equivalence of theories) {lean="none: this chapter has no Lean ties"}
Two geometric theories $\mathbb{T}$ and $\mathbb{T}'$ are Morita equivalent if there are equivalences $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) \simeq \mathsf{Mod}_{\mathbb{T}'}(\mathcal{E})$, one for each Grothendieck topos $\mathcal{E}$. These equivalences $\Phi_{\mathcal{E}}$ commute with inverse images up to isomorphisms $\Phi_{\mathcal{F}}(g^\ast M) \cong g^\ast \Phi_{\mathcal{E}}(M)$, for $g \colon \mathcal{F} \to \mathcal{E}$. The isomorphisms are natural in $M$ and in the transformations of $g$. Such a family of equivalences is a **Morita equivalence of theories**.
:::

By @thm:clto-classifying-topos, $\mathbb{T}$ and $\mathbb{T}'$ are Morita equivalent if and only if $\mathsf{Set}[\mathbb{T}] \simeq \mathsf{Set}[\mathbb{T}']$. To see this, let $(\Phi_{\mathcal{E}})$ be a Morita equivalence, and let $N = \Phi_{\mathsf{Set}[\mathbb{T}]}(G_{\mathbb{T}})$. Then $f \mapsto f^\ast N \cong \Phi_{\mathcal{E}}(f^\ast G_{\mathbb{T}})$ is a composite of two equivalences. So $(\mathsf{Set}[\mathbb{T}], N)$ has the property of the theorem for $\mathbb{T}'$, and the uniqueness part gives the equivalence of toposes. Conversely, an equivalence of the toposes gives
$$ \begin{aligned} \mathsf{Mod}_{\mathbb{T}}(\mathcal{E}) & \simeq \mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}]) \\ & \simeq \mathsf{Geom}(\mathcal{E}, \mathsf{Set}[\mathbb{T}']) \simeq \mathsf{Mod}_{\mathbb{T}'}(\mathcal{E}) , \end{aligned} $$
naturally in $\mathcal{E}$.

Volume A6 uses the words "Morita equivalence" for rings with equivalent categories of modules; the two uses do not meet in this chapter. Caramello calls a topos with two such presentations a *bridge*, since an invariant of the topos carries facts from one theory to the other [@caramello2017]. @thm:clto-every-topos gives each site $(\mathcal{C}, J)$ a theory. Two sites of one topos give Morita equivalent theories.

## The Schanuel topos

Recall $\mathsf{FinInj}$ from Chapter 2, with the set of names $\mathbb{N}_{>0}$: the finite subsets of $\mathbb{N}_{>0}$, with the injections. The category $\mathsf{FinInj}^{\mathrm{op}}$ satisfies the condition on squares (@ex:gtop-fininj), so it has the atomic topology $J_{\mathrm{at}}$ (@def:gtop-atomic). An arrow $d \to c$ of $\mathsf{FinInj}^{\mathrm{op}}$ is an injection $c \to d$. The function below builds the square of the condition, for injections $i \colon c \to d$ and $j \colon c \to e$.

```go file=examples/F10/theories/fininj.go region=square
// Join takes injections i from c to d and j from c to e, with c = len(i)
// = len(j), and returns b and injections i2 from d to b and j2 from e to b
// with i2 i = j2 j. The set b is d together with a copy of the elements of
// e outside the image of j, as in the condition on squares for the
// opposite of finite sets with injections.
func Join(i, j []int, d, e int) (b int, i2, j2 []int) {
    i2 = make([]int, d)
    for x := range i2 {
        i2[x] = x
    }
    j2 = make([]int, e)
    hit := make([]int, e)
    for x := range hit {
        hit[x] = -1
    }
    for x, y := range j {
        hit[y] = x
    }
    b = d
    for y := 0; y < e; y++ {
        if hit[y] >= 0 {
            j2[y] = i[hit[y]] // j(x) goes where i(x) goes
        } else {
            j2[y] = b // a new element of b
            b++
        }
    }
    return b, i2, j2
}
```

The **Schanuel topos** is $\mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J_{\mathrm{at}})$. Let $G = \operatorname{Sym}(\mathbb{N}_{>0})$, with $G_A$ the subgroup that fixes each point of a finite set $A$, as in Section 3.9.

::: proposition prop:clto-schanuel-site (The Schanuel topos as G-sets) {lean="none: this chapter has no Lean ties"}
$\mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J_{\mathrm{at}}) \simeq \mathsf{B} G$.
:::

::: proof
*Plan.* Embed $\mathsf{FinInj}^{\mathrm{op}}$ as a dense full subcategory of the site $\mathcal{O}_G$ of @thm:shfs-continuous-g-sets. Then use @thm:shfs-comparison.

Let $\Phi(c) = \operatorname{Inj}(c, \mathbb{N}_{>0})$, with $g \cdot \iota = g \iota$. An injection $u \colon c \to d$ gives the $G$-map $\Phi(d) \to \Phi(c)$, $\iota \mapsto \iota u$. Any two injections $c \to \mathbb{N}_{>0}$ differ by a permutation, and the stabilizer of the inclusion $c \subseteq \mathbb{N}_{>0}$ is $G_c$. So $\Phi(c) \cong G/G_c$, an object of $\mathcal{O}_G$.

*Full and faithful.* A $G$-map $\phi \colon \Phi(d) \to \Phi(c)$ is fixed by the image $\kappa$ of the inclusion of $d$, and $G_d$ fixes $\kappa$. If $\kappa(x) \notin d$, some $g \in G_d$ moves $\kappa(x)$, since the complement of $d$ is infinite. So $\kappa$ maps into $d$, and $\kappa$ is the inclusion composed with a unique injection $u \colon c \to d$. Then $\phi(g \iota_d) = g \iota_d u$, so $\phi = \Phi(u)$.

*Dense.* An open subgroup $U$ contains some $G_A$ with $A$ finite. Then $G/G_A \to G/U$ is onto, and it generates a nonempty sieve, which covers in the atomic topology of $\mathcal{O}_G$.

By @thm:shfs-comparison, $\mathsf{Sh}(\mathcal{O}_G, J) \simeq \mathsf{Sh}(\mathsf{FinInj}^{\mathrm{op}}, J')$, where a sieve covers for $J'$ when it generates a covering sieve of $\mathcal{O}_G$, that is, when it is nonempty. So $J' = J_{\mathrm{at}}$. Then @thm:shfs-continuous-g-sets gives $\mathsf{B} G$.
:::

## The theory of the Schanuel topos

Let $\mathbb{T}_\infty$ be the theory of infinite decidable sets from the table of Section 10.2. For a model $M$ and a finite set $c$, write $M^{(c)} = [\![ \vec{x} . \bigwedge_{i \ne j} x_i \# x_j ]\!]_M \subseteq M^c$, with one variable $x_i$ for each $i \in c$. In $\mathsf{Set}$ this is the set of injections $c \to M$.

::: theorem thm:clto-schanuel (The Schanuel topos classifies infinite decidable sets) {lean="none: this chapter has no Lean ties"}
The Schanuel topos classifies $\mathbb{T}_\infty$. The model in a topos $\mathcal{E}$ that corresponds to a continuous flat functor $A \colon \mathsf{FinInj}^{\mathrm{op}} \to \mathcal{E}$ is $M = A(\{1\})$, with $\#$ the image of $A(\{1, 2\}) \to M \times M$. Conversely $A(c) \cong M^{(c)}$.
:::

::: proof
*Plan.* The category $\mathsf{FinInj}^{\mathrm{op}}$ does not have all pullbacks, so lex extension does not apply. We use @thm:gmor-continuous with the filtering conditions of @thm:gmor-filtering. A topos is $\mathsf{Sh}(\mathcal{D}, K)$ for a site, and we argue with elements at stages, in the form after @def:gmor-filtering. "Locally" means "on each part of a covering sieve of the stage".

*From models to functors.* Let $A_M(c) = M^{(c)}$, and let $u \colon c \to d$ act by $(x_k)_{k \in d} \mapsto (x_{u(i)})_{i \in c}$. (F1) holds since $A_M(\varnothing) = 1$. For (F2), take $a \in M^{(c)}$ and $a' \in M^{(c')}$. By the axiom $\top \vdash x = y \vee x \# y$, locally a partial matching $\pi$ of $c$ with $c'$ says which $a_i$ equal which $a'_j$, and all other pairs are apart. Two matched pairs with one end in common would give $a'_j = a'_k$ with $a'_j \# a'_k$, so $\pi$ is a partial injection. Let $e$ be $c$ with the unmatched points of $c'$ added. Then $(a, a')$ is the image of one element of $M^{(e)}$ under the two restrictions. For (F3), let $f \ne g \colon c' \to c$ be injections. If $a \in M^{(c)}$ has $a f = a g$, then $a_{f(k)} = a_{g(k)}$ with $f(k) \ne g(k)$, which contradicts $x \# x \vdash \bot$. So the equalizer is $0$, and the empty family covers it. No $h$ is needed, since an injection $h$ with $h f = h g$ forces $f = g$. For continuity, the families with one arrow form a basis of $J_{\mathrm{at}}$ (Section 2.4, with @prop:gtop-basis). An injection $c \to d$ goes to an epi $M^{(d)} \to M^{(c)}$, by the axioms "for $n$ points there is one more", used $|d| - |c|$ times. A homomorphism keeps $\#$, so it gives a transformation.

*From functors to models.* Let $A$ be continuous and filtering. Put $M = A(\{1\})$, and let $\#$ be the image of $A(\{1, 2\})$ under the two maps given by $1 \mapsto 1$ and $1 \mapsto 2$. Let $\iota_i \colon \{1\} \to c$ pick $i$.

1. *Irreflexive.* The diagonal meets $\#$ in the image of the equalizer of the two maps $A(\{1, 2\}) \to M$. By (F3) and the argument above, this equalizer is $0$.
2. *Decidable.* By (F2) for $\{1\}$ and $\{1\}$, a pair $(x, y)$ comes locally from some $e$ and $u, u' \colon \{1\} \to e$. If $u = u'$, then $x = y$. If not, the pair comes from $A(\{1, 2\})$, so $x \# y$.
3. *$A(c) \to M^c$ is mono.* Let $a, b \in A(c)$ have $A(\iota_i) a = A(\iota_i) b$ for all $i$. By (F2), locally $a = A(u) z$ and $b = A(u') z$ for some $z \in A(e)$ and $u, u' \colon c \to e$. By (F3) for the pair $u \iota_i$, $u' \iota_i$, locally $u \iota_i = u' \iota_i$, since otherwise the equalizer is $0$. So locally $u = u'$ and $a = b$.
4. *The image is $M^{(c)}$.* Each pair $i \ne j$ gives an injection $\{1, 2\} \to c$, so the image lies in $M^{(c)}$. For $c = \varnothing$ we need $A(\varnothing) \cong 1 = M^{(\varnothing)}$. By (F1), locally there is some $a \in A(d)$, and its restriction along the empty injection lies in $A(\varnothing)$. So $A(\varnothing) \to 1$ is epi, and it is mono by part 3. Conversely, add the points of $c$ one at a time. Given $a \in A(c')$ and $x \in M$ with $x \# a_i$ for each $i$, (F2) gives locally $z \in A(e)$ with $u \colon c' \to e$ and $u' \colon \{1\} \to e$. If $u'(1) = u(i)$, then $x = a_i$, which contradicts part 1. So $u$ and $u'$ give an injection $c' \cup \{k\} \to e$, and the restriction of $z$ along it has the components $(a, x)$.
5. *Infinite.* A tuple $x_1, \dots, x_n$ is locally an injective tuple with repeats, by part 2. Continuity for the inclusion of $c$ in $c \cup \{k\}$ makes $A(c \cup \{k\}) \to A(c)$ epi. By part 4 this gives a $y$ apart from each $x_i$.

By parts 3 and 4, $A \cong A_M$. A transformation $\alpha$ is fixed by $\alpha_{\{1\}}$, since each $A(c) \to M^c$ is mono, and naturality at $\{1, 2\}$ shows that $\alpha_{\{1\}}$ keeps $\#$.
:::

So $\mathbb{T}_\infty$ and the theory $\mathbb{T}_{\mathsf{FinInj}^{\mathrm{op}}, J_{\mathrm{at}}}$ of @thm:clto-every-topos are Morita equivalent. By @prop:clto-schanuel-site, so is a third theory, that of continuous $G$-sets presented by the site $\mathcal{O}_G$. @fig:clto-bridge draws the bridge. In $\mathsf{Set}$, a pair of points of $M^{(m)} \times M^{(n)}$ falls into one of $\sum_k \binom{m}{k} \binom{n}{k} k!$ patterns, one for each partial matching. The function `Matchings` counts them. The tests check that this is the number of orbits of the finite group $S_N$ on pairs of injections $[m] \to [N]$ and $[n] \to [N]$, for $N \ge m + n$ and $m + n \le 5$.

::: figure fig:clto-bridge {fig=f10-clto-bridge width=0.9}
The Schanuel topos as a bridge. In the middle, the topos. On the left, its site $\mathsf{FinInj}^{\mathrm{op}}$ with the atomic topology and the theory of infinite decidable sets. On the right, the site $\mathcal{O}_G$ of the group of permutations of $\mathbb{N}_{>0}$. Under each side, the same count: $7$ patterns for two pairs of distinct points, and $7$ orbits of $G$ on pairs of pairs. The program checks both counts with the formula $\sum_k \binom{2}{k}^2 k!$.
:::

::: check chk:clto-bridges
1. List the $7$ patterns of a pair of injective pairs $(a_1, a_2)$ and $(b_1, b_2)$.
2. Describe the generic model of $\mathbb{T}_\infty$ as a $G$-set, with its relation $\#$.
:::
