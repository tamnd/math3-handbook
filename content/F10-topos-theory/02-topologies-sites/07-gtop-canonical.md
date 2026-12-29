---
title: The largest topology with given sheaves
---

A larger topology has more covering sieves, so it has fewer sheaves. Given some presheaves, we can ask for the largest topology for which all of them are sheaves. This section shows that it exists. For the representable presheaves it is the canonical topology.

## The finest topology

::: theorem thm:gtop-finest (The largest topology with given sheaves) {lean="none: Mathlib has this topology as CategoryTheory.Sheaf.finestTopology, and this chapter has no Lean ties"}
Let $\mathcal{P}$ be a set of presheaves on a small category $\mathcal{C}$. Let $J_{\mathcal{P}}(c)$ be the set of the sieves $S$ on $c$ such that each $P \in \mathcal{P}$ is a sheaf for each pullback $f^* S$. Then $J_{\mathcal{P}}$ is a Grothendieck topology. Each $P \in \mathcal{P}$ is a sheaf for it, and it contains each topology for which each $P \in \mathcal{P}$ is a sheaf.
:::

::: proof
*The last two claims.* Take $f = 1_c$: each $P \in \mathcal{P}$ is a sheaf for each $S \in J_{\mathcal{P}}(c)$. If each $P$ is a sheaf for $J$, and $S \in J(c)$, then $f^* S \in J(d)$ for each $f \colon d \to c$, so $S \in J_{\mathcal{P}}(c)$.

*Maximality and stability.* By @prop:gtop-sieve-pullback, $f^* \top_c = \top_d$ and $f^*(g^* S) = (g f)^* S$ for $f \colon d \to e$ and $g \colon e \to c$. Each presheaf is a sheaf for a maximal sieve, so $\top_c \in J_{\mathcal{P}}(c)$. If $S \in J_{\mathcal{P}}(c)$ and $g \colon e \to c$, then each $f^*(g^* S)$ is a pullback of $S$, so $g^* S \in J_{\mathcal{P}}(e)$.

*Transitivity.* We first prove a claim.

(\*) Let $S \in J_{\mathcal{P}}(c)$, and let $R$ be a sieve on $c$ with $h^* R \in J_{\mathcal{P}}$ for each $h \in S$. Then each $P \in \mathcal{P}$ is a sheaf for $R$.

Let $(x_g)_{g \in R}$ be a matching family for $P$ on $R$. For $h \in S$, the elements $x_{hk}$ with $k \in h^* R$ form a matching family on $h^* R$, and $P$ is a sheaf for $h^* R$. Let $y_h$ be its amalgamation.

*Uniqueness.* If $x$ amalgamates $(x_g)$, then $(x \cdot h) \cdot k = x_{hk}$, so $x \cdot h = y_h$ for each $h \in S$. Since $P$ is a sheaf for $S$, there is at most one such $x$.

*The family $(y_h)$ matches.* Let $h \in S$ and $m$ an arrow into the domain of $h$, so that $h m \in S$. If $k \in (h m)^* R$, then $m k \in h^* R$, and $(y_h \cdot m) \cdot k = x_{h m k}$. So $y_h \cdot m$ and $y_{hm}$ amalgamate the same family on $(hm)^* R$, and they are equal.

*Existence.* Let $y$ amalgamate $(y_h)_{h \in S}$, and let $g \colon d \to c$ be in $R$. For $k \in g^* S$ we have $g k \in S$, and $g k \in R$ since $R$ is a sieve. So $(g k)^* R = \top$ and $y_{gk} = x_{gk}$. Thus $(y \cdot g) \cdot k = y_{gk} = x_{gk} = x_g \cdot k$. So $y \cdot g$ and $x_g$ amalgamate one family on $g^* S$. By the definition of $J_{\mathcal{P}}$, the presheaf $P$ is a sheaf for $g^* S$, so $y \cdot g = x_g$. This proves (\*).

Now let $S \in J_{\mathcal{P}}(c)$, and let $R$ satisfy the hypothesis of transitivity. Let $f \colon d \to c$. Then $f^* S \in J_{\mathcal{P}}(d)$, and for $h \in f^* S$ we have $h^*(f^* R) = (f h)^* R \in J_{\mathcal{P}}$, since $f h \in S$. By (\*), each $P$ is a sheaf for $f^* R$. So $R \in J_{\mathcal{P}}(c)$.
:::

The definition asks for each pullback $f^* S$, not only for $S$. The existence step uses this for $g^* S$. Without it, the sieves for which each $P$ is a sheaf need not form a topology. The function `Finest` computes $J_{\mathcal{P}}$ on a finite category as the theorem defines it.

```go file=examples/F10/sites/sheaf.go region=finest
// Finest returns the largest topology for which each presheaf in Ps is a
// sheaf: S covers c when each P in Ps is a sheaf for f*S, for each arrow f
// into c.
func (C *Cat) Finest(Ps []Presheaf) Topology {
    J := make(Topology, C.Objects)
    for c := range J {
        J[c] = map[Sieve]bool{}
        for _, S := range C.Sieves(c) {
            good := true
            for _, f := range C.Into(c) {
                for _, P := range Ps {
                    if _, ok := C.Glue(P, C.Dom[f], C.Pullback(S, f)); !ok {
                        good = false
                    }
                }
            }
            if good {
                J[c][S] = true
            }
        }
    }
    return J
}
```

## The canonical topology

A sieve $T$ on $d$ is a *colimit sieve* if it has this property. For each family of arrows $(u_g \colon \operatorname{dom} g \to e)_{g \in T}$ with $u_{gk} = u_g k$, there is exactly one $u \colon d \to e$ with $u g = u_g$ for each $g \in T$. So the arrows of $T$ form a colimit cocone in $\mathcal{C}$.

::: theorem thm:gtop-canonical (The canonical topology) {lean="none: Mathlib has this topology as CategoryTheory.Sheaf.canonicalTopology, and this chapter has no Lean ties"}
Let $\mathcal{C}$ be small. There is a largest topology $J_{\mathrm{can}}$ on $\mathcal{C}$ for which each representable presheaf is a sheaf. A sieve $S$ on $c$ is in $J_{\mathrm{can}}(c)$ if and only if $f^* S$ is a colimit sieve for each arrow $f$ into $c$.
:::

::: proof
The representable presheaves form a set, since $\mathcal{C}$ is small. Let $J_{\mathrm{can}}$ be the topology of @thm:gtop-finest for this set. Let $T$ be a sieve on $d$. A matching family for $\mathsf{y}(e)$ on $T$ is a family of arrows $u_g \colon \operatorname{dom} g \to e$ with $u_g \cdot k = u_g k = u_{gk}$, and an amalgamation is an arrow $u \colon d \to e$ with $u g = u_g$. So $\mathsf{y}(e)$ is a sheaf for $T$ for each $e$ if and only if $T$ is a colimit sieve.
:::

The topology $J_{\mathrm{can}}$ is the **canonical topology**. A topology $J$ is **subcanonical** if $J \le J_{\mathrm{can}}$, that is, if each representable presheaf is a sheaf for $J$. For a subcanonical site, the Yoneda embedding (@thm:yon-embedding) lands in $\mathsf{Sh}(\mathcal{C}, J)$.

::: example ex:gtop-canonical (Canonical topologies)
1. *Posets.* In a poset, $\mathsf{y}(q)$ has one element at each $r \le q$ and none elsewhere. So a family for $\mathsf{y}(q)$ on $T$ exists only if each member of $T$ is below $q$, and an amalgamation exists if $d \le q$. Thus $T$ is a colimit sieve if and only if $d$ is the least upper bound of $T$. A sieve $S$ covers $p$ in the canonical topology if and only if $r = \sup (S \cap {\downarrow} r)$ for each $r \le p$.
2. *Frames.* In a frame, $\sup(S \cap {\downarrow} r) = r \wedge \bigvee S$, as in the proof of @prop:gtop-join-topology. So the canonical topology is the join topology. On $\mathsf{Open}(X)$ the open cover topology is canonical, and each $\mathsf{y}(U)$ is a sheaf: it has one element on each open subset of $U$.
3. *Graphs.* In $\mathbb{G}$, the presheaf $\mathsf{y}(E)$ is one edge between two vertices. For topology 2 of Section 2.6 it is not a sheaf, since a sheaf needs four edges. For topologies 3 and 4 it is not a sheaf, since it has two vertices. So the canonical topology on $\mathbb{G}$ is the trivial one.
4. *Injections.* The atomic topology on $\mathsf{FinInj}$ is not subcanonical, by @ex:gtop-fininj-sheaves.
:::

The tests check on all small examples that the function `Canonical` of the package gives a topology. They also check that a topology is below it exactly when each representable is a sheaf for it.

::: check chk:gtop-canonical
1. On the chain $[2]$, which of the four topologies are subcanonical?
2. On a poset with a least element $0$, does the empty sieve on $0$ cover in the canonical topology?
3. Why is each topology below the largest topology of @ex:gtop-extremes, and when is the largest topology subcanonical?
:::
