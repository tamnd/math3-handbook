---
title: The plus construction
---

This section defines $P^+$ for a presheaf $P$ on a site $(\mathcal{C}, J)$. Its elements are matching families on covering sieves, up to agreement on a smaller covering sieve. We prove that $P^+$ is separated, and that it is a sheaf if $P$ is separated.

## Families on covering sieves

Let $P$ be a presheaf and $S$ a sieve on $c$. We write $\operatorname{Match}(S, P)$ for the set of the matching families for $P$ on $S$ (@def:gtop-matching). Two operations act on these families.

1. *Smaller sieves.* If $R \subseteq S$ is a sieve, a family $(x_f)_{f \in S}$ gives the family $(x_f)_{f \in R}$ on $R$.
2. *Restriction.* For $g \colon d \to c$ and $x \in \operatorname{Match}(S, P)$, let $(x \cdot g)_h = x_{gh}$ for $h \in g^* S$. This is a matching family on $g^* S$, since $(x \cdot g)_h \cdot k = x_{gh} \cdot k = x_{ghk} = (x \cdot g)_{hk}$.

For $x \in P(c)$, the family $(x \cdot f)_f$ on the maximal sieve $\top_c$ is matching.

::: definition def:shfs-plus (Plus construction) {lean="none: Mathlib has this construction as CategoryTheory.GrothendieckTopology.plusObj, and this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a site and $P$ a presheaf on $\mathcal{C}$. For an object $c$, consider the pairs $(S, x)$ with $S \in J(c)$ and $x \in \operatorname{Match}(S, P)$. Let $(S, x) \sim (R, y)$ if there is a $T \in J(c)$ with $T \subseteq S \cap R$ and $x_f = y_f$ for each $f \in T$. Let $P^+(c)$ be the set of the classes $[S, x]$. For $g \colon d \to c$ let
$$ [S, x] \cdot g = [g^* S, x \cdot g] , \qquad \eta_c(x) = [\top_c, (x \cdot f)_f] \quad \text{for } x \in P(c) . $$
The presheaf $P^+$ is the **plus construction** of $P$, and $\eta = \eta_P \colon P \to P^+$ is its unit.
:::

@fig:shfs-plus shows the relation $\sim$ for functions on an interval.

::: figure fig:shfs-plus {fig=f10-shfs-plus width=0.95}
Two covers of $U = (0, 4)$ and a common refinement. Row S has a family on two intervals, and row R has one on three. Row T has four intervals, each in a member of both covers, and they cover $U$. The two families agree on each member of T, so they give one element of $P^+(U)$. The program checks the inclusions, the union and the agreement.
:::

::: lemma lem:shfs-plus-presheaf (The plus construction is a functor) {lean="none: Mathlib has the functor as CategoryTheory.GrothendieckTopology.plusFunctor, and this chapter has no Lean ties"}
Let $P$ be a presheaf on a site $(\mathcal{C}, J)$.

1. The relation $\sim$ is an equivalence relation, and the restriction of $P^+$ is well defined. With it, $P^+$ is a presheaf, and $\eta \colon P \to P^+$ is a map of presheaves.
2. $(S, x) \sim (R, y)$ if and only if the set $E = \{ f \in S \cap R : x_f = y_f \}$ is a covering sieve.
3. If $z = [S, x]$ and $f \in S$, then $z \cdot f = \eta(x_f)$.
4. A map $\varphi \colon P \to Q$ gives a map $\varphi^+ \colon P^+ \to Q^+$ by $\varphi^+ [S, x] = [S, (\varphi(x_f))_f]$. This makes $P \mapsto P^+$ a functor, and $\varphi^+ \eta_P = \eta_Q \varphi$.
:::

::: proof
1. The relation is reflexive and symmetric. Let $T$ give $(S, x) \sim (R, y)$ and $T'$ give $(R, y) \sim (R', y')$. Then $T \cap T'$ covers by @prop:gtop-saturation, and it gives $(S, x) \sim (R', y')$. If $T$ gives $(S, x) \sim (R, y)$ and $g \colon d \to c$, then $g^* T$ covers $d$ by stability, it lies in $g^* S \cap g^* R$, and $(x \cdot g)_h = x_{gh} = y_{gh} = (y \cdot g)_h$ for $h \in g^* T$. So the restriction does not depend on the pair. We have $(gh)^* S = h^* g^* S$ and $((x \cdot g) \cdot h)_k = x_{ghk} = (x \cdot gh)_k$, so $P^+$ is a presheaf. Finally $g^* \top_c = \top_d$ and $((x \cdot f)_f \cdot g)_h = x \cdot gh$, so $\eta(x) \cdot g = \eta(x \cdot g)$.
2. The set $E$ is a sieve: $f \in E$ gives $x_{fk} = x_f \cdot k = y_f \cdot k = y_{fk}$. If $T$ gives $(S, x) \sim (R, y)$, then $T \subseteq E$, and $E$ covers by @prop:gtop-saturation. Conversely, $T = E$ will do.
3. Since $f \in S$, we have $f^* S = \top_d$ and $(x \cdot f)_h = x_{fh} = x_f \cdot h$. This is the family of $\eta(x_f)$.
4. The family $(\varphi(x_f))_f$ is matching, since $\varphi(x_f) \cdot k = \varphi(x_f \cdot k) = \varphi(x_{fk})$. A sieve that gives $(S, x) \sim (R, y)$ gives the relation for the images. The formulas $\varphi^+([S, x] \cdot g) = \varphi^+[S, x] \cdot g$, $(\psi \varphi)^+ = \psi^+ \varphi^+$ and $\varphi^+ \eta_P(x) = [\top_c, (\varphi(x) \cdot f)_f] = \eta_Q \varphi(x)$ follow from the naturality of $\varphi$.
:::

## A filtered colimit, and why the site is small

For $R \subseteq S$ in $J(c)$, the first operation is a map $\operatorname{Match}(S, P) \to \operatorname{Match}(R, P)$. Order $J(c)$ by reverse inclusion. This poset is filtered (@def:lim-filtered): it contains $\top_c$, the sieve $S \cap R$ covers and lies above both $S$ and $R$, and parallel arrows are equal. By @prop:lim-filtered-set, the colimit of $S \mapsto \operatorname{Match}(S, P)$ is the set of pairs $(S, x)$, with two pairs equal if they have the same image in some $\operatorname{Match}(T, P)$. That is the relation $\sim$, so
$$ P^+(c) = \operatorname*{colim}_{S \in J(c)} \operatorname{Match}(S, P) . $$

@prop:lim-filtered-set asks for a small index category. Here $J(c)$ is a set of subsets of the set of arrows into $c$, so it is small because the site is small. For a category with a proper class of objects, the sieves on one object can form a proper class, and the colimit need not be a set. So the sites of this chapter are small, as in @def:gtop-topology. Section 12.3 shows what can fail without this.

On a finite site, each $J(c)$ is finite and closed under intersections, so it has a least member $M_c$. By @prop:gtop-saturation each pair $(S, x)$ is equal to the pair of its restriction to $M_c$. Two families on $M_c$ are equal in $P^+(c)$ if and only if their agreement sieve covers, that is, if and only if it is $M_c$. Thus
$$ P^+(c) \cong \operatorname{Match}(M_c, P) \quad \text{when } \mathcal{C} \text{ is finite} . $$

::: example ex:shfs-two-points (Two steps on a space with two points)
Let $X = \{p, q\}$ be discrete, with the open sets $\varnothing$, $\{p\}$, $\{q\}$ and $X$. Let $P(U) = \{0, 1\}$ for each of them, with identities as restrictions. The empty sieve covers $\varnothing$. On $\{p\}$ and on $\{q\}$ only the maximal sieve covers. The least covering sieve of $X$ is $M_X = \{ \varnothing, \{p\}, \{q\} \}$.

At $\varnothing$, the empty family is the only family on $M_\varnothing = \varnothing$, so $P^+(\varnothing)$ has one element. At $\{p\}$ and $\{q\}$, $P^+ = P$. At $X$, a family on $M_X$ has $x_{\{p\}} = x_\varnothing = x_{\{q\}}$, since the restrictions are identities. So $P^+(X)$ has two elements.

Now $P^+(\varnothing)$ has one element. A family for $P^+$ on $M_X$ is any pair of values at $\{p\}$ and $\{q\}$, so there are four of them, and $P^{++}(X)$ has four elements. The sizes at $(\varnothing, \{p\}, \{q\}, X)$ are
$$ P \colon (2, 2, 2, 2) , \qquad P^+ \colon (1, 2, 2, 2) , \qquad P^{++} \colon (1, 2, 2, 4) . $$
So $P^+$ is not a sheaf: the family with $0$ on $\{p\}$ and $1$ on $\{q\}$ has no amalgamation. $P$ has a section too many at $\varnothing$, and this fault hides the missing section at $X$. The first step removes the extra section, and the second adds the missing one. $P^{++}(U)$ is the set of all maps $U \to \{0, 1\}$, the locally constant functions.
:::

The package `examples/F10/sheafify` computes $P^+$ from @def:shfs-plus. The region below joins two pairs at a stage when their agreement sieve covers, as in part 2 of @lem:shfs-plus-presheaf. The tests check the formula with $M_c$ and print the sizes above.

```go file=examples/F10/sheafify/plus.go region=plus
r := A.reps[c]
up := make([]int, len(r))
for i := range up {
    up[i] = i
}
for i := range r {
    for j := i + 1; j < len(r); j++ {
        var E Sieve
        for _, f := range (r[i].S & r[j].S).Members() {
            if r[i].x[f] == r[j].x[f] {
                E |= 1 << uint(f)
            }
        }
        if J[c][E] {
            up[find(up, i)] = find(up, j)
        }
    }
}
```

## The two properties

::: theorem thm:shfs-plus (The plus construction separates and glues) {lean="none: Mathlib has these facts for plusObj in the file Sites/Plus, and this chapter has no Lean ties"}
Let $P$ be a presheaf on a site $(\mathcal{C}, J)$.

1. $P^+$ is separated.
2. If $P$ is separated, then $\eta \colon P \to P^+$ is injective at each stage, and $P^+$ is a sheaf.
3. If $P$ is a sheaf, then $\eta$ is an isomorphism.
:::

::: proof
1. Let $z = [S, x]$ and $z' = [S', x']$ in $P^+(c)$, and let $R \in J(c)$ with $z \cdot f = z' \cdot f$ for each $f \in R$. For $f \colon d \to c$ in $R$, the equality $[f^* S, x \cdot f] = [f^* S', x' \cdot f]$ gives a $T_f \in J(d)$ with $T_f \subseteq f^* S \cap f^* S'$ and $x_{fg} = x'_{fg}$ for $g \in T_f$. The sieve $T = \{ fg : f \in R, \ g \in T_f \}$ covers $c$ by part 3 of @prop:gtop-saturation. It lies in $S \cap S'$, and $x$ and $x'$ agree on it. So $z = z'$.

2. Let $P$ be separated. If $\eta(x) = \eta(x')$, then $x \cdot f = x' \cdot f$ for each $f$ in some covering sieve, so $x = x'$. For gluing, let $(z_f)_{f \in R}$ be a matching family for $P^+$ on $R \in J(c)$. The plan is to choose a pair for each $z_f$ and to merge these pairs into one pair on a covering sieve of $c$. Write $z_f = [S_f, x^f]$ with $S_f$ a covering sieve of the domain of $f$. Let $T = \{ fg : f \in R, \ g \in S_f \}$, which covers $c$ by @prop:gtop-saturation. For $fg \in T$ let $y_{fg} = x^f_g$.

We show that $y$ is well defined. Let $fg = f'g'$ with $g \in S_f$ and $g' \in S_{f'}$. By part 3 of @lem:shfs-plus-presheaf and the matching condition,
$$ \eta(x^f_g) = z_f \cdot g = z_{fg} = z_{f'g'} = z_{f'} \cdot g' = \eta(x^{f'}_{g'}) . $$
Since $\eta$ is injective, $x^f_g = x^{f'}_{g'}$. The family $y$ is matching, since $y_{fg} \cdot k = x^f_g \cdot k = x^f_{gk} = y_{fgk}$. So $w = [T, y]$ is in $P^+(c)$. For $f \in R$, the sieve $S_f$ lies in $f^* T$, and $(y \cdot f)_g = y_{fg} = x^f_g$ for $g \in S_f$. So $w \cdot f$ and $z_f$ agree on $S_f$, and $w \cdot f = z_f$. The amalgamation $w$ is unique by part 1.

3. A sheaf is separated, so $\eta$ is injective by part 2. Let $[S, x] \in P^+(c)$, and let $u \in P(c)$ be the amalgamation of $x$. Then $\eta(u) = [\top_c, (u \cdot f)_f]$ agrees with $(S, x)$ on $S$, so $\eta(u) = [S, x]$.
:::

Part 2 needs the injectivity of $\eta$: without it, two choices of pairs could give different values $y_{fg}$. This is why one step does not glue in @ex:shfs-two-points. Two steps do, since $P^+$ is always separated.

::: check chk:shfs-plus
1. Let every sieve cover. What is $P^+(c)$ for each presheaf $P$?
2. For the trivial topology, show that $\eta \colon P \to P^+$ is an isomorphism for each $P$.
3. In @ex:shfs-two-points, write down the two elements of $P^+(X)$ as classes $[M_X, x]$. What is $\eta$ at $X$?
4. Why is $T$ in the proof of part 2 a sieve?
:::
