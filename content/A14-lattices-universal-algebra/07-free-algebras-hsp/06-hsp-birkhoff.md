---
title: Birkhoff's theorem
---

The next theorem is **Birkhoff's HSP theorem**. Part 2 answers the question of @sec:hsp-opening.

::: theorem thm:hsp-birkhoff (Birkhoff) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Let $\mathcal{K}$ be a class of algebras.

1. $\mathsf{HSP}(\mathcal{K}) = \operatorname{Mod} \operatorname{Id} \mathcal{K}$.
2. A class of algebras is a variety exactly when it is $\operatorname{Mod} \Sigma$ for some set $\Sigma \subseteq T(X_\omega)^2$.
:::

::: proof
(1) By @lem:hsp-identities-preserved, $\mathsf{HSP}(\mathcal{K})$ satisfies $\operatorname{Id} \mathcal{K}$. Conversely, let $A \models \operatorname{Id} \mathcal{K}$. Let $\Lambda$ be the set of the symbols of $\mathcal{L}$, and let $Y = A \times \{\Lambda\}$. If $y \in Y$, then $\Lambda \in \{a, \Lambda\} \in y$ for some $a$, so $\operatorname{rank}(y) > \operatorname{rank}(\Lambda)$. Each symbol in $\Lambda$ has rank less than that of $\Lambda$ (@prop:cum-rank-properties), so $Y$ is disjoint from $\Lambda$. Let $f \colon Y \to A$ send $(a, \Lambda)$ to $a$, and let $k \colon T(Y) \to A$ extend $f$. Then $k$ is onto, since $f$ is.

We show $\theta_{\mathcal{K}}(Y) \subseteq \ker k$. Let $\mathcal{K} \models s \approx t$ with $s, t \in T(Y)$. Choose a finite nonempty $Z \subseteq Y$ with $s, t \in T(Z)$ and an injective $\rho \colon Z \to X_\omega$. By @lem:hsp-renaming, used for the inclusion of $Z$ into $Y$ and for $\rho$, the pair $(\bar\rho(s), \bar\rho(t))$ is in $\operatorname{Id} \mathcal{K}$. So $A \models \bar\rho(s) \approx \bar\rho(t)$, and again by @lem:hsp-renaming, $A \models s \approx t$. Hence $k(s) = k(t)$.

By @lem:alc-factor-through, $k = g \circ \nu$ for a homomorphism $g \colon F_{\mathcal{K}}(Y) \to A$, and $g$ is onto since $k$ is. By @thm:hsp-free-universal (1), $F_{\mathcal{K}}(Y) \in \mathsf{SP}(\mathcal{K})$. So $A \in \mathsf{HSP}(\mathcal{K})$.

(2) If $\mathcal{V}$ is a variety, then $\mathcal{V} = \mathsf{HSP}(\mathcal{V}) = \operatorname{Mod} \operatorname{Id} \mathcal{V}$ by (1). Each class $\operatorname{Mod} \Sigma$ is a variety by @lem:hsp-identities-preserved.
:::

The set $Y$ is a set, so $T(Y)$ and $F_{\mathcal{K}}(Y)$ are sets, even when $\mathcal{K}$ is a proper class. The proof reaches $A$ from this one algebra. It uses the axiom of choice once, in @thm:hsp-free-universal (1). The proof needs only a set $Y$ that maps onto a generating set of $A$, and $|Y| = |A|$ always works. @fig:hsp-proof shows the maps of the proof.

::: figure fig:hsp-proof {fig=a14-hsp-proof width=0.85}
The proof of @thm:hsp-birkhoff (1). The free algebra $F_{\mathcal{K}}(Y)$ is a subalgebra of a product of members of $\mathcal{K}$, and $A$ is its homomorphic image. The map $k$ exists for each algebra $A$, and it factors through $\nu$ because $A$ satisfies $\operatorname{Id} \mathcal{K}$.
:::

So $\mathsf{V}(\mathcal{K}) = \mathsf{HSP}(\mathcal{K}) = \operatorname{Mod} \operatorname{Id} \mathcal{K}$. To show that a class is not a variety, it suffices to find one operator that leads out of it.

::: example ex:hsp-not-varieties (Fields and integral domains)
Work in the language $(+, \cdot, -, 0, 1)$ of rings. The fields are not closed under $\mathsf{P}$, since $\mathbb{Q} \times \mathbb{Q}$ has $(1, 0)(0, 1) = 0$, so $(1, 0)$ has no inverse. The integral domains are not closed under $\mathsf{H}$, since $\mathbb{Z}/4$ is an image of $\mathbb{Z}$ and $2 \cdot 2 = 0$ in it. @exr:hsp-fields asks which other operators fail for fields. In the language of groups, @exr:hsp-torsion-free shows that the torsion-free groups are not closed under $\mathsf{H}$.

Which variety do they generate? Let $\mathrm{CRing}$ be the variety of the commutative rings, the models of the ring axioms and $xy \approx yx$. It contains all domains, so
$$ \mathsf{V}(\mathbb{Q}) \subseteq \mathsf{V}(\text{fields}) \subseteq \mathsf{V}(\text{domains}) \subseteq \mathrm{CRing} . $$
We show $\mathrm{CRing} \subseteq \mathsf{V}(\mathbb{Q}) = \operatorname{Mod} \operatorname{Id} \mathbb{Q}$. By induction on terms, each $t \in T(X_n)$ has a polynomial $p_t \in \mathbb{Z}[x_1, \dots, x_n]$ with $t^R(a) = p_t(a)$ for each commutative ring $R$ and all $a \in R^n$. Let $\mathbb{Q} \models s \approx t$. Then $p_s - p_t$ vanishes on $\mathbb{Q}^n$. A nonzero polynomial in one variable has finitely many roots, and $\mathbb{Q}$ is infinite. So by induction on $n$, $p_s - p_t = 0$. Hence each commutative ring satisfies $s \approx t$, and all four classes above are equal.
:::

::: check chk:hsp-birkhoff

1. Give a set $\Sigma$ with $\operatorname{Mod} \Sigma$ the class of the commutative rings.
2. Is the class of the finite groups a variety? If not, which operator leads out of it?
:::
